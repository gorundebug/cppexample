include make.generated.mk

.PHONY: example-integration-test

integration-test: example-integration-test

example-integration-test: ## [Docker] Run the whole example and check its endpoints
	@DOCKER_COMPOSE_RUNTIME_FILES="$(DOCKER_COMPOSE_RUNTIME_FILES)" bash tests/integration/run.sh
