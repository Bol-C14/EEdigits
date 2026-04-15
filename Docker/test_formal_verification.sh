#!/bin/bash
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
EXAMPLES_DIR="${SCRIPT_DIR}/../examples/and2bit"
SMT_SOLVERS="${SMT_SOLVERS:-z3 bitwuzla cvc5}"
EE_REGISTRY="${EE_REGISTRY:-local}"
EE_TAG="${EE_TAG:-ubuntu24.04-2026q2}"
IMAGE_NAME="${IMAGE_NAME:-${EE_REGISTRY}/eedigits-dev:${EE_TAG}}"

run_formal_in_current_env() {
    local solver="$1"
    local sandbox

    sandbox="$(mktemp -d)"
    cp -r "$EXAMPLES_DIR" "$sandbox/workspace"
    (
        cd "$sandbox/workspace/formal"
        if [ "$solver" = "z3" ]; then z3 --version >/dev/null; fi
        if [ "$solver" = "bitwuzla" ]; then bitwuzla --version >/dev/null; fi
        if [ "$solver" = "cvc5" ]; then cvc5 --version >/dev/null; fi
        sed -i -E "s/^(smtbmc)[[:space:]]+z3$/\\1 ${solver}/" *.sby
        sby -f and2bit_prove.sby
        sby -f and2bit_cover.sby
    )
    rm -rf "$sandbox"
}

run_formal_via_docker() {
    local solver="$1"
    docker run --rm \
        -e SMT_SOLVER="$solver" \
        -v "$EXAMPLES_DIR":/workspace:ro \
        "$IMAGE_NAME" \
        sh -c 'set -e; \
            cp -r /workspace /tmp/sandbox; \
            cd /tmp/sandbox/formal; \
            if [ "$SMT_SOLVER" = "z3" ]; then z3 --version >/dev/null; fi; \
            if [ "$SMT_SOLVER" = "bitwuzla" ]; then bitwuzla --version >/dev/null; fi; \
            if [ "$SMT_SOLVER" = "cvc5" ]; then cvc5 --version >/dev/null; fi; \
            sed -i -E "s/^(smtbmc)[[:space:]]+z3$/\\1 ${SMT_SOLVER}/" *.sby; \
            sby -f and2bit_prove.sby; \
            sby -f and2bit_cover.sby'
}

if command -v docker >/dev/null 2>&1; then
    echo "Running formal verification using Docker image: $IMAGE_NAME"
    RUNNER_MODE="docker"
else
    echo "Running formal verification in current environment (docker CLI not available)"
    RUNNER_MODE="direct"
fi

run_formal_for_solver() {
    local solver="$1"
    echo "----------------------------------------"
    echo "Testing SMT solver: $solver"

    if [ "$RUNNER_MODE" = "docker" ]; then
        run_formal_via_docker "$solver"
    else
        run_formal_in_current_env "$solver"
    fi
}

for solver in $SMT_SOLVERS; do
    run_formal_for_solver "$solver"
done

echo "----------------------------------------"
echo "Formal verification completed successfully for: $SMT_SOLVERS"
