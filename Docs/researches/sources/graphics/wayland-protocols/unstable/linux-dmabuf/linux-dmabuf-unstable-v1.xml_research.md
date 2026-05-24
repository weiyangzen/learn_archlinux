# Research: sources/graphics/wayland-protocols/unstable/linux-dmabuf/linux-dmabuf-unstable-v1.xml

Source group: `group-022227-dfc3f2e4159a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/unstable/linux-dmabuf/README`

**Purpose**
- Declares this `unstable/linux-dmabuf` copy as legacy/back-compat only; canonical protocol lives under `stable/`.

**Important symbols/configuration**
- Maintainers: Pekka Paalanen, Daniel Stone.
- Key status signal: “marked stable” + “no longer used”.

**Dependencies**
- No technical API content here; acts as metadata/signpost.

**Integration role**
- Prevents consumers from treating this unstable path as authoritative.
- Helps tooling/docs route users to stable protocol definitions.

**Risks**
- Implementers may still target this file tree and miss newer stable changes.
- Back-compat retention can create version confusion in codegen/build scripts.

**Study notes**
- Treat this file as deprecation notice; validate against `stable/` before implementing.

---

## FILE: `sources/graphics/wayland-protocols/unstable/linux-dmabuf/feedback.rst`

**Purpose**
- Explains linux-dmabuf feedback model and practical client/compositor behavior for selecting optimal buffer allocation (device + format/modifier + flags).

**Important symbols/configuration**
- Core concepts: `main_device`, ordered preference `tranches`, `scanout` tranche flag.
- Client flows: `get_default_feedback`, `get_surface_feedback`, react on `done`, iterate tranches until allocation/import works.
- Compositor guidance: resend feedback when optimization context changes (fullscreen, scanout candidacy, multi-device), keep fallback path.
- Wire/data encoding:
  - `dev_t` sent via array; compare devices with `drmDevicesEqual` (not raw `dev_t` equality).
  - `format_table` entry struct: `{uint32_t format; uint32_t pad; uint64_t modifier;}`.

**Dependencies**
- DRM/KMS concepts and DMA-BUF.
- libdrm (`drmGetDeviceFromDevId`, `drmDevicesEqual`).
- EGL extensions: `EGL_EXT_device_drm_render_node`, fallback `EGL_EXT_device_drm`.
- Vulkan extension: `VK_EXT_physical_device_drm`.

**Integration role**
- Serves as behavioral contract supplement to XML protocol: how to use feedback events to minimize copies, enable scanout, and preserve fallback importability.

**Risks**
- Changing `main_device` dynamically can break clients that cannot switch allocation device.
- Without explicit modifiers, cross-device allocation risks implicit non-linear/linear mismatch.
- Sending scanout-only formats without texturing fallback can cause hard failures.
- Excessive identical feedback resends can trigger pointless client reallocations.

**Study notes**
- Tranche ordering is preference-critical.
- “Must still import on main device” is the central safety invariant.
- Reallocation suppression (detect unchanged optimal tuple) is important for performance stability.

---

## FILE: `sources/graphics/wayland-protocols/unstable/linux-dmabuf/linux-dmabuf-unstable-v1.xml`

**Purpose**
- Full Wayland protocol spec for DMA-BUF buffer creation and (v4+) feedback negotiation, retained as unstable v1 copy for compatibility.

**Important symbols/configuration**
- Protocol/interface versions:
  - `zwp_linux_dmabuf_v1` version `5`
  - `zwp_linux_buffer_params_v1` version `5`
  - `zwp_linux_dmabuf_feedback_v1` version `5`
- Factory/API:
  - `create_params` -> `zwp_linux_buffer_params_v1`
  - deprecated events from v4: `format`, `modifier`
  - v4 requests: `get_default_feedback`, `get_surface_feedback`
- Buffer params:
  - `add(fd, plane_idx, offset, stride, modifier_hi/lo)`
  - creation modes: async `create` (`created`/`failed`) and immediate `create_immed`
  - strict one-shot object semantics (`already_used` error)
  - error enum: `already_used`, `plane_idx`, `plane_set`, `incomplete`, `invalid_format`, `invalid_dimensions`, `out_of_bounds`, `invalid_wl_buffer`
  - flags bitfield: `y_invert`, `interlaced`, `bottom_first`
- Feedback object events:
  - atomic update framing via `done`
  - `format_table(fd,size)` + tranche events:
    `main_device`, `tranche_target_device`, `tranche_formats`, `tranche_flags(scanout)`, `tranche_done`

**Dependencies**
- DRM fourcc/modifier ecosystem (`drm_fourcc.h`, AddFB2 semantics).
- DMA-BUF coherency/synchronization model (implicit sync unless extended elsewhere).
- Uses Wayland object lifecycle and protocol error model.

**Integration role**
- Defines compositor-client contract for dma-buf importability, buffer lifecycle, fallback behavior, and runtime optimization via feedback.
- Bridges old advertisement model (`format`/`modifier`) to newer feedback-based negotiation.

**Risks**
- `create_immed` has compositor-defined failure handling; can be fatal or produce invalid wl_buffer.
- Plane/modifier mismatches and bounds errors are fatal protocol errors.
- Client misuse after `create`/`create_immed` violates one-shot semantics.
- Legacy implicit-modifier paths can be fragile across multi-device setups.

**Study notes**
- Prioritize v4+ feedback path; treat old `format`/`modifier` as deprecated compatibility surface.
- Understand distinction: client-visible argument errors (fatal) vs runtime import failures (`failed` event).
- The protocol text explicitly warns this unstable copy is non-canonical; cross-check stable XML for authoritative behavior.

