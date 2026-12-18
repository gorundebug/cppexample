#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "${ROOT}"

COMPOSE=(docker compose)
if [[ -n "${KUBERNETES_COMPOSE_PROJECT:-}" ]]; then
  COMPOSE+=(--project-name "${KUBERNETES_COMPOSE_PROJECT}")
fi
COMPOSE+=(-f "${KUBERNETES_COMPOSE_FILE:-docker-compose.kubernetes.yml}")
NAMESPACE="${KUBERNETES_NAMESPACE:-cppexample}"
IMAGE_TAG="${KUBERNETES_IMAGE_TAG:-local}"
REGISTRY_PORT="${KUBERNETES_REGISTRY_PORT:-5001}"
HOST_REGISTRY="${KUBERNETES_REGISTRY_HOST:-localhost:${REGISTRY_PORT}}"
CLUSTER_REGISTRY="${KUBERNETES_CLUSTER_REGISTRY:-registry:5000}"
TIMEOUT="${KUBERNETES_TIMEOUT:-10m}"
KAFKA_SASL_ENABLED="${KUBERNETES_KAFKA_SASL_ENABLED:-false}"
KAFKA_SASL_MECHANISM="${KUBERNETES_KAFKA_SASL_MECHANISM:-SCRAM-SHA-512}"
KAFKA_SUPERUSERS_SECRET="${KUBERNETES_KAFKA_SUPERUSERS_SECRET:-redpanda-superusers}"
KAFKA_SERVICE_SECRET="${KUBERNETES_KAFKA_SERVICE_SECRET:-servicegen-kafka}"
HELM_CACHE_VOLUME="${KUBERNETES_HELM_CACHE_VOLUME:-servicegen-kubernetes-helm-cache}"
HELM_CONFIG_VOLUME="${KUBERNETES_HELM_CONFIG_VOLUME:-servicegen-kubernetes-helm-config}"
DOCKER_ARCH="${KUBERNETES_IMAGE_CACHE_ARCH:-$(docker info --format '{{.Architecture}}')}"
IMAGE_CACHE_VOLUME="${KUBERNETES_IMAGE_CACHE_VOLUME:-servicegen-kubernetes-image-cache-v1-${DOCKER_ARCH}}"
export KUBERNETES_IMAGE_CACHE_VOLUME="${IMAGE_CACHE_VOLUME}"

progress() { printf '==> [kubernetes] %s\n' "$*"; }

prepare_registry_config() {
  if [[ -z "${DEPENDENCY_PROXY_DIR:-}" ]]; then
    export KUBERNETES_REGISTRIES_FILE="${ROOT}/kubernetes/registries.generated.yaml"
    export KUBERNETES_DISABLE_DEFAULT_REGISTRY_ENDPOINT=false
    return
  fi

  local proxy_host="${DEPENDENCY_PROXY_DOCKER_HOST:-host.docker.internal}"
  local runtime_dir="${ROOT}/.artifacts/kubernetes"
  local runtime_file="${runtime_dir}/registries.runtime.yaml"
  mkdir -p "${runtime_dir}"
  cat >"${runtime_file}" <<EOF
mirrors:
  "registry:5000":
    endpoint:
      - "http://registry:5000"
EOF
  cat >>"${runtime_file}" <<EOF
  "docker.io":
    endpoint:
      - "http://${proxy_host}:${DEPENDENCY_PROXY_DOCKER_PORT:-18083}"
EOF
  cat >>"${runtime_file}" <<EOF
  "docker.redpanda.com":
    endpoint:
      - "http://${proxy_host}:${DEPENDENCY_PROXY_REDPANDA_PORT:-18087}"
EOF
  cat >>"${runtime_file}" <<EOF
  "ecr-public.aws.com":
    endpoint:
      - "http://${proxy_host}:${DEPENDENCY_PROXY_ECR_PUBLIC_PORT:-18089}"
EOF
  cat >>"${runtime_file}" <<EOF
  "ghcr.io":
    endpoint:
      - "http://${proxy_host}:${DEPENDENCY_PROXY_GHCR_PORT:-18085}"
EOF
  cat >>"${runtime_file}" <<EOF
  "quay.io":
    endpoint:
      - "http://${proxy_host}:${DEPENDENCY_PROXY_QUAY_PORT:-18086}"
EOF
  cat >>"${runtime_file}" <<EOF
  "registry.k8s.io":
    endpoint:
      - "http://${proxy_host}:${DEPENDENCY_PROXY_KUBERNETES_PORT:-18088}"
EOF
  export KUBERNETES_REGISTRIES_FILE="${runtime_file}"
  # With proxy mode enabled, a failed mirror must never fall back directly to
  # the public registry. containerd retries the configured Nexus endpoint.
  export KUBERNETES_DISABLE_DEFAULT_REGISTRY_ENDPOINT=true
}

