# Research: sources/gaming/gamescope/.github/workflows/main.yml

Source group: `group-017855-5fcf1653c10c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/gamescope/.github/workflows/main.yml`

**Purpose**
- Defines GitHub Actions CI for `gamescope` on pushes/PRs to `master` and manual dispatch.
- Validates build matrix variants and runs unit-test coverage collection.

**Important symbols / configuration**
- Workflow triggers:
  - `push.branches: [ master ]`
  - `pull_request.branches: [ master ]`
  - `workflow_dispatch`
- Single job `build`:
  - `runs-on: ubuntu-latest`
  - `container: archlinux:base-devel` (CI executes inside Arch container)
- Build variants:
  - `build-gcc`: default feature auto-detection, warnings as errors (`--werror`)
  - `build-gcc-novr`: explicitly disables OpenVR (`-Denable_openvr_support=false`)
  - `-Dinput_emulation=disabled` in both setups
- Tests/coverage:
  - Reconfigures existing `build-gcc` with `-Db_coverage=true`
  - Runs `meson test --suite gamescope -v`
  - Generates Cobertura-style XML via `gcovr ... -o coverage.xml`
  - Uploads `coverage.xml` as artifact `code coverage`

**Dependencies**
- Toolchain/build: `git`, `meson`, `clang` (installed but clang build step commented), `cmake`
- Graphics/Wayland/X11/Vulkan stack: `wlroots0.18`, `sdl2`, `vulkan-headers`, `xorg-xwayland`, various `libx*`, `libdrm`, `libinput`, `wayland-protocols`
- Media/codec and UI libs: `libavif`, `libheif`, `aom`, `rav1e`, `libdecor`
- Test/coverage: `catch2`, `gcovr`
- Also includes `benchmark`, `pipewire`, `luajit`, `libcap`, `glslang`

**Integration role**
- Acts as quality gate for core compileability and basic test health in Arch-like environment.
- Confirms compatibility with/without VR support and preserves coverage artifact for downstream inspection.

**Risks / limitations**
- Branch filter is `master` only; repos using `main` would not trigger automatically.
- `pacman -Syu` in CI can introduce non-determinism from rolling updates.
- Clang build path exists but is disabled (commented), reducing compiler-coverage breadth.
- Coverage is uploaded as artifact only; no threshold enforcement or PR status gating shown.
- `actions/checkout@v6` and `upload-artifact@v7` are unusual version tags versus common major pins; worth verifying availability/pinning policy.

**Study notes**
- This workflow is Meson/Ninja-first and intentionally strict (`--werror`).
- Reconfigure-in-place (`meson configure`) for coverage indicates one build directory serves both normal build and coverage test run.
- Presence of `wlroots0.18` suggests tight dependency on a specific wlroots ABI/version line.

