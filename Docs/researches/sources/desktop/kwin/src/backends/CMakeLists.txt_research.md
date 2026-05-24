# Research: sources/desktop/kwin/src/backends/CMakeLists.txt

Source group: `group-011239-c25b1a9a44c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/backends/CMakeLists.txt`

### Purpose
Top-level backend build wiring for KWin’s `backends` subtree. It decides which backend modules are included in the build and delegates actual build logic to each backend’s own `CMakeLists.txt`.

### Important Symbols / Configuration
- `add_subdirectory(drm)`
- `add_subdirectory(fakeinput)`
- `add_subdirectory(libinput)`
- `add_subdirectory(virtual)`
- `add_subdirectory(wayland)`
- Conditional block:
  - `if (X11_XCB_FOUND) ... add_subdirectory(x11) ... endif()`

Key config gate is `X11_XCB_FOUND`, which controls whether the X11 backend is built.

### Dependencies
- Build-time dependency on CMake.
- Implicit dependency on detection of X11/XCB (`X11_XCB_FOUND`), likely set by upstream `find_package`/module checks outside this file.
- Structural dependency on the existence of each listed backend directory.

### Integration Role
Acts as a backend aggregator:
- Always includes DRM, fakeinput, libinput, virtual, and wayland backend trees.
- Optionally includes X11 backend when XCB support is available.
This file is a routing/selection point rather than implementation logic.

### Risks / Gotchas
- If `X11_XCB_FOUND` is misdetected, X11 backend may be unintentionally omitted or attempted without proper support.
- Any directory rename/removal in backend folders will break configure stage unless this file is updated.
- Backend inclusion policy is encoded here; platform/build variants depend on this gate list staying aligned with actual project support policy.

### Study Notes
- Follow-up reading should focus on each backend subdirectory `CMakeLists.txt` to see targets, feature flags, and platform constraints.
- Locate where `X11_XCB_FOUND` is defined to understand full conditional build matrix.