container_proxy_url() {
  local value="$1"
  local host="${DEPENDENCY_PROXY_HOST:-localhost}"
  local container_host="${DEPENDENCY_PROXY_DOCKER_HOST:-host.docker.internal}"
  case "${value}" in
    "http://${host}:"*)
      printf 'http://%s:%s' "${container_host}" "${value#http://${host}:}"
      ;;
    "https://${host}:"*)
      printf 'https://%s:%s' "${container_host}" "${value#https://${host}:}"
      ;;
    *) printf '%s' "${value}" ;;
  esac
}

# `dependency-cache.generated.sh env` deliberately exports host-reachable URLs
# because host tools use them too. Helm runs in a Compose container, so direct
# script invocation needs the same host-to-container translation that the
# generated Make targets already apply. URLs already using the container host
# are left unchanged.
if [[ -n "${DEPENDENCY_PROXY_DIR:-}" ]]; then
  for proxy_url_name in \
    DEPENDENCY_HELM_PROMETHEUS_URL \
    DEPENDENCY_HELM_GRAFANA_URL \
    DEPENDENCY_HELM_OPENTELEMETRY_URL \
    DEPENDENCY_HELM_JAEGER_URL \
    DEPENDENCY_HELM_REDPANDA_URL \
    DEPENDENCY_HELM_NATS_URL \
    DEPENDENCY_HELM_PULSAR_URL \
    DEPENDENCY_HELM_REDIS_OPERATOR_URL \
    DEPENDENCY_HELM_TEMPORAL_URL DEPENDENCY_HELM_ARGO_URL DEPENDENCY_HELM_HASHICORP_URL; do
    if [[ -n "${!proxy_url_name:-}" ]]; then
      printf -v "${proxy_url_name}" '%s' \
        "$(container_proxy_url "${!proxy_url_name}")"
      export "${proxy_url_name}"
    fi
  done
fi

json_escape() {
  local value="$1"
  value="${value//\\/\\\\}"
  value="${value//\"/\\\"}"
  value="${value//$'\n'/\\n}"
  value="${value//$'\r'/\\r}"
  value="${value//$'\t'/\\t}"
  printf '%s' "${value}"
}

wait_for_cluster() {
  progress "waiting for k3s readiness"
  for _ in $(seq 1 120); do
    # After Compose recreates the network, the API may answer before Flannel starts.
    if "${COMPOSE[@]}" exec -T kubernetes sh -ec \
      'test -s /run/flannel/subnet.env && kubectl get --raw=/readyz' >/dev/null 2>&1; then
      return 0
    fi
    sleep 1
  done
  "${COMPOSE[@]}" logs --no-color --tail 200 kubernetes >&2 || true
  echo "k3s did not become ready within 120 seconds" >&2
  return 1
}

ensure_tool_caches() {
  docker volume inspect "${IMAGE_CACHE_VOLUME}" >/dev/null 2>&1 ||
    docker volume create "${IMAGE_CACHE_VOLUME}" >/dev/null
  docker volume inspect "${HELM_CACHE_VOLUME}" >/dev/null 2>&1 ||
    docker volume create "${HELM_CACHE_VOLUME}" >/dev/null
  docker volume inspect "${HELM_CONFIG_VOLUME}" >/dev/null 2>&1 ||
    docker volume create "${HELM_CONFIG_VOLUME}" >/dev/null
}

helm() {
  "${COMPOSE[@]}" --profile tools run --rm --no-deps helm "$@"
}

ensure_helm_repo() {
  local name="$1"
  local url="$2"
  if helm repo list 2>/dev/null | awk -v name="${name}" -v url="${url}" \
    'NR > 1 && $1 == name && $2 == url { found = 1 } END { exit !found }'; then
    progress "reusing cached Helm repository index for ${name}"
    return 0
  fi
  helm repo add "${name}" "${url}" --force-update
}

kubectl() {
  "${COMPOSE[@]}" exec -T kubernetes kubectl "$@"
}

local_runtime_image() {
  local service="$1"
  docker compose -f docker-compose.yml config --format json "${service}" |
    python3 -c 'import json, sys; service = sys.argv[1]; print(json.load(sys.stdin)["services"][service]["image"])' \
      "${service}"
}

