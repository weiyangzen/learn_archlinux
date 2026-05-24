# Research: sources/graphics/wayland-protocols/staging/ext-image-copy-capture/ext-image-copy-capture-v1.xml

Source group: `group-022202-e7b256c453f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wayland-protocols/staging/ext-image-copy-capture/README`

- **Purpose**: Minimal protocol stub naming the extension (“Image Copy Capture protocol”) and maintainers.
- **Important symbols/config**: No technical symbols, versioning, or build/runtime config here.
- **Dependencies**: None declared in this file.
- **Integration role**: Metadata/ownership pointer for the staging protocol; actual contract lives in the XML.
- **Risks**: Easy to overlook because it contains no usage guidance or compatibility notes; consumers must read XML for behavior.
- **Study notes**: Use this file mainly for maintainer context; treat it as non-normative.

## `sources/graphics/wayland-protocols/staging/ext-image-copy-capture/ext-image-copy-capture-v1.xml`

- **Purpose**: Defines a staged Wayland protocol for compositor-driven image capture into client-provided buffers (outputs/toplevel-like sources), including optional cursor compositing and separate pointer-cursor capture flow.
- **Important symbols/configuration**:
  - `ext_image_copy_capture_manager_v1`: entrypoint; `create_session`, `create_pointer_cursor_session`; option bitfield `paint_cursors`; error `invalid_option`.
  - `ext_image_copy_capture_session_v1`: publishes buffer constraints via `shm_format`, `dmabuf_device`, `dmabuf_format`, `buffer_size`, batch-terminated by `done`; frame lifecycle via `create_frame`; error `duplicate_frame`; terminal `stopped`.
  - `ext_image_copy_capture_frame_v1`: per-frame ops `attach_buffer`, `damage_buffer`, `capture`; success events `transform`, `damage`, `presentation_time`, `ready`; failure `failed(reason)` with `unknown|buffer_constraints|stopped`; errors `no_buffer`, `invalid_buffer_damage`, `already_captured`.
  - `ext_image_copy_capture_cursor_session_v1`: cursor metadata channel with `enter/leave/position/hotspot`; one-time `get_capture_session`; error `duplicate_session`.
- **Dependencies**:
  - Core Wayland types: `wl_buffer`, `wl_pointer`, `wl_shm.format`, `wl_output.transform`.
  - External source object: `ext_image_capture_source_v1` (defined in another protocol/interface).
  - DMA-BUF/DRM concepts: device `dev_t`, DRM format codes/modifiers.
- **Integration role**:
  - Serves as capture transport contract between capture clients (screen tools, streaming, remoting) and compositors.
  - Works as a negotiated-constraints pipeline: compositor advertises valid buffer allocations, client submits matching buffers, compositor fills and signals readiness.
  - Cursor capture path can be decoupled from main image stream for precise pointer metadata handling.
- **Risks and edge cases**:
  - **State-machine strictness**: single live frame per session; single `capture` per frame; post-capture mutation calls are protocol errors.
  - **Constraint churn**: compositor may resend constraints; stale buffers trigger `failed(buffer_constraints)` and require reallocation.
  - **Blocking semantics**: `capture` may wait indefinitely for content change after first success; clients need timeout/cancellation strategy.
  - **Damage correctness**: invalid rectangles are fatal protocol errors; poor damage tracking harms performance or correctness.
  - **Cursor timing**: `hotspot` effectiveness is deferred until next frame `ready`; naive immediate application can desync rendering.
  - **Session stop handling**: `stopped` can occur for source destruction/user action/runtime failure; robust teardown required.
- **Study notes**:
  - Treat this as a staged protocol: backward-compatible changes may appear with version bumps.
  - Focus on event ordering guarantees (`constraints -> done`, frame metadata before `ready`, terminal `ready/failed` then destroy frame).
  - Implement as explicit finite-state machines for manager/session/frame/cursor-session to avoid protocol violations.

