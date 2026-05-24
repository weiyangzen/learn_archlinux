# Research: sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/CMakeLists.txt

Source group: `group-014615-5bf16dc77dfd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/CMakeLists.txt`

### Purpose
Top-level build gate and feature switchboard for Qt Wayland hardware-integration client plugins. It conditionally includes plugin subdirectories based on configured Qt features.

### Important symbols / configuration
- `if (NOT TARGET Qt::WaylandClient) return()`
  - Hard gate: skips all hardware-integration plugin setup unless `Qt::WaylandClient` target exists.
- Feature flags controlling plugin inclusion:
  - `QT_FEATURE_wayland_egl` → `wayland-egl`
  - `QT_FEATURE_wayland_brcm` → `brcm-egl`
  - `QT_FEATURE_wayland_drm_egl_server_buffer` → `drm-egl-server`
  - `QT_FEATURE_wayland_libhybris_egl_server_buffer` → `libhybris-egl-server`
  - `QT_FEATURE_wayland_shm_emulation_server_buffer` → `shm-emulation-server`
  - `QT_FEATURE_wayland_dmabuf_server_buffer` → `dmabuf-server`
  - `QT_FEATURE_wayland_vulkan_server_buffer` → `vulkan-server`

### Dependencies
- Direct dependency on CMake target presence: `Qt::WaylandClient`.
- Indirect dependency on Qt feature system (`QT_FEATURE_*` values set elsewhere in Qt configure/build logic).
- Structural dependency on corresponding subdirectories existing with valid CMake content.

### Integration role
Acts as an aggregation layer in the Wayland hardware integration plugin tree:
- Decides which backend-specific plugin modules are part of the build.
- Keeps platform/backend support modular and feature-driven.
- Prevents invalid builds when Wayland client support is absent.

### Risks
- Misconfigured or unexpected `QT_FEATURE_*` values can silently exclude needed plugins.
- Missing subdirectory or broken child `CMakeLists.txt` causes configure/build failures once a feature is enabled.
- Early `return()` may hide why plugins are absent if `Qt::WaylandClient` target is not created upstream.

### Study notes
- This file contains orchestration only; implementation details live in each listed subdirectory.
- To trace effective plugin set, inspect:
  1. Where each `QT_FEATURE_wayland_*` is defined/evaluated.
  2. Child plugin CMake files for target names and link requirements.
- “Generated from `client.pro`” indicates qmake-to-CMake migration lineage; useful when cross-referencing older Qt build docs.

