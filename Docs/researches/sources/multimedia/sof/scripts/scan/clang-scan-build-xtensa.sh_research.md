# Research: sources/multimedia/sof/scripts/scan/clang-scan-build-xtensa.sh

Source group: `group-025710-1290b3638f74`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/scripts/scan/clang-scan-build-xtensa.sh`

**Purpose**
- Automates a SOF Xtensa-target build under `clang` static analysis (`scan-build`), including CMake configure, defconfig generation, and firmware build.

**Important symbols / configuration**
- CLI options:
  - `-t`: `TOOLCHAIN` (required)
  - `-c`: `DEFCONFIG` (required)
  - `-r`: `ROOT_DIR` (required; Xtensa root)
  - `-j`: `JOBS` (default: `nproc --all`)
  - `-v`: enables verbose CMake and scan-build output
- Derived paths/vars:
  - `SCRIPT_DIR=$(realpath $(dirname $0))`
  - `PROXY_COMPILER=$SCRIPT_DIR/proxy-gcc.sh`
  - `BUILD_DIR=build_clang_scan_${DEFCONFIG}_${TOOLCHAIN}`
- Build flow:
  1. Recreate build dir.
  2. Run `scan-build ... cmake` with `-DBUILD_CLANG_SCAN=ON`, `-DTOOLCHAIN`, `-DROOT_DIR`.
  3. `make ${DEFCONFIG}_defconfig`
  4. Determine backend compiler:
     - `xt` -> `xt-xcc`
     - else -> `${TOOLCHAIN}-gcc`
  5. Run analyzed build with proxy compiler:
     - `PROXY_CC=$COMPILER`
     - `PROXY_REMOVE_FLAGS=-m32`
     - `scan-build --use-cc=proxy-gcc.sh ... make sof -j$JOBS`

**Dependencies**
- External tools: `scan-build`, `cmake`, `make`, `realpath`, `nproc`.
- Requires sibling helper script: `proxy-gcc.sh`.
- Expects SOF build system targets: `${DEFCONFIG}_defconfig`, `sof`.

**Integration role**
- Acts as a specialized entrypoint for static-analysis runs on Xtensa toolchains where raw compiler flag passthrough would break.
- Bridges clang analyzer expectations with Xtensa compiler constraints via proxy filtering.

**Risks / caveats**
- `rm -fr $BUILD_DIR` is destructive in CWD; unquoted variable use could be risky with unexpected values.
- Required options are not explicitly validated post-`getopts`; empty `TOOLCHAIN/DEFCONFIG/ROOT_DIR` can produce confusing downstream failures.
- Only `-m32` is filtered; additional incompatible flags may still fail builds.
- Assumes `scan-build` and Xtensa toolchain binaries are on `PATH`.

**Study notes**
- Key mechanism is `scan-build --use-cc=<proxy>` plus environment-driven flag filtering.
- `BUILD_CLANG_SCAN` CMake option likely toggles analyzer-friendly behavior in broader SOF build logic.
- This script is Xtensa-specific despite partial generic option naming.

---

## `sources/multimedia/sof/scripts/scan/proxy-gcc.sh`

**Purpose**
- Compiler wrapper that removes selected flags from argument list before invoking the real compiler.

**Important symbols / configuration**
- Environment-driven behavior:
  - `PROXY_CC`: actual compiler executable to call.
  - `PROXY_REMOVE_FLAGS`: whitespace-separated flags to drop.
- Logic:
  - Iterates over input args.
  - Skips any arg exactly matching one of `PROXY_REMOVE_FLAGS`.
  - Executes: `$PROXY_CC "${out_args[@]}"`.

**Dependencies**
- Bash runtime.
- Caller must set valid `PROXY_CC`; optional `PROXY_REMOVE_FLAGS`.

**Integration role**
- Used by `clang-scan-build-xtensa.sh` as `scan-build --use-cc` target to prevent unsupported flags (e.g., `-m32`) from reaching Xtensa compilers while still allowing analyzer instrumentation.

**Risks / caveats**
- Uses exact-string match only; does not handle joined/value forms (e.g., `-Wl,...`, `-m32` variants).
- `$PROXY_CC` is unquoted in command position; spaces/special chars in compiler path could break execution.
- No guardrails if `PROXY_CC` is unset (will fail at exec time).
- `set -e` stops on errors but provides limited diagnostics.

**Study notes**
- Minimal, reusable wrapper pattern; behavior is fully controlled by environment variables, making it easy to compose with different analyzer/build scripts.
- `continue 2` is intentional to skip adding a matched arg and continue outer arg loop efficiently.

