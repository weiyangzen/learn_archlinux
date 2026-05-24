# Research: sources/graphics/mesa/src/gallium/drivers/radeonsi/ci/build/conf_waffle.sh

Source group: `group-021125-23496d29e1e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/radeonsi/ci/build/conf_glcts.sh`

**Purpose**
- Prepares a local build tree for GLCTS (dEQP/OpenGL CTS) used by radeonsi CI-style testing.
- Fetches required external test/sample assets before configuring.

**Important symbols / configuration**
- `set -e`: fail fast on any command error.
- Pre-fetch steps:
  - `python3 external/fetch_sources.py`
  - `python3 external/fetch_video_decode_samples.py`
  - `python3 external/fetch_video_encode_samples.py`
- Build setup:
  - Deletes/recreates `build/`.
  - `cmake -B build . -G Ninja -DCMAKE_BUILD_TYPE=RelWithDebInfo -DDEQP_TARGET=x11_egl`
- Explicit guidance: prints that GLCTS should not be installed; suggests `ninja -Cbuild`.

**Dependencies**
- Runtime tools: `bash`, `python3`, `cmake`, `ninja`.
- Repository-local Python fetch scripts and their network/resource requirements.
- X11/EGL target support implied by `DDEQP_TARGET=x11_egl`.

**Integration role**
- Acts as a reproducible configure entrypoint in CI/manual workflows for GL conformance testing on radeonsi.
- Couples source/data fetching with configure, reducing “missing asset” failures later.

**Risks / caveats**
- `rm -rf build` is destructive for local build artifacts.
- Hardcoded `x11_egl` target may not match headless/Wayland-only runners.
- No checks for offline mode or already-fetched artifacts.
- No `install` path by design; users expecting system install may be confused.

**Study notes**
- Compare with actual CI job invocation to see if extra CMake flags are injected externally.
- Inspect fetch scripts for pinning/versioning and cache behavior.

---

### `sources/graphics/mesa/src/gallium/drivers/radeonsi/ci/build/conf_piglit.sh`

**Purpose**
- Configures Piglit build with broad API/test coverage for graphics validation.

**Important symbols / configuration**
- `set -e`: fail on first error.
- CMake generator/build type:
  - `-G Ninja`
  - `-DCMAKE_BUILD_TYPE=RelWithDebInfo`
- Piglit feature toggles all set `ON`:
  - DMA-BUF tests
  - GLES1/2/3 tests
  - GLX tests
  - core GL tests
  - `PIGLIT_USE_WAFFLE=ON`
- Prints warning that Piglit is not intended for installation.

**Dependencies**
- `cmake`, `ninja`.
- Piglit source tree expecting these CMake options.
- Waffle library/dev files needed due to `PIGLIT_USE_WAFFLE=ON`.
- Platform capability requirements for enabled test families (GLX, GLES, etc.).

**Integration role**
- Standardizes Piglit configuration for radeonsi CI to maximize test surface.
- Ensures test harness (Waffle) path is used consistently.

**Risks / caveats**
- Uses in-tree configure (`cmake .`) rather than explicit out-of-tree build dir; can pollute source dir.
- Enabling many suites may increase build time and dependency burden.
- GLX-specific tests can be problematic in container/headless environments without X stack.

**Study notes**
- Check whether CI wraps this with environment vars (e.g., display backend, driver paths).
- Validate if any test groups are later filtered at runtime despite being built.

---

### `sources/graphics/mesa/src/gallium/drivers/radeonsi/ci/build/conf_waffle.sh`

**Purpose**
- Configures a Waffle build (window-system abstraction used by test frameworks like Piglit).

**Important symbols / configuration**
- `set -e`.
- Parameterized defaults:
  - `prefix=${PREFIX:-/usr}`
  - `buildtype=${BUILD_TYPE:-debugoptimized}`
- Build dir recreation:
  - `rm -r build`
  - `mkdir build`
- Meson configure:
  - `meson build --prefix $prefix --libdir $prefix/lib/$arch --datadir $prefix/share --buildtype $buildtype`
- Post-check reminder: output should include `Supported platforms: ... gbm ...`.

**Dependencies**
- `meson` (and typically `ninja` downstream).
- Environment variable `arch` is referenced but not defined in script.
- GBM-related deps expected for desired platform support.

**Integration role**
- Produces a Waffle build configured for expected platform backends (notably GBM), supporting downstream Piglit/CI test execution paths.

**Risks / caveats**
- `rm -r build` without `-f` fails if `build` does not exist (fragile first run).
- Unquoted vars (`$prefix`, `$arch`) can break on spaces/special chars.
- `$arch` unset leads to `--libdir /usr/lib/`-style path assumptions; may be wrong on multilib layouts.
- The GBM verification is manual (`echo` only), not enforced.

**Study notes**
- Confirm where `arch` is exported in CI environment.
- Consider whether script should hard-fail if GBM backend is absent rather than relying on manual log inspection.

