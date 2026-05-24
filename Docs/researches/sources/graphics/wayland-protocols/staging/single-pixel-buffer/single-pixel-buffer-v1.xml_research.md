# Research: sources/graphics/wayland-protocols/staging/single-pixel-buffer/single-pixel-buffer-v1.xml

Source group: `group-022211-2041211da0ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/wayland-protocols/staging/single-pixel-buffer/README`

**Purpose**
- Minimal metadata file identifying this as the *Single-pixel buffer protocol* and naming maintainer contact.

**Important symbols/configuration**
- No protocol symbols or configuration fields here.
- Maintainer listed: `Simon Ser <contact@emersion.fr> (@emersion)`.

**Dependencies**
- None stated in this file directly.

**Integration role**
- Acts as discovery/ownership metadata for the staging protocol directory.

**Risks**
- Extremely sparse; implementers must rely on the XML spec for all technical behavior.
- Maintainer info may become stale over time if not synced with upstream.

**Study notes**
- Treat this as administrative context only; technical source of truth is `single-pixel-buffer-v1.xml`.

---

### FILE: `sources/graphics/wayland-protocols/staging/single-pixel-buffer/single-pixel-buffer-v1.xml`

**Purpose**
- Defines Wayland staging protocol `single_pixel_buffer_v1` for creating 1×1 `wl_buffer` objects from RGBA values.
- Intended to support cheap solid-color surfaces, typically scaled via another protocol.

**Important symbols/configuration**
- Protocol name: `single_pixel_buffer_v1`.
- Interface: `wp_single_pixel_buffer_manager_v1` (version `1`).
- Requests:
  - `destroy` (destructor): destroys manager object; child objects remain valid.
  - `create_u32_rgba_buffer`:
    - Args: `id` (`new_id` of `wl_buffer`), `r`, `g`, `b`, `a` (`uint`).
    - Semantics: creates a 1×1 buffer.
    - Channel range: `0..0xffffffff`, interpreted as percentage of component intensity.
    - Alpha model: pre-multiplied alpha unless overridden by another extension.
- Lifecycle/versioning note:
  - Staging/testing protocol; compatible additions may bump interface version.
  - Incompatible changes require a new major extension.

**Dependencies**
- Hard dependency on core Wayland object model (`wl_buffer`).
- Spec-level recommendation: compositors supporting this should also support `viewporter` so clients can scale 1×1 buffers.

**Integration role**
- Factory-global pattern: compositor advertises manager global; clients bind and request generated `wl_buffer`.
- Integrates with surface attachment flow through returned `wl_buffer`.
- Complements `viewporter` for practical rendering sizes from a single pixel source.

**Risks**
- Staging status implies API instability risk for downstream consumers.
- Pre-multiplied alpha expectations can cause visual bugs if clients/compositors mismatch blending assumptions.
- Percentage interpretation on full 32-bit channel values may be mishandled by implementations expecting 8-bit color conventions.
- If `viewporter` is absent, usefulness is limited (only literal 1×1 behavior).

**Study notes**
- Verify generated protocol bindings expose `create_u32_rgba_buffer` with exact uint semantics.
- Cross-check compositor behavior for alpha and scaling path with `viewporter`.
- Track upstream version bumps/new major revisions before relying on this in stable client APIs.