ensure_namespace() {
  kubectl create namespace "${NAMESPACE}" --dry-run=client -o yaml |
    kubectl apply -f - >/dev/null
}

configure_kafka_secrets() {
  set --
  if [[ "${KAFKA_SASL_ENABLED}" == "true" ]]; then
    : "${KUBERNETES_KAFKA_USERNAME:?set KUBERNETES_KAFKA_USERNAME when Kubernetes Kafka SASL is enabled}"
    : "${KUBERNETES_KAFKA_PASSWORD:?set KUBERNETES_KAFKA_PASSWORD when Kubernetes Kafka SASL is enabled}"
    case "${KAFKA_SASL_MECHANISM}" in
      SCRAM-SHA-256|SCRAM-SHA-512) ;;
      *)
        echo "KUBERNETES_KAFKA_SASL_MECHANISM must be SCRAM-SHA-256 or SCRAM-SHA-512" >&2
        return 2
        ;;
    esac

    progress "creating idempotent Kubernetes Secrets for Kafka SASL"
    printf '%s\0' "superusers.txt=${KUBERNETES_KAFKA_USERNAME}:${KUBERNETES_KAFKA_PASSWORD}:${KAFKA_SASL_MECHANISM}" |
      python3 scripts/kubernetes-vault.generated.py seed-literals "${NAMESPACE}" "${KAFKA_SUPERUSERS_SECRET}"
    set -- "$@" \
      --from-literal="ORDER_EVENTS_USERNAME=${KUBERNETES_KAFKA_USERNAME}" \
      --from-literal="ORDER_EVENTS_PASSWORD=${KUBERNETES_KAFKA_PASSWORD}" \
      --from-literal="ORDER_EVENTS_SECURITY_PROTOCOL=SASL_PLAINTEXT" \
      --from-literal="ORDER_EVENTS_SASL_MECHANISM=${KAFKA_SASL_MECHANISM}"
  fi
  userver_secdist='{"kafka_settings":{'
  userver_secdist_separator=''
  userver_secdist+="${userver_secdist_separator}\"kafka-consumer-order-events\":{\"brokers\":\"redpanda:9093\""
  if [[ "${KAFKA_SASL_ENABLED}" == "true" ]]; then
    escaped_username="$(json_escape "${KUBERNETES_KAFKA_USERNAME}")"
    escaped_password="$(json_escape "${KUBERNETES_KAFKA_PASSWORD}")"
    userver_secdist+=",\"username\":\"${escaped_username}\",\"password\":\"${escaped_password}\""
  fi
  userver_secdist+='}'
  userver_secdist_separator=','
  userver_secdist+='}}'
  set -- "$@" --from-literal="SECDIST_CONFIG=${userver_secdist}"
  if [[ "$#" -eq 0 ]]; then
    return 0
  fi
  progress "creating idempotent service configuration Secret"
  printf '%s\0' "$@" |
    python3 scripts/kubernetes-vault.generated.py seed-literals "${NAMESPACE}" "${KAFKA_SERVICE_SECRET}"
}

infra_up() {
  prepare_registry_config
  ensure_tool_caches
  progress "starting project registry and k3s"
  "${COMPOSE[@]}" up -d registry kubernetes
  wait_for_cluster
  platform_up
  ensure_namespace
}

resolve_host_registry() {
  if [[ "${REGISTRY_PORT}" != 0 || -n "${KUBERNETES_REGISTRY_HOST:-}" ]]; then
    return
  fi
  # Docker owns allocation: probing and releasing a host socket beforehand
  # races other listeners and outgoing connections in the ephemeral range.
  local mapping published_port
  mapping="$("${COMPOSE[@]}" port registry 5000)"
  mapping="${mapping%%$'\n'*}"
  published_port="${mapping##*:}"
  if [[ ! "${published_port}" =~ ^[1-9][0-9]*$ ]]; then
    echo "cannot resolve the Docker-assigned registry port: ${mapping}" >&2
    return 1
  fi
  HOST_REGISTRY="localhost:${published_port}"
}

