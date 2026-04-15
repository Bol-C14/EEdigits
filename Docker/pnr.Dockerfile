# syntax=docker/dockerfile:1.7

ARG EE_REGISTRY=local
ARG EE_TAG=ubuntu24.04-2026q2
ARG EE_PYTHON_BASE_IMAGE=${EE_REGISTRY}/ee-python-base:${EE_TAG}

FROM ${EE_PYTHON_BASE_IMAGE} AS pnr-tools
USER root
ARG DEBIAN_FRONTEND=noninteractive
ARG OPENLANE_PIP_SPEC=openlane==2.3.10

RUN --mount=type=cache,id=eedigits-pnr-apt-cache,target=/var/cache/apt,sharing=locked     --mount=type=cache,id=eedigits-pnr-apt-lists,target=/var/lib/apt/lists,sharing=locked     apt-get update && apt-get install -y --no-install-recommends       docker.io       python3-tk     && rm -rf /var/lib/apt/lists/*

RUN python -m pip install --no-cache-dir "${OPENLANE_PIP_SPEC}"

COPY Docker/scripts/openlane-smoke.sh /usr/local/bin/openlane-smoke
COPY Docker/scripts/pnr-entrypoint.sh /usr/local/bin/pnr-entrypoint
RUN chmod +x /usr/local/bin/openlane-smoke /usr/local/bin/pnr-entrypoint

ENV EE_PDK_ROOT=/pdk
ENTRYPOINT ["/usr/local/bin/pnr-entrypoint"]
USER root
WORKDIR /workspaces/EEdigits
CMD ["bash", "-l"]

FROM pnr-tools AS pnr-runner
USER root
WORKDIR /workspaces/EEdigits
COPY . /workspaces/EEdigits
RUN chown -R vscode:vscode /workspaces/EEdigits
USER root
CMD ["bash", "-l"]
