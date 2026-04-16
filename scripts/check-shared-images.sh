#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
EE_TAG="${EE_TAG:-ubuntu24.04-2026q2}"
RAW_REGISTRY="${EE_REGISTRY-}"
EE_REGISTRY="${RAW_REGISTRY:-local}"

warn_local_mode() {
  local reason="$1"
  cat >&2 <<EOF
WARNING: ${reason}
- EEdigits is using local thin-base mode
- Expected shared base image:
  - local/ee-python-base:${EE_TAG}
- To use published base images instead, set EE_REGISTRY=ghcr.io/<OWNER>
EOF
}

if [[ -z "${RAW_REGISTRY}" ]]; then
  warn_local_mode "EE_REGISTRY is unset; defaulting to local"
elif [[ "${EE_REGISTRY}" == "local" ]]; then
  warn_local_mode "EE_REGISTRY=local"
fi

if [[ "${EE_REGISTRY}" != "local" ]]; then
  exit 0
fi

if ! command -v docker >/dev/null 2>&1; then
  echo "docker is required to verify local base images." >&2
  exit 1
fi

if ! docker info >/dev/null 2>&1; then
  echo "Unable to access the Docker daemon for local base-image checks." >&2
  echo "Ensure Docker is running and your shell can talk to /var/run/docker.sock." >&2
  exit 1
fi

missing=()
for image in \
  "local/ee-python-base:${EE_TAG}"
do
  if ! docker image inspect "${image}" >/dev/null 2>&1; then
    missing+=("${image}")
  fi
done

if [[ ${#missing[@]} -eq 0 ]]; then
  exit 0
fi

cat >&2 <<EOF
Missing local base images required by EEdigits:
$(printf '  - %s\n' "${missing[@]}")

Build them from ee-containers first:
  cd "${REPO_ROOT}/../ee-containers"
  ./scripts/build-local.sh local "${EE_TAG}"

Or switch to published images:
  export EE_REGISTRY=ghcr.io/<OWNER>
EOF
exit 1
