# Research: sources/graphics/wayland-protocols/stable/linux-dmabuf/linux-dmabuf-v1.xml

Source group: `group-022185-5c2753424294`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/wayland-protocols/stable/linux-dmabuf/README`

- **Purpose**: Minimal module identity file for the `linux-dmabuf` stable Wayland protocol, mainly declaring maintainership.
- **Important symbols/configuration**: No protocol symbols; only maintainer metadata:
  - Pekka Paalanen
  - Daniel Stone
- **Dependencies**: None directly expressed in this file.
- **Integration role**: Administrative anchor for ownership/review routing within the `wayland-protocols` tree.
- **Risks**: Very low technical risk; potential process risk if maintainer info becomes stale.
- **Study notes**: Treat as provenance/contact metadata, not implementation or behavioral spec.

---

### FILE: `sources/graphics/wayland-protocols/stable/linux-dmabuf/feedback.rst`

- **Purpose**: Normative guidance and implementation notes for `linux-dmabuf` feedback negotiation between compositor and client (optimal device/format/modifier selection).
- **Important symbols/configuration**:
  - Core concepts: `main_device`, ordered **tranches**, `scanout` tranche flag.
  - Client flows: `get_default_feedback`, `get_surface_feedback`, tranche iteration, re-negotiation on `done`.
  - Device encoding: `dev_t` via wire array; compare DRM devices with `drmDevicesEqual` (not raw `dev_t` equality).
  - `format_table` layout: repeated `{uint32 format, uint32 pad, uint64 modifier}` entries.
  - Explicit caution: when allocating on non-`main_device` without explicit modifiers, force linear layout.
- **Dependencies**:
  - Wayland protocol objects/events (`zwp_linux_dmabuf_feedback_v1`, `wp_linux_buffer_params.create`).
  - DRM/libdrm (`drmGetDeviceFromDevId`, `drmDevicesEqual`).
  - EGL extensions: `EGL_EXT_device_drm_render_node`, fallback `EGL_EXT_device_drm`.
  - Vulkan extension: `VK_EXT_physical_device_drm`.
- **Integration role**: Bridges protocol primitives to real allocator/import strategy across rendering and scanout paths; provides policy guidance for compositor tranche construction and client fallback logic.
- **Risks**:
  - Mis-handling device identity (`dev_t` comparison bug) can pick wrong allocation path.
  - Dynamic `main_device` changes can break clients that cannot switch devices at runtime.
  - Sending unsupported scanout-only formats without texturing fallback can cause import failures.
  - Implicit-modifier edge cases can produce corrupted interpretation if linear/non-linear assumptions diverge.
- **Study notes**:
  - Preference ordering is semantically important: first working tranche should be chosen.
  - Feedback updates are atomic at `done`; reallocation should be suppressed when parameters unchanged.
  - Compositor policy controls tranche richness (scanout, intermediate conversion paths, multi-device setups).

---

### FILE: `sources/graphics/wayland-protocols/stable/linux-dmabuf/linux-dmabuf-v1.xml`

- **Purpose**: Canonical XML protocol definition for `linux_dmabuf_v1` (version 5), including factory, buffer params lifecycle, and feedback object/event model.
- **Important symbols/configuration**:
  - Interfaces:
    - `zwp_linux_dmabuf_v1`: factory (`create_params`, feedback requests, deprecated `format`/`modifier` events).
    - `zwp_linux_buffer_params_v1`: plane collection + buffer creation (`add`, `create`, `create_immed`, `created`, `failed`).
    - `zwp_linux_dmabuf_feedback_v1`: feedback transport (`format_table`, `main_device`, tranche events, `done`).
  - Error enums (`zwp_linux_buffer_params_v1.error`): `already_used`, `plane_idx`, `plane_set`, `incomplete`, `invalid_format`, `invalid_dimensions`, `out_of_bounds`, `invalid_wl_buffer`.
  - Flags:
    - Buffer create flags: `y_invert`, `interlaced`, `bottom_first`.
    - Feedback tranche flag: `scanout`.
  - Version semantics:
    - `format`/`modifier` events deprecated since v4.
    - `get_default_feedback`/`get_surface_feedback` added in v4.
    - v5 requires all planes to share same modifier (`invalid_format` otherwise).
- **Dependencies**:
  - Wayland core objects (`wl_surface`, `wl_buffer`).
  - DRM FourCC/modifier definitions (via `drm_fourcc.h` semantics).
  - Kernel dma-buf coherence/synchronization behavior (implicit sync by default unless extension overrides).
- **Integration role**: Defines wire contract that compositor/client implementations and generated protocol bindings must follow; enables robust fallback (`create` + `failed`) and advanced optimization (feedback tranches).
- **Risks**:
  - `create_immed` has implementation-defined failure behavior (fatal vs failed wl_buffer path), increasing portability/test complexity.
  - Strict single-use semantics for params object; misuse triggers protocol errors.
  - Multiplanar/modifier/stride/offset validation errors are often fatal protocol errors.
  - Feedback consumers must treat full parameter set as atomic per `done`; partial state use can mis-negotiate.
- **Study notes**:
  - Distinguish protocol-level argument errors (fatal) vs runtime import failure (`failed` event path).
  - Track deprecation boundary at v4 when auditing legacy clients/compositors.
  - Feedback tranches are preference-ranked and tied by `tranche_done`; indices reference external `format_table` blob, not inline format/modifier tuples.

