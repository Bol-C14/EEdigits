#!/bin/bash
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
EXAMPLES_DIR="${SCRIPT_DIR}/../examples/and2bit"
EE_REGISTRY="${EE_REGISTRY:-local}"
EE_TAG="${EE_TAG:-ubuntu24.04-2026q2}"
IMAGE_NAME="${IMAGE_NAME:-${EE_REGISTRY}/eedigits-dev:${EE_TAG}}"

run_simulation_in_current_env() {
    local sandbox
    sandbox="$(mktemp -d)"
    cp -r "$EXAMPLES_DIR" "$sandbox/workspace"
    (
        cd "$sandbox/workspace"
        iverilog -g2012 -o and2bit_test and2bit.v tb_and2bit.v
        vvp and2bit_test
    )
    rm -rf "$sandbox"
}

if command -v docker >/dev/null 2>&1; then
    echo "Running simulation using Docker image: $IMAGE_NAME"
    docker run --rm \
        -v "$EXAMPLES_DIR":/workspace:ro \
        "$IMAGE_NAME" \
        sh -c "cp -r /workspace /tmp/sandbox && cd /tmp/sandbox && iverilog -g2012 -o and2bit_test and2bit.v tb_and2bit.v && vvp and2bit_test"
else
    echo "Running simulation in current environment (docker CLI not available)"
    run_simulation_in_current_env
fi

if [ $? -eq 0 ]; then
    echo "Simulation completed successfully!"
else
    echo "Simulation failed!"
    exit 1
fi
