# Research: sources/graphics/drm/tests/vbltest/meson.build

Source group: `group-020546-a8a73c283cfc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/drm/tests/vbltest/meson.build`

- **Purpose**: Defines build/install rules for the `vbltest` test executable in the DRM test suite.
- **Important symbols/configuration**:
  - `executable('vbltest', files('vbltest.c'), ...)`
  - `c_args: libdrm_c_args` (inherits project-wide libdrm compile flags)
  - `include_directories: [inc_root, inc_tests, inc_drm]`
  - `link_with: [libdrm, libutil]`
  - `install: with_install_tests` (conditional test installation)
- **Dependencies**:
  - Source: `vbltest.c`
  - Internal libs: `libdrm`, `libutil`
  - Shared include dirs from parent Meson scope (`inc_*` variables)
- **Integration role**: Wires the runtime test tool into the project’s test binaries; respects global install policy for test artifacts.
- **Risks**:
  - Hidden coupling to top-level Meson variables (`libdrm_c_args`, `inc_*`, `with_install_tests`); breakage if renamed/removed upstream.
  - `libutil` ABI/API changes can silently affect this test build.
- **Study notes**:
  - Useful entry point for tracing how DRM test binaries are standardized in this tree.
  - Check parent `meson.build` for definitions of `libutil` and install policy behavior.

### `sources/graphics/drm/tests/vbltest/vbltest.c`

- **Purpose**: Interactive DRM vblank event test that measures effective vblank frequency by continuously queueing `DRM_VBLANK_EVENT` requests and handling callbacks.
- **Important symbols/configuration**:
  - CLI options via `getopt`: `-D DEVICE`, `-M MODULE`, `-s` (secondary pipe); `optstr = "D:M:s"`.
  - Global `secondary`: toggles `DRM_VBLANK_SECONDARY` in request type.
  - `struct vbl_info { vbl_count, start }`: state passed through event signal pointer.
  - `vblank_handler(...)`: re-arms next vblank event and prints frequency every 60 events.
  - `drmEventContext evctx`: `version = DRM_EVENT_CONTEXT_VERSION`, `vblank_handler` set.
- **Dependencies**:
  - libdrm APIs: `drmWaitVBlank`, `drmHandleEvent`, `drmEventContext`, `DRM_VBLANK_*` flags.
  - Utility layer: `util_open(device, module)` from `util/kms.h` / `util/common.h`.
  - POSIX I/O/event primitives: `select`, `fd_set`, `gettimeofday`.
- **Integration role**:
  - Serves as a low-level diagnostic/regression tool for DRM vblank event delivery and timing behavior.
  - Fits test utilities that can target explicit DRM device/module selection.
- **Risks**:
  - Uses `DRM_VBLANK_SECONDARY`, which may be deprecated/driver-specific on modern KMS pipelines.
  - Infinite loop with periodic timeout logging can run indefinitely unless stdin is signaled.
  - Minimal error recovery: most libdrm failures exit immediately.
  - Frequency measurement uses wall-clock `gettimeofday` (subject to clock adjustments/jitter), so not a precision benchmark.
  - Signal pointer cast through `unsigned long` assumes compatible pointer-size semantics.
- **Study notes**:
  - Good reference for classic event-driven `drmWaitVBlank` + `drmHandleEvent` flow.
  - Compare with newer atomic/KMS test tools for modern multi-CRTC/pipe handling.
  - If extending, consider monotonic time and explicit CRTC targeting APIs for newer kernels/drivers.

