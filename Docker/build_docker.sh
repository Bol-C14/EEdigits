#!/bin/bash
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="${SCRIPT_DIR}/.."
EE_REGISTRY="${EE_REGISTRY:-local}"
EE_TAG="${EE_TAG:-ubuntu24.04-2026q2}"
IMAGE_NAME="${IMAGE_NAME:-${EE_REGISTRY}/eedigits-dev:${EE_TAG}}"
DOCKER_TARGET="${DOCKER_TARGET:-devcontainer}"
DOCKERFILE="${DOCKERFILE:-${SCRIPT_DIR}/formal.Dockerfile}"

if [ "${EE_REGISTRY}" = "local" ]; then
	"${REPO_ROOT}/scripts/check-shared-images.sh"
fi

echo "Building Docker image: $IMAGE_NAME"

docker build \
	--target "$DOCKER_TARGET" \
	--build-arg "EE_REGISTRY=$EE_REGISTRY" \
	--build-arg "EE_TAG=$EE_TAG" \
	-t "$IMAGE_NAME" \
	-f "$DOCKERFILE" \
	"$REPO_ROOT"

echo "Build complete!"
