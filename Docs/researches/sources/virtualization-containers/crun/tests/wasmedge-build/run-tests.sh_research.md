# Research: sources/virtualization-containers/crun/tests/wasmedge-build/run-tests.sh

Source group: `group-029483-dee39fb0e048`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/crun/tests/wasmedge-build/Dockerfile`

**Purpose**
- Defines a Fedora-based test image that can build `crun` with WasmEdge support and prepare a WASI test artifact (`hello.wasm`) used by the runtime validation script.

**Important symbols / configuration**
- `ARG WASM_EDGE_VERSION="0.14.0"` pins the WasmEdge install target version.
- Installs build stack for `crun` (`automake`, `autoconf`, `libseccomp-devel`, `systemd-devel`, `json-c-devel`, etc.) plus container tooling (`buildah`, `podman`).
- Downloads and runs upstream WasmEdge installer script, installs into `/usr`.
- Copies `/usr/lib/libwasmedge*` to `/usr/lib64/` to satisfy typical Fedora/lib64 runtime lookup expectations.
- Adds local `hello_wasm` context and compiles Rust example for target `wasm32-wasip1`.
- `ENTRYPOINT ["/usr/local/bin/run-tests.sh"]` makes container execution run the test flow directly.

**Dependencies**
- External: Fedora package repos; GitHub-hosted WasmEdge install script; Rust toolchain installer (`rustup.rs`).
- Internal: local `hello_wasm` directory and `run-tests.sh`.

**Integration role**
- Acts as a reproducible CI/test harness image for end-to-end Wasm runtime verification in `crun` tests.

**Risks**
- `fedora:latest` is mutable; dependency drift can break reproducibility.
- Piping remote install scripts (`curl | sh`) is a supply-chain and reproducibility risk.
- WasmEdge copy from `/usr/lib` to `/usr/lib64` assumes library placement pattern that may change across versions.
- Rust target/toolchain availability can change over time.

**Study notes**
- Good example of test-environment bootstrapping + artifact prebuild.
- The WASI target used is `wasm32-wasip1` (not legacy `wasm32-wasi`), relevant for modern toolchains.

---

## `sources/virtualization-containers/crun/tests/wasmedge-build/run-tests.sh`

**Purpose**
- Builds and installs `crun` with WasmEdge enabled, verifies Podman sees that runtime capability, then builds/runs a WASM container image and checks output correctness.

**Important symbols / configuration**
- `set -e` enforces fail-fast behavior.
- Removes existing `crun` binaries (`/usr/bin/crun`, `crun-wasm`) to avoid accidentally testing preinstalled binaries.
- Build sequence:
  - `git clean -fdx`
  - `./autogen.sh`
  - `./configure ... --with-wasmedge --prefix=/usr`
  - `make -j "$(nproc)" && make install`
- Verification gate: `podman info | grep SYSTEMD` must contain `WASM:wasmedge`.
- Builds image via `buildah build --platform wasi/wasm -t hellowasm-image .`
- Runtime assertion compares container stdout with `expected_output` via `cmp`.

**Dependencies**
- Requires source checkout at `/crun`.
- Requires `podman`, `buildah`, toolchain/autotools, and WasmEdge libs from image setup.
- Requires `/hello_wasm` with `Containerfile`, `hello.wasm`, and `expected_output`.

**Integration role**
- Serves as the executable acceptance test for this WasmEdge build scenario; intended as the Docker image entrypoint for automated validation.

**Risks**
- `git clean -fdx` is destructive within `/crun`; unsafe if directory has uncommitted needed files.
- Capability detection is string-fragile (`grep SYSTEMD` + substring match).
- Output comparison is exact-text; minor formatting/newline changes will fail test.
- Assumes `podman run hellowasm-image:latest` resolves expected runtime without explicit runtime flag.

**Study notes**
- This is an integration test, not unit-level: it validates compile-time option wiring through to actual container execution.
- The test asserts both discovery (`podman info`) and behavior (`hello.wasm` output), giving two-layer confidence.

