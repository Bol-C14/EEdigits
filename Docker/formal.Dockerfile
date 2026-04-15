# syntax=docker/dockerfile:1.7

ARG EE_REGISTRY=local
ARG EE_TAG=ubuntu24.04-2026q2
ARG EE_PYTHON_BASE_IMAGE=${EE_REGISTRY}/ee-python-base:${EE_TAG}

FROM ${EE_PYTHON_BASE_IMAGE} AS build-common
USER root
ARG DEBIAN_FRONTEND=noninteractive
ARG EE_BUILD_JOBS=2

RUN --mount=type=cache,id=eedigits-formal-apt-cache,target=/var/cache/apt,sharing=locked     --mount=type=cache,id=eedigits-formal-apt-lists,target=/var/lib/apt/lists,sharing=locked     apt-get update && apt-get install -y --no-install-recommends       autoconf       automake       bison       build-essential       clang       cmake       flex       gperf       graphviz       libffi-dev       libfl-dev       libgmp-dev       libmpfr-dev       libreadline-dev       libtool       make       meson       ninja-build       pkg-config       tcl-dev       zlib1g-dev     && rm -rf /var/lib/apt/lists/*

FROM build-common AS iverilog-builder
ARG IVERILOG_REF=v13_0
RUN git clone https://github.com/steveicarus/iverilog.git /build/iverilog     && cd /build/iverilog     && git checkout "${IVERILOG_REF}"     && sh autoconf.sh     && ./configure --prefix=/usr/local     && make -j"${EE_BUILD_JOBS}"     && make install

FROM build-common AS yosys-builder
ARG YOSYS_REF=v0.59.1
RUN git clone https://github.com/YosysHQ/yosys.git /build/yosys     && cd /build/yosys     && git checkout "${YOSYS_REF}"     && git submodule update --init --recursive     && make config-clang     && make -j"${EE_BUILD_JOBS}"     && make install

FROM build-common AS z3-builder
ARG Z3_REF=z3-4.15.4
RUN git clone https://github.com/Z3Prover/z3.git /build/z3     && cd /build/z3     && git checkout "${Z3_REF}"     && mkdir build     && cd build     && cmake -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr/local ..     && make -j"${EE_BUILD_JOBS}"     && make install

FROM build-common AS bitwuzla-builder
ARG BITWUZLA_REF=0.8.2
RUN git clone https://github.com/bitwuzla/bitwuzla.git /build/bitwuzla     && cd /build/bitwuzla     && git checkout "${BITWUZLA_REF}"     && ./configure.py release --shared --prefix=/usr/local     && cd build     && ninja -j"${EE_BUILD_JOBS}"     && ninja install     && (strip /usr/local/bin/bitwuzla || true)     && mkdir -p /opt/bitwuzla-lib     && find /usr/local \( -type f -o -type l \) -name 'libbitwuzla*' -exec cp -a {} /opt/bitwuzla-lib/ \;     && test -n "$(find /opt/bitwuzla-lib -maxdepth 1 -name 'libbitwuzla*' -print -quit)"

FROM build-common AS cvc5-builder
ARG CVC5_TAG=cvc5-1.3.1
COPY Docker/scripts/resolve_cvc5_tag.py /usr/local/bin/resolve_cvc5_tag.py
RUN chmod +x /usr/local/bin/resolve_cvc5_tag.py     && apt-get update     && apt-get install -y --no-install-recommends zip     && rm -rf /var/lib/apt/lists/*
RUN set -e;     tag="$(CVC5_TAG="${CVC5_TAG}" /usr/local/bin/resolve_cvc5_tag.py)";     git clone --branch "${tag}" --depth 1 https://github.com/cvc5/cvc5.git /build/cvc5     && cd /build/cvc5     && ./configure.sh production --auto-download --prefix=/usr/local --no-pyvenv     && cd build     && make -j"${EE_BUILD_JOBS}"     && make install     && (strip /usr/local/bin/cvc5 || true)

FROM build-common AS yices2-builder
ARG YICES2_REF=yices-2.7.0
RUN git clone https://github.com/SRI-CSL/yices2.git /build/yices2     && cd /build/yices2     && git checkout "${YICES2_REF}"     && autoconf     && ./configure --prefix=/usr/local     && make -j"${EE_BUILD_JOBS}"     && make install

FROM build-common AS sby-builder
ARG SBY_REF=6424d15aaece44db1135a268152c226e9ef57562
RUN git clone https://github.com/YosysHQ/sby.git /build/sby     && cd /build/sby     && git checkout "${SBY_REF}"     && make install PREFIX=/usr/local

FROM build-common AS verible-downloader
ARG VERIBLE_VERSION=v0.0-4053-g89d4d98a
RUN ARCH="$(dpkg --print-architecture)"     && case "${ARCH}" in          amd64) ASSET_MATCH='linux-static-x86_64' ;;          arm64) ASSET_MATCH='linux-static-arm64' ;;          *) echo "Unsupported architecture: ${ARCH}" >&2; exit 1 ;;        esac     && apt-get update     && apt-get install -y --no-install-recommends curl jq ca-certificates tar gzip     && rm -rf /var/lib/apt/lists/*     && mkdir -p /verible     && api_url="https://api.github.com/repos/chipsalliance/verible/releases/tags/${VERIBLE_VERSION}"     && asset_url="$(curl -fsSL "${api_url}" | jq -r ".assets[] | select(.name | contains(\"${ASSET_MATCH}\")) | .browser_download_url" | head -n1)"     && test -n "${asset_url}"     && curl -fsSL "${asset_url}" | tar -xz --strip-components=1 -C /verible

FROM ${EE_PYTHON_BASE_IMAGE} AS formal-tools
USER root
ARG DEBIAN_FRONTEND=noninteractive

RUN --mount=type=cache,id=eedigits-formal-final-apt-cache,target=/var/cache/apt,sharing=locked     --mount=type=cache,id=eedigits-formal-final-apt-lists,target=/var/lib/apt/lists,sharing=locked     apt-get update && apt-get install -y --no-install-recommends       graphviz       libgmp10       libmpfr6       libreadline8       libstdc++6       tcl       zlib1g     && rm -rf /var/lib/apt/lists/*

RUN python -m pip install --no-cache-dir click

COPY --from=iverilog-builder /usr/local/bin/iverilog /usr/local/bin/
COPY --from=iverilog-builder /usr/local/bin/iverilog-vpi /usr/local/bin/
COPY --from=iverilog-builder /usr/local/bin/vvp /usr/local/bin/
COPY --from=iverilog-builder /usr/local/lib/ivl /usr/local/lib/ivl

COPY --from=yosys-builder /usr/local/bin/yosys* /usr/local/bin/
COPY --from=yosys-builder /usr/local/share/yosys /usr/local/share/yosys

COPY --from=z3-builder /usr/local/bin/z3 /usr/local/bin/
COPY --from=z3-builder /usr/local/lib/libz3* /usr/local/lib/
COPY --from=z3-builder /usr/local/include/z3* /usr/local/include/

COPY --from=bitwuzla-builder /usr/local/bin/bitwuzla /usr/local/bin/bitwuzla-real
COPY --from=bitwuzla-builder /opt/bitwuzla-lib/ /usr/local/lib/

COPY --from=cvc5-builder /usr/local/bin/cvc5 /usr/local/bin/
COPY --from=cvc5-builder /usr/local/lib/libcvc5* /usr/local/lib/
COPY --from=cvc5-builder /usr/local/lib/libpoly* /usr/local/lib/

COPY --from=yices2-builder /usr/local/bin/yices* /usr/local/bin/
COPY --from=yices2-builder /usr/local/lib/libyices* /usr/local/lib/

COPY --from=sby-builder /usr/local/bin/sby /usr/local/bin/
COPY --from=sby-builder /usr/local/share/yosys/python3 /usr/local/share/yosys/python3

COPY --from=verible-downloader /verible/bin/* /usr/local/bin/

COPY Docker/scripts/bitwuzla_wrapper.py /usr/local/bin/bitwuzla
ENV LD_LIBRARY_PATH=/usr/local/lib:${LD_LIBRARY_PATH:-}
RUN chmod +x /usr/local/bin/bitwuzla     && ln -sf /usr/local/bin/bitwuzla /usr/local/bin/bitwuzla-smt2     && ldconfig || true     && yosys -V     && iverilog -V     && z3 --version     && bitwuzla --version     && cvc5 --version     && sby --version

USER vscode
WORKDIR /workspaces/EEdigits
CMD ["bash", "-l"]

FROM formal-tools AS devcontainer
USER root
WORKDIR /workspaces/EEdigits
COPY . /workspaces/EEdigits
RUN chown -R vscode:vscode /workspaces/EEdigits
USER vscode
CMD ["bash", "-l"]

FROM formal-tools AS ci-formal
USER root
WORKDIR /workspaces/EEdigits
COPY . /workspaces/EEdigits
RUN chown -R vscode:vscode /workspaces/EEdigits
USER vscode
CMD ["bash", "-lc", "./Docker/test_formal_verification.sh"]