build_images() {
  resolve_host_registry
  progress "building existing minimal runtime images"
  make docker-build
  progress "publishing analyticsservice image"
  runtime_image="$(local_runtime_image "analyticsservice")"
  docker tag "${runtime_image}" \
    "${HOST_REGISTRY}/cppexample/analyticsservice:${IMAGE_TAG}"
  docker push \
    "${HOST_REGISTRY}/cppexample/analyticsservice:${IMAGE_TAG}"
  progress "publishing automationservice image"
  runtime_image="$(local_runtime_image "automationservice")"
  docker tag "${runtime_image}" \
    "${HOST_REGISTRY}/cppexample/automationservice:${IMAGE_TAG}"
  docker push \
    "${HOST_REGISTRY}/cppexample/automationservice:${IMAGE_TAG}"
  progress "publishing inventoryservice image"
  runtime_image="$(local_runtime_image "inventoryservice")"
  docker tag "${runtime_image}" \
    "${HOST_REGISTRY}/cppexample/inventoryservice:${IMAGE_TAG}"
  docker push \
    "${HOST_REGISTRY}/cppexample/inventoryservice:${IMAGE_TAG}"
  progress "publishing orderservice image"
  runtime_image="$(local_runtime_image "orderservice")"
  docker tag "${runtime_image}" \
    "${HOST_REGISTRY}/cppexample/orderservice:${IMAGE_TAG}"
  docker push \
    "${HOST_REGISTRY}/cppexample/orderservice:${IMAGE_TAG}"
}

