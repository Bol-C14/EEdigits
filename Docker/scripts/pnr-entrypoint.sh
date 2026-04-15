#!/usr/bin/env bash
set -euo pipefail

TARGET_USER="${TARGET_USER:-vscode}"
WORKDIR="${WORKDIR:-/workspaces/EEdigits}"
SOCKET_PATH="${DOCKER_SOCKET_PATH:-/var/run/docker.sock}"
TARGET_HOME="$(getent passwd "${TARGET_USER}" | cut -d: -f6 || true)"

if [[ $# -eq 0 ]]; then
  set -- bash -l
fi

if [[ -z "${TARGET_HOME}" ]]; then
  TARGET_HOME="/home/${TARGET_USER}"
fi

if [[ -S "${SOCKET_PATH}" ]]; then
  socket_gid="$(stat -c '%g' "${SOCKET_PATH}")"
  if ! id -G "${TARGET_USER}" | tr ' ' '\n' | grep -qx "${socket_gid}"; then
    socket_group="$(getent group "${socket_gid}" | cut -d: -f1 || true)"
    if [[ -z "${socket_group}" ]]; then
      socket_group="docker-host"
      groupadd --gid "${socket_gid}" "${socket_group}" >/dev/null 2>&1 || true
      socket_group="$(getent group "${socket_gid}" | cut -d: -f1 || true)"
    fi
    if [[ -n "${socket_group}" ]]; then
      usermod -aG "${socket_group}" "${TARGET_USER}"
    else
      echo "WARNING: could not map Docker socket GID ${socket_gid}; running as root" >&2
      cd "${WORKDIR}"
      exec "$@"
    fi
  fi
fi

if [[ -d /pdk ]]; then
  mkdir -p "${TARGET_HOME}"
  if [[ ! -e "${TARGET_HOME}/.volare" ]]; then
    ln -s /pdk "${TARGET_HOME}/.volare"
  fi
  chown -h "${TARGET_USER}:$(id -gn "${TARGET_USER}")" "${TARGET_HOME}/.volare" >/dev/null 2>&1 || true
fi

cd "${WORKDIR}"
exec runuser -u "${TARGET_USER}" -- env \
  HOME="${TARGET_HOME}" \
  USER="${TARGET_USER}" \
  LOGNAME="${TARGET_USER}" \
  "$@"
