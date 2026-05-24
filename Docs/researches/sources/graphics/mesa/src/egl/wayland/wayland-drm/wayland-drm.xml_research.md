# Research: sources/graphics/mesa/src/egl/wayland/wayland-drm/wayland-drm.xml

Source group: `group-020897-d3dde20620e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/egl/wayland/wayland-drm/meson.build`
- **Purpose:** Builds Mesa’s internal Wayland DRM protocol support as a static library and generates protocol glue from XML.
- **Important symbols/configuration:**  
  - `mod_wl.scan_xml('wayland-drm.xml', server: true, include_core_only: false)` generates C/header protocol artifacts (`wayland_drm_protocol_c`, client/server headers).  
  - `libwayland_drm = static_library('wayland_drm', [...], gnu_symbol_visibility: 'hidden', build_by_default: false)`.
- **Dependencies:** `dep_wayland_server`; include dirs via `inc_include` and local `inc_wayland_drm`.
- **Integration role:** Feeds generated server protocol code plus `wayland-drm.c` into Mesa’s EGL/Wayland stack; hidden symbols indicate private/internal linkage.
- **Risks:** `build_by_default: false` means consumers must explicitly pull this target; protocol/codegen mismatches can break compile-time ABI expectations.
- **Study notes:** Track where `libwayland_drm` is linked from in parent Meson files to understand runtime reachability.

### `sources/graphics/mesa/src/egl/wayland/wayland-drm/wayland-drm.c`
- **Purpose:** Implements server-side `wl_drm` global behavior: client bind/auth, buffer import (prime fd path), format advertisement, and buffer lifecycle callbacks.
- **Important symbols/configuration:**  
  - Core entry points: `wayland_drm_init`, `wayland_drm_uninit`, `bind_drm`.  
  - Request handlers: `drm_authenticate`, `drm_create_buffer`, `drm_create_planar_buffer`, `drm_create_prime_buffer`.  
  - Lifecycle: `destroy_buffer` invokes driver `release_buffer`; `buffer_destroy` destroys resource.  
  - Explicitly rejects legacy GEM-name paths (`create_buffer`, `create_planar_buffer`) with `WL_DRM_ERROR_INVALID_NAME`.  
  - Prime import sets `wl_drm_buffer` metadata and derives `egl_components` from `WL_DRM_FORMAT_*`; then calls callback `reference_buffer(...)` and closes fd.
- **Dependencies:** Wayland server resource/global APIs; generated `wayland-drm-server-protocol.h`; EGL texture component enums (`EGL_TEXTURE_*_WL` / RGB/RGBA).
- **Integration role:** Adapter layer between Wayland protocol objects/resources and backend driver hooks (`authenticate`, `reference_buffer`, `release_buffer`, `is_format_supported`).
- **Risks:**  
  - `egl_components` has no default/fallback for unknown formats; behavior relies on callback/backend handling.  
  - Advertised formats include a fixed set; mismatch with true backend support can cause client failures.  
  - Manual memory/resource handling (malloc/calloc/free, fd close, wl_resource cleanup) is sensitive to error-path correctness.
- **Study notes:** Follow callback implementations in Mesa EGL Wayland backend to see how `driver_buffer` is created/validated and how format support is truly enforced.

### `sources/graphics/mesa/src/egl/wayland/wayland-drm/wayland-drm.h`
- **Purpose:** Declares the internal API and data structures for wl_drm server integration in Mesa.
- **Important symbols/configuration:**  
  - `struct wayland_drm_callbacks` defines driver-facing hooks: auth, import (`reference_buffer`), release, format support query.  
  - `struct wl_drm` stores Wayland global state, device name, callback table, and a private `wl_buffer_interface` marker.  
  - `struct wl_drm_buffer` carries protocol buffer metadata (dimensions, format, plane offsets/strides, EGL component class, backend `driver_buffer`).  
  - `wayland_drm_buffer_get(...)` validates resource type via `wl_resource_instance_of(..., &drm->buffer_interface)`.
- **Dependencies:** Wayland server types/APIs; C `bool`; shared protocol/resource ownership model.
- **Integration role:** Contract between protocol frontend (`wayland-drm.c`) and backend driver code that owns import/release semantics.
- **Risks:** Type-checking depends on correctly setting `drm->buffer_interface` implementation pointer; misuse could cause wrong-cast user-data access.
- **Study notes:** This header is the best map for backend responsibilities and lifetime boundaries of imported buffers.

### `sources/graphics/mesa/src/egl/wayland/wayland-drm/wayland-drm.xml`
- **Purpose:** Canonical Wayland protocol spec (`wl_drm`, version 2) used for code generation and wire-level contract with clients.
- **Important symbols/configuration:**  
  - Interface: `wl_drm` v2.  
  - Errors: `authenticate_fail`, `invalid_format`, `invalid_name`.  
  - Requests: `authenticate`, legacy `create_buffer`/`create_planar_buffer`, v2 `create_prime_buffer(fd)`.  
  - Events: `device`, repeated `format`, `authenticated`, `capabilities`.  
  - Capability enum includes `prime` bit.
- **Dependencies:** Wayland scanner/tooling generates protocol C/headers; DRM FourCC format namespace alignment is documented in comments.
- **Integration role:** Source of truth for generated protocol glue consumed by `wayland-drm.c`; defines backward-compat/legacy request surface even when server rejects some paths.
- **Risks:** Large format enum can drift from actual implementation advertisement/support; protocol keeps legacy requests that must be deliberately rejected or handled.
- **Study notes:** Compare XML-declared semantics with runtime behavior in `bind_drm` and request handlers to identify compatibility gaps (especially legacy buffer creation vs prime-only path).

