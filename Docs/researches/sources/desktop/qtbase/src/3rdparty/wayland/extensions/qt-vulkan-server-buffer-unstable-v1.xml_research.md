# Research: sources/desktop/qtbase/src/3rdparty/wayland/extensions/qt-vulkan-server-buffer-unstable-v1.xml

Source group: `group-014049-775913546369`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/wayland/extensions/README.md`
- **Purpose:** Defines compatibility policy for Qt internal Wayland protocol extensions in this directory.
- **Important symbols/config:** Versioning guidance (`zqt_*_v1` style), backward-compat promise since **Qt 5.4**: existing request/event signatures must stay stable for a published global.
- **Dependencies:** Wayland global/interface model; mixed Qt versions on one system (e.g., statically linked app vs distro compositor).
- **Integration role:** Policy contract for all XML protocols here; explains when rename/remove is required on breaking changes.
- **Risks:** File says extensions are internal and may change/remove; consumers must still handle protocol absence and renamed versions.
- **Study notes:** Distinguish “internal detail” vs “wire compatibility once advertised.”

### `sources/desktop/qtbase/src/3rdparty/wayland/extensions/REUSE.toml`
- **Purpose:** REUSE licensing metadata override for one protocol XML.
- **Important symbols/config:** `version = 1`; annotation for `qt-text-input-method-unstable-v1.xml`; SPDX set to `MIT`; precedence `closest`.
- **Dependencies:** REUSE tooling / SPDX scanners.
- **Integration role:** Ensures license compliance tooling interprets that file correctly.
- **Risks:** Comment indicates uncertainty (“Should it be changed?”), so licensing intent may need review.
- **Study notes:** Compare declared SPDX here with inline license text in target XML for consistency.

### `sources/desktop/qtbase/src/3rdparty/wayland/extensions/brcm.xml`
- **Purpose:** Wayland protocol `brcm` for creating a `wl_buffer` from Broadcom global image data.
- **Important symbols/config:** Interface `qt_brcm` v1; request `create_buffer(id,width,height,data)`.
- **Dependencies:** `wl_buffer`; server advertises global object.
- **Integration role:** Hardware-specific backend path for buffer sharing.
- **Risks:** Unversioned protocol/interface naming (legacy style) raises future compatibility/rename burden; opaque `data` array format is implicit.
- **Study notes:** Track where `data` payload layout is encoded/validated in Qt compositor/client code.

### `sources/desktop/qtbase/src/3rdparty/wayland/extensions/drm-egl-server-buffer.xml`
- **Purpose:** Protocol for server-created buffers in DRM/EGL path.
- **Important symbols/config:** Interface `qt_drm_egl_server_buffer` v1; enum `format { RGBA32, A8 }`; event `server_buffer_created(id,name,width,height,stride,format)`.
- **Dependencies:** `qt_server_buffer` interface; comment says dependency on `wayland-egl` auth.
- **Integration role:** One producer backend feeding generic `qt_server_buffer` consumers.
- **Risks:** Auth/security relies externally on wayland-egl; format enum is narrow.
- **Study notes:** Map `name` semantics (likely backend handle) in implementation files.

### `sources/desktop/qtbase/src/3rdparty/wayland/extensions/hardware-integration.xml`
- **Purpose:** Compositor announces preferred client/server buffer-sharing backends.
- **Important symbols/config:** Interface `qt_hardware_integration` v1; events `client_backend(name)` and `server_backend(name)`.
- **Dependencies:** Backend naming convention shared by both sides.
- **Integration role:** Capability negotiation hinting before buffer extension use.
- **Risks:** String-based backend IDs can drift; typo in description (“compostors”) signals low editorial rigor.
- **Study notes:** Identify canonical backend name list and fallback behavior when unknown.

### `sources/desktop/qtbase/src/3rdparty/wayland/extensions/libhybris-egl-server-buffer.xml`
- **Purpose:** Server-buffer transport for libhybris/EGL environments.
- **Important symbols/config:** Interfaces `qt_libhybris_buffer` (event `add_fd(fd)`) and `qt_libhybris_egl_server_buffer`; event `server_buffer_created(id,qid,num_fds,ints,name,width,height,stride,format)`; enum `RGBA32`.
- **Dependencies:** `qt_server_buffer`; fd passing; wayland-egl auth.
- **Integration role:** Specialized backend bridging hybris buffer metadata + generic Qt server-buffer object.
- **Risks:** Complex multi-part metadata (`num_fds` + `ints` + later `add_fd`) can desync if ordering/validation is weak.
- **Study notes:** Verify exact sequencing guarantees between `server_buffer_created` and `add_fd`.

### `sources/desktop/qtbase/src/3rdparty/wayland/extensions/qt-dmabuf-server-buffer.xml`
- **Purpose:** Internal Qt dma-buf-based implementation path for `qt_server_buffer`.
- **Important symbols/config:** Interface `qt_dmabuf_server_buffer` v1; event `server_buffer_created(id,fd,width,height,stride,offset,fourcc_format)`.
- **Dependencies:** Linux dma-buf support; `qt_server_buffer`.
- **Integration role:** Modern zero/low-copy backend for compositor-to-client shared buffers.
- **Risks:** Explicitly “not part of Qt API” and may change/remove; fd lifetime/ownership correctness is critical.
- **Study notes:** Correlate `fourcc_format` handling with renderer import code.

### `sources/desktop/qtbase/src/3rdparty/wayland/extensions/qt-text-input-method-unstable-v1.xml`
- **Purpose:** Large internal protocol mirroring Qt input method behavior across Wayland client/compositor.
- **Important symbols/config:**  
  - `qt_text_input_method_v1` v1: lifecycle (`destroy`, `enable/disable`), IM event stream (`start_input_method_event` + attributes + `end_input_method_event`), state updates, panel visibility, acknowledgments.  
  - `qt_text_input_method_manager_v1` v1: creates per-seat text-input objects (`get_text_input_method`).
- **Dependencies:** `wl_surface`, `wl_seat`; Qt concepts (`QKeyEvent`, `QInputMethodEvent`, `QInputMethod::*` methods).
- **Integration role:** Core IM bridge for focus, composition/preedit, cursor geometry, locale/direction, and action routing.
- **Risks:** High protocol complexity and ordering constraints (start/end pairs, serial correlation, ack timing) make interoperability bugs likely.
- **Study notes:** Build sequence diagrams for request/event ordering and required client state machine.

### `sources/desktop/qtbase/src/3rdparty/wayland/extensions/qt-texture-sharing-unstable-v1.xml`
- **Purpose:** Unstable Qt texture sharing by string key.
- **Important symbols/config:** Interface `zqt_texture_sharing_v1`; requests `request_image(key)`, `abandon_image(key)`; events `image_failed(key,error_message)`, `provide_buffer(buffer,key)`.
- **Dependencies:** `qt_server_buffer`; shared key namespace semantics.
- **Integration role:** Async lookup/provision channel layered atop server-buffer extension.
- **Risks:** Key collision/lifecycle ambiguity across clients; “unstable” naming signals potential churn.
- **Study notes:** Verify key ownership rules and whether keys are per-client or global.

### `sources/desktop/qtbase/src/3rdparty/wayland/extensions/qt-vulkan-server-buffer-unstable-v1.xml`
- **Purpose:** Internal Vulkan external-memory path for server buffer sharing.
- **Important symbols/config:** Interface `zqt_vulkan_server_buffer_v1`; event `server_buffer_created(id,fd,width,height,memory_size,format)`; fd tied to `GL_EXT_memory_object_fd` concept.
- **Dependencies:** Vulkan external memory + GL memory-object interop expectations; `qt_server_buffer`.
- **Integration role:** GPU-centric backend alternative to dma-buf/shm/etc.
- **Risks:** Cross-API format/size assumptions can break portability; unstable protocol contract.
- **Study notes:** Check how `format` (GL internal format) is mapped in Vulkan-only paths.

### `sources/desktop/qtbase/src/3rdparty/wayland/extensions/qt-windowmanager.xml`
- **Purpose:** Qt-specific window-manager control channel.
- **Important symbols/config:** Interface `qt_windowmanager`; request `open_url(remaining,url)` supports multipart assembly; events `hints(show_is_fullscreen)` and `quit`.
- **Dependencies:** Server-side URL handling policy.
- **Integration role:** Out-of-band control/hinting between Qt clients and compositor/window manager.
- **Risks:** Multipart URL concatenation can be abused or malformed if limits/sanitization are weak; typo in docs (“requst”).
- **Study notes:** Inspect compositor handling for URL size caps and security filtering.

### `sources/desktop/qtbase/src/3rdparty/wayland/extensions/server-buffer-extension.xml`
- **Purpose:** Defines base `qt_server_buffer` object shared by multiple backend protocols.
- **Important symbols/config:** Interface `qt_server_buffer` v1; request `release`.
- **Dependencies:** Producer protocols emit this object via `new_id`.
- **Integration role:** Common abstraction for compositor-managed read-only-ish shared buffers.
- **Risks:** Minimal interface pushes semantics into backend-specific side channels; release/lifetime rules must be uniform.
- **Study notes:** Locate authoritative ownership/lifetime contract in implementation docs/code.

### `sources/desktop/qtbase/src/3rdparty/wayland/extensions/shm-emulation-server-buffer.xml`
- **Purpose:** Software/shared-memory server-buffer backend for testing/debugging.
- **Important symbols/config:** Interface `qt_shm_emulation_server_buffer` v1; enum `format { RGBA32, A8 }`; event `server_buffer_created(id,key,width,height,bytes_per_line,format)` where `key` is `QSharedMemory` key.
- **Dependencies:** `qt_server_buffer`; Qt shared memory mechanism.
- **Integration role:** Non-hardware fallback/emulation path useful on desktop dev environments.
- **Risks:** Intended only for testing; accidental production use may hurt performance and security posture.
- **Study notes:** Confirm build/runtime gating so this backend is excluded or deprioritized in production.

