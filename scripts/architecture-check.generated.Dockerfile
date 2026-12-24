ARG DEPENDENCY_DOCKER_REGISTRY=docker.io
FROM ${DEPENDENCY_DOCKER_REGISTRY}/library/python:3.12-bookworm
ARG PIP_INDEX_URL=https://pypi.org/simple
ARG PIP_TRUSTED_HOST=
COPY architecture-requirements.generated.txt /opt/architecture/requirements.txt
RUN pip install --no-cache-dir --only-binary=:all: -r /opt/architecture/requirements.txt
COPY architecture_check.generated.py architecture_syntax_generated.py architecture_review.py architecture-rules.generated.json /opt/architecture/
WORKDIR /project
ENV PYTHONDONTWRITEBYTECODE=1 HOME=/tmp
ENTRYPOINT ["python", "/opt/architecture/architecture_check.generated.py", "--project", "/project"]