configure_grafana_dashboards() {
  progress "provisioning generated service dashboards"
  kubectl --namespace "${NAMESPACE}" delete configmap \
    --selector=servicegen.dev/generated-dashboard=true \
    --ignore-not-found >/dev/null
  dashboard_index=0
  for dashboard in analyticsservice/grafana/dist/*.json; do
    [[ -f "${dashboard}" ]] || continue
    dashboard_index=$((dashboard_index + 1))
    configmap="analyticsservice-dashboard-${dashboard_index}"
    kubectl --namespace "${NAMESPACE}" create configmap "${configmap}" \
      --from-file="$(basename "${dashboard}")=/dev/stdin" \
      --dry-run=client -o yaml < "${dashboard}" | kubectl apply -f - >/dev/null
    kubectl --namespace "${NAMESPACE}" label configmap "${configmap}" \
      grafana_dashboard=1 servicegen.dev/generated-dashboard=true \
      --overwrite >/dev/null
    kubectl --namespace "${NAMESPACE}" annotate configmap "${configmap}" \
      grafana_folder=analyticsservice \
      --overwrite >/dev/null
  done
  dashboard_index=0
  for dashboard in automationservice/grafana/dist/*.json; do
    [[ -f "${dashboard}" ]] || continue
    dashboard_index=$((dashboard_index + 1))
    configmap="automationservice-dashboard-${dashboard_index}"
    kubectl --namespace "${NAMESPACE}" create configmap "${configmap}" \
      --from-file="$(basename "${dashboard}")=/dev/stdin" \
      --dry-run=client -o yaml < "${dashboard}" | kubectl apply -f - >/dev/null
    kubectl --namespace "${NAMESPACE}" label configmap "${configmap}" \
      grafana_dashboard=1 servicegen.dev/generated-dashboard=true \
      --overwrite >/dev/null
    kubectl --namespace "${NAMESPACE}" annotate configmap "${configmap}" \
      grafana_folder=automationservice \
      --overwrite >/dev/null
  done
  dashboard_index=0
  for dashboard in inventoryservice/grafana/dist/*.json; do
    [[ -f "${dashboard}" ]] || continue
    dashboard_index=$((dashboard_index + 1))
    configmap="inventoryservice-dashboard-${dashboard_index}"
    kubectl --namespace "${NAMESPACE}" create configmap "${configmap}" \
      --from-file="$(basename "${dashboard}")=/dev/stdin" \
      --dry-run=client -o yaml < "${dashboard}" | kubectl apply -f - >/dev/null
    kubectl --namespace "${NAMESPACE}" label configmap "${configmap}" \
      grafana_dashboard=1 servicegen.dev/generated-dashboard=true \
      --overwrite >/dev/null
    kubectl --namespace "${NAMESPACE}" annotate configmap "${configmap}" \
      grafana_folder=inventoryservice \
      --overwrite >/dev/null
  done
  dashboard_index=0
  for dashboard in orderservice/grafana/dist/*.json; do
    [[ -f "${dashboard}" ]] || continue
    dashboard_index=$((dashboard_index + 1))
    configmap="orderservice-dashboard-${dashboard_index}"
    kubectl --namespace "${NAMESPACE}" create configmap "${configmap}" \
      --from-file="$(basename "${dashboard}")=/dev/stdin" \
      --dry-run=client -o yaml < "${dashboard}" | kubectl apply -f - >/dev/null
    kubectl --namespace "${NAMESPACE}" label configmap "${configmap}" \
      grafana_dashboard=1 servicegen.dev/generated-dashboard=true \
      --overwrite >/dev/null
    kubectl --namespace "${NAMESPACE}" annotate configmap "${configmap}" \
      grafana_folder=orderservice \
      --overwrite >/dev/null
  done
}

observability_values() {
  local name="$1"
  OBSERVABILITY_VALUES=(--values "kubernetes/${name}-values.generated.yaml")
  local override="${KUBERNETES_VALUES_DIRECTORY:-kubernetes}/${name}-values.yaml"
  if [[ -f "${override}" ]]; then
    OBSERVABILITY_VALUES+=(--values "${override}")
  fi
}

deploy_observability() {
  local grafana_secret="${KUBERNETES_GRAFANA_EXISTING_SECRET:-grafana-admin}"
  if [[ -n "${KUBERNETES_GRAFANA_EXISTING_SECRET:-}" ]]; then
    # Explicit provisioned Secret, not a credential fallback. Never print data.
    kubectl -n "${NAMESPACE}" get secret "${grafana_secret}" -o json |
      python3 -c 'import json,sys; d=json.load(sys.stdin).get("data",{}); sys.exit(0 if d.get("admin-user") and d.get("admin-password") else 1)'
  else
    python3 scripts/kubernetes-vault.generated.py seed-infrastructure "${NAMESPACE}" grafana-admin
  fi
  progress "generating Grafana dashboards"
  make grafana-dashboards
  progress "installing pinned Prometheus and Grafana stack"
  ensure_helm_repo prometheus-community "${DEPENDENCY_HELM_PROMETHEUS_URL:-https://prometheus-community.github.io/helm-charts}"
  ensure_helm_repo open-telemetry "${DEPENDENCY_HELM_OPENTELEMETRY_URL:-https://open-telemetry.github.io/opentelemetry-helm-charts}"
  ensure_helm_repo jaegertracing "${DEPENDENCY_HELM_JAEGER_URL:-https://jaegertracing.github.io/helm-charts}"
  ensure_helm_repo grafana "${DEPENDENCY_HELM_GRAFANA_URL:-https://grafana.github.io/helm-charts}"

  observability_values monitoring
  helm upgrade --install monitoring prometheus-community/kube-prometheus-stack \
    --version 88.5.3 \
    --namespace "${NAMESPACE}" --create-namespace \
    "${OBSERVABILITY_VALUES[@]}" \
    --set-string "grafana.admin.existingSecret=${grafana_secret}" \
    --set-string grafana.admin.userKey=admin-user \
    --set-string grafana.admin.passwordKey=admin-password \
    --wait --timeout "${TIMEOUT}"
  observability_values loki
  helm upgrade --install loki grafana/loki \
    --version 7.3.0 \
    --namespace "${NAMESPACE}" --create-namespace \
    "${OBSERVABILITY_VALUES[@]}" \
    --wait --timeout "${TIMEOUT}"
  observability_values jaeger
  helm upgrade --install jaeger jaegertracing/jaeger \
    --version 4.12.0 \
    --namespace "${NAMESPACE}" --create-namespace \
    "${OBSERVABILITY_VALUES[@]}" \
    --wait --timeout "${TIMEOUT}"
  observability_values otel-collector
  helm upgrade --install otel-collector open-telemetry/opentelemetry-collector \
    --version 0.170.0 \
    --namespace "${NAMESPACE}" --create-namespace \
    "${OBSERVABILITY_VALUES[@]}" \
    --wait --timeout "${TIMEOUT}"
  configure_grafana_dashboards
}

deploy_infrastructure() {
  ensure_namespace
  deploy_observability
  configure_kafka_secrets
  progress "installing pinned Redpanda chart"
  ensure_helm_repo redpanda "${DEPENDENCY_HELM_REDPANDA_URL:-https://charts.redpanda.com}"
  set --
  if [[ "${KAFKA_SASL_ENABLED}" == "true" ]]; then
    set -- \
      --set auth.sasl.enabled=true \
      --set-string "auth.sasl.secretRef=${KAFKA_SUPERUSERS_SECRET}" \
      --set auth.sasl.users=null
  fi
  helm upgrade --install redpanda redpanda/redpanda \
    --version 26.2.1 \
    --namespace "${NAMESPACE}" --create-namespace \
    --values kubernetes/redpanda-values.generated.yaml \
    "$@" \
    --wait --timeout "${TIMEOUT}"
  python3 scripts/kubernetes-vault.generated.py seed-infrastructure "${NAMESPACE}" temporal-postgresql
  progress "starting pinned PostgreSQL for Temporal"
  kubectl --namespace "${NAMESPACE}" apply -f - \
    < kubernetes/temporal-postgresql.generated.yaml >/dev/null
  kubectl --namespace "${NAMESPACE}" rollout status \
    statefulset/temporal-postgresql --timeout="${TIMEOUT}"

  progress "installing pinned Temporal chart"
  ensure_helm_repo temporal \
    "${DEPENDENCY_HELM_TEMPORAL_URL:-https://go.temporal.io/helm-charts}"
  helm upgrade --install temporal temporal/temporal \
    --version 1.6.0 \
    --namespace "${NAMESPACE}" --create-namespace \
    --values kubernetes/temporal-values.generated.yaml \
    --wait --timeout "${TIMEOUT}"
}

deploy_services() {
  set --
  if [[ "${KAFKA_SASL_ENABLED}" == "true" || -n "userver-kafka-secdist" ]]; then
    set -- --set-string "secretEnvFrom[0]=${KAFKA_SERVICE_SECRET}"
  fi
  progress "installing service Helm releases"
  printf '%s' '{}' | python3 scripts/kubernetes-vault.generated.py seed "${NAMESPACE}" analyticsservice-env
  if [[ "$#" -eq 0 ]]; then
    set -- --set-string "secretEnvFrom[0]=analyticsservice-env"
  else
    set -- "$@" --set-string "secretEnvFrom[1]=analyticsservice-env"
  fi
  set -- "$@" \
    --set-string env.ANALYTICS_SERVICE_ENVIRONMENT=staging \
    --set-string env.OTEL_EXPORTER_OTLP_ENDPOINT=http://otel-collector:4317 \
    --set-string env.OTEL_EXPORTER_OTLP_INSECURE=true \
    --set-string env.OTEL_METRIC_EXPORT_INTERVAL=5000
  set -- "$@" --set metrics.serviceMonitor.enabled=true
  helm upgrade --install analyticsservice \
    analyticsservice/helm \
    --namespace "${NAMESPACE}" --create-namespace \
    --values analyticsservice/helm/values.generated.yaml \
    --values analyticsservice/helm/values.yaml \
    --set-string image.repository="${CLUSTER_REGISTRY}/cppexample/analyticsservice" \
    --set-string image.tag="${IMAGE_TAG}" \
    "$@"
  set --
  if [[ "${KAFKA_SASL_ENABLED}" == "true" || -n "userver-kafka-secdist" ]]; then
    set -- --set-string "secretEnvFrom[0]=${KAFKA_SERVICE_SECRET}"
  fi
  printf '%s' '{}' | python3 scripts/kubernetes-vault.generated.py seed "${NAMESPACE}" automationservice-env
  if [[ "$#" -eq 0 ]]; then
    set -- --set-string "secretEnvFrom[0]=automationservice-env"
  else
    set -- "$@" --set-string "secretEnvFrom[1]=automationservice-env"
  fi
  set -- "$@" \
    --set-string env.AUTOMATION_SERVICE_ENVIRONMENT=staging \
    --set-string env.OTEL_EXPORTER_OTLP_ENDPOINT=http://otel-collector:4317 \
    --set-string env.OTEL_EXPORTER_OTLP_INSECURE=true \
    --set-string env.OTEL_METRIC_EXPORT_INTERVAL=5000
  helm upgrade --install automationservice \
    automationservice/helm \
    --namespace "${NAMESPACE}" --create-namespace \
    --values automationservice/helm/values.generated.yaml \
    --values automationservice/helm/values.yaml \
    --set-string image.repository="${CLUSTER_REGISTRY}/cppexample/automationservice" \
    --set-string image.tag="${IMAGE_TAG}" \
    "$@"
  set --
  if [[ "${KAFKA_SASL_ENABLED}" == "true" || -n "userver-kafka-secdist" ]]; then
    set -- --set-string "secretEnvFrom[0]=${KAFKA_SERVICE_SECRET}"
  fi
  printf '%s' '{}' | python3 scripts/kubernetes-vault.generated.py seed "${NAMESPACE}" inventoryservice-env
  if [[ "$#" -eq 0 ]]; then
    set -- --set-string "secretEnvFrom[0]=inventoryservice-env"
  else
    set -- "$@" --set-string "secretEnvFrom[1]=inventoryservice-env"
  fi
  set -- "$@" \
    --set-string env.INVENTORY_SERVICE_ENVIRONMENT=staging \
    --set-string env.OTEL_EXPORTER_OTLP_ENDPOINT=http://otel-collector:4317 \
    --set-string env.OTEL_EXPORTER_OTLP_INSECURE=true \
    --set-string env.OTEL_METRIC_EXPORT_INTERVAL=5000
  set -- "$@" --set metrics.serviceMonitor.enabled=true
  helm upgrade --install inventoryservice \
    inventoryservice/helm \
    --namespace "${NAMESPACE}" --create-namespace \
    --values inventoryservice/helm/values.generated.yaml \
    --values inventoryservice/helm/values.yaml \
    --set-string image.repository="${CLUSTER_REGISTRY}/cppexample/inventoryservice" \
    --set-string image.tag="${IMAGE_TAG}" \
    "$@"
  set --
  if [[ "${KAFKA_SASL_ENABLED}" == "true" || -n "userver-kafka-secdist" ]]; then
    set -- --set-string "secretEnvFrom[0]=${KAFKA_SERVICE_SECRET}"
  fi
  printf '%s' '{}' | python3 scripts/kubernetes-vault.generated.py seed "${NAMESPACE}" orderservice-env
  if [[ "$#" -eq 0 ]]; then
    set -- --set-string "secretEnvFrom[0]=orderservice-env"
  else
    set -- "$@" --set-string "secretEnvFrom[1]=orderservice-env"
  fi
  set -- "$@" \
    --set-string env.ORDER_SERVICE_ENVIRONMENT=staging \
    --set-string env.OTEL_EXPORTER_OTLP_ENDPOINT=http://otel-collector:4317 \
    --set-string env.OTEL_EXPORTER_OTLP_INSECURE=true \
    --set-string env.OTEL_METRIC_EXPORT_INTERVAL=5000
  set -- "$@" --set metrics.serviceMonitor.enabled=true
  helm upgrade --install orderservice \
    orderservice/helm \
    --namespace "${NAMESPACE}" --create-namespace \
    --values orderservice/helm/values.generated.yaml \
    --values orderservice/helm/values.yaml \
    --set-string image.repository="${CLUSTER_REGISTRY}/cppexample/orderservice" \
    --set-string image.tag="${IMAGE_TAG}" \
    "$@"
  set --
  if [[ "${KAFKA_SASL_ENABLED}" == "true" || -n "userver-kafka-secdist" ]]; then
    set -- --set-string "secretEnvFrom[0]=${KAFKA_SERVICE_SECRET}"
  fi
}

verify_services() {
  progress "waiting for service rollouts"
  kubectl --namespace "${NAMESPACE}" rollout status \
    deployment/analyticsservice --timeout="${TIMEOUT}"
  kubectl --namespace "${NAMESPACE}" rollout status \
    deployment/automationservice --timeout="${TIMEOUT}"
  kubectl --namespace "${NAMESPACE}" rollout status \
    deployment/inventoryservice --timeout="${TIMEOUT}"
  kubectl --namespace "${NAMESPACE}" rollout status \
    deployment/orderservice --timeout="${TIMEOUT}"
  progress "checking service health through the Kubernetes API proxy"
  kubectl get --raw \
    "/api/v1/namespaces/${NAMESPACE}/services/http:analyticsservice:9093/proxy/health/ready" \
    >/dev/null
  printf '  PASS  analyticsservice /health/ready\n'
  kubectl get --raw \
    "/api/v1/namespaces/${NAMESPACE}/services/http:automationservice:9094/proxy/health/ready" \
    >/dev/null
  printf '  PASS  automationservice /health/ready\n'
  kubectl get --raw \
    "/api/v1/namespaces/${NAMESPACE}/services/http:inventoryservice:9092/proxy/health/ready" \
    >/dev/null
  printf '  PASS  inventoryservice /health/ready\n'
  kubectl get --raw \
    "/api/v1/namespaces/${NAMESPACE}/services/http:orderservice:9091/proxy/health/ready" \
    >/dev/null
  printf '  PASS  orderservice /health/ready\n'
}

verify() {
  verify_services
  progress "checking Prometheus, Grafana, Jaeger, Loki and OTel Collector"
  kubectl get --raw \
    "/api/v1/namespaces/${NAMESPACE}/services/http:monitoring-kube-prometheus-prometheus:9090/proxy/-/ready" \
    >/dev/null
  printf '  PASS  prometheus ready\n'
  kubectl get --raw \
    "/api/v1/namespaces/${NAMESPACE}/services/http:monitoring-grafana:80/proxy/api/health" \
    >/dev/null
  printf '  PASS  grafana ready\n'
  kubectl get --raw \
    "/api/v1/namespaces/${NAMESPACE}/services/http:jaeger:16686/proxy/api/services" \
    >/dev/null
  printf '  PASS  jaeger query API\n'
  kubectl get --raw \
    "/api/v1/namespaces/${NAMESPACE}/services/http:loki-gateway:80/proxy/loki/api/v1/status/buildinfo" \
    >/dev/null
  printf '  PASS  loki ready\n'
  kubectl --namespace "${NAMESPACE}" rollout status deployment/otel-collector --timeout="${TIMEOUT}"
  printf '  PASS  otel collector ready\n'
  progress "checking Temporal server, namespace and Web UI"
  for component in frontend history matching worker; do
    kubectl --namespace "${NAMESPACE}" rollout status \
      "deployment/temporal-${component}" --timeout="${TIMEOUT}"
  done
  kubectl --namespace "${NAMESPACE}" exec deployment/temporal-admintools -- \
    temporal operator cluster health --address temporal-frontend:7233 >/dev/null
  kubectl --namespace "${NAMESPACE}" exec deployment/temporal-admintools -- \
    temporal operator namespace describe -n default \
      --address temporal-frontend:7233 >/dev/null
  kubectl get --raw \
    "/api/v1/namespaces/${NAMESPACE}/services/http:temporal-web:8080/proxy/" \
    >/dev/null
  printf '  PASS  temporal cluster, default namespace and Web UI\n'
  dashboard_count="$(kubectl --namespace "${NAMESPACE}" get configmap \
    --selector=servicegen.dev/generated-dashboard=true \
    -o go-template='{{len .items}}')"
  expected_dashboard_count=0
  for dashboard in analyticsservice/grafana/dist/*.json; do
    [[ -f "${dashboard}" ]] || continue
    expected_dashboard_count=$((expected_dashboard_count + 1))
  done
  for dashboard in automationservice/grafana/dist/*.json; do
    [[ -f "${dashboard}" ]] || continue
    expected_dashboard_count=$((expected_dashboard_count + 1))
  done
  for dashboard in inventoryservice/grafana/dist/*.json; do
    [[ -f "${dashboard}" ]] || continue
    expected_dashboard_count=$((expected_dashboard_count + 1))
  done
  for dashboard in orderservice/grafana/dist/*.json; do
    [[ -f "${dashboard}" ]] || continue
    expected_dashboard_count=$((expected_dashboard_count + 1))
  done
  if [[ "${dashboard_count}" -ne "${expected_dashboard_count}" ]]; then
    echo "expected ${expected_dashboard_count} generated Grafana dashboards, found ${dashboard_count}" >&2
    return 1
  fi
  printf '  PASS  generated Grafana dashboards (%s ConfigMaps)\n' "${dashboard_count}"
}

source "${ROOT}/scripts/kubernetes-platform.generated.sh"

case "${1:-up}" in
  observability)
    wait_for_cluster
    deploy_observability
    ;;
  infra-up)
    infra_up
    ;;
  build)
    infra_up
    build_images
    ;;
  services-up)
    wait_for_cluster
    platform_up
    ensure_namespace
    configure_kafka_secrets
    build_images
    deploy_services
    verify_services
    ;;
  deploy)
    infra_up
    deploy_infrastructure
    deploy_services
    ;;
  up)
    infra_up
    build_images
    deploy_infrastructure
    deploy_services
    verify
    ;;
  test)
    wait_for_cluster
    verify
    ;;
  status)
    wait_for_cluster
    kubectl get nodes -o wide
    kubectl --namespace "${NAMESPACE}" get pods,services
    helm list --namespace "${NAMESPACE}"
    ;;
  down)
    progress "stopping local Kubernetes infrastructure"
    "${COMPOSE[@]}" down --remove-orphans
    ;;
  clean)
    progress "removing local Kubernetes infrastructure and volumes"
    "${COMPOSE[@]}" down --volumes --remove-orphans
    ;;
  *)
    echo "usage: $0 {up|infra-up|observability|build|services-up|deploy|test|status|down|clean}" >&2
    exit 2
    ;;
esac