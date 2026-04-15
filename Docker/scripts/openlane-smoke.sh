#!/usr/bin/env bash
set -euo pipefail

export EE_PDK_ROOT="${EE_PDK_ROOT:-/pdk}"
export EE_HOST_WORKSPACE="${EE_HOST_WORKSPACE:-}"
export EE_HOST_PDK_ROOT="${EE_HOST_PDK_ROOT:-}"

if [[ -z "${EE_HOST_WORKSPACE}" ]]; then
  echo "EE_HOST_WORKSPACE is not set." >&2
  echo "Run this script with host workspace injection from docker compose or a self-hosted CI workflow." >&2
  exit 1
fi

if [[ ! -d "${EE_HOST_WORKSPACE}" ]]; then
  echo "Host workspace path not found: ${EE_HOST_WORKSPACE}" >&2
  exit 1
fi

host_pdk_root="${EE_HOST_PDK_ROOT}"
if [[ -z "${host_pdk_root}" || ! -d "${host_pdk_root}" || ! -w "${host_pdk_root}" ]]; then
  host_pdk_root="${EE_HOST_WORKSPACE}/.cache/openlane-pdk"
  mkdir -p "${host_pdk_root}"
  echo "WARNING: falling back to writable PDK cache at ${host_pdk_root}" >&2
fi

tmp_root="${EE_HOST_WORKSPACE}/.cache/openlane-tmp"
mkdir -p "${tmp_root}"

docker run --rm -i \
  --user "$(id -u):$(id -g)" \
  -v "${EE_HOST_WORKSPACE}:${EE_HOST_WORKSPACE}" \
  -w "${EE_HOST_WORKSPACE}" \
  -v "${host_pdk_root}:${host_pdk_root}" \
  -e PDK_ROOT="${host_pdk_root}" \
  -v "${tmp_root}:/tmp" \
  -e TMPDIR=/tmp \
  ghcr.io/efabless/openlane2:2.3.10 \
  openlane --pdk-root "${host_pdk_root}" --smoke-test
