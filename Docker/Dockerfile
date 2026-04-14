# syntax=docker/dockerfile:1.7

ARG EE_REGISTRY=local
ARG EE_TAG=bookworm-2026q2
ARG EE_DIGITAL_FORMAL_IMAGE=${EE_REGISTRY}/ee-digital-formal:${EE_TAG}
ARG EE_DIGITAL_PNR_IMAGE=${EE_REGISTRY}/ee-digital-pnr:${EE_TAG}

FROM ${EE_DIGITAL_FORMAL_IMAGE} AS devcontainer
USER root
WORKDIR /workspaces/EEdigits
COPY . /workspaces/EEdigits
RUN chown -R vscode:vscode /workspaces/EEdigits
USER vscode
CMD ["bash", "-l"]

FROM ${EE_DIGITAL_FORMAL_IMAGE} AS ci-formal
USER root
WORKDIR /workspaces/EEdigits
COPY . /workspaces/EEdigits
RUN chown -R vscode:vscode /workspaces/EEdigits
USER vscode
CMD ["bash", "-lc", "./Docker/test_formal_verification.sh"]

FROM ${EE_DIGITAL_PNR_IMAGE} AS pnr-runner
USER root
WORKDIR /workspaces/EEdigits
COPY . /workspaces/EEdigits
RUN chown -R vscode:vscode /workspaces/EEdigits
USER vscode
CMD ["bash", "-l"]
