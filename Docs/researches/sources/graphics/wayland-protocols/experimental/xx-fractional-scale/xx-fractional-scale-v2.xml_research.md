# Research: sources/graphics/wayland-protocols/experimental/xx-fractional-scale/xx-fractional-scale-v2.xml

Source group: `group-022178-ed694201df25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/wayland-protocols/experimental/xx-fractional-scale/README`

**Purpose**
- Minimal metadata stub for the experimental `xx fractional scale v2` Wayland protocol.
- Identifies maintainer ownership for spec evolution/review.

**Important symbols/configuration**
- Protocol label: `xx fractional scale v2`.
- Maintainer contact:
  - `Xaver Hugl <xaver.hugl@kde.org>`
  - handle `@Zamundaaa`.

**Dependencies**
- No runtime/code dependencies in this file; acts as project/process metadata tied to the XML spec in the same directory.

**Integration role**
- Serves as discovery/attribution entry point for contributors packaging or tracking experimental protocol status.

**Risks**
- Extremely sparse; no status/versioning policy, stability guarantees, or migration notes.
- Consumers must rely on XML and broader Wayland-protocols conventions for behavior.

**Study notes**
- Treat as ownership hint only.
- For implementation behavior, defer to `xx-fractional-scale-v2.xml` and generated protocol bindings.

---

### FILE: `sources/graphics/wayland-protocols/experimental/xx-fractional-scale/xx-fractional-scale-v2.xml`

**Purpose**
- Defines experimental Wayland protocol `xx_fractional_scale_v2` enabling compositor and client to communicate fractional surface scale in logical vs pixel coordinate spaces.
- Adds bidirectional scale signaling beyond integer `wl_surface` scaling assumptions.

**Important symbols/configuration**
- **Protocol**: `xx_fractional_scale_v2`.
- **Manager interface**: `xx_fractional_scale_manager_v2` (v1)
  - `get_fractional_scale(id, surface)` creates per-`wl_surface` scaling object.
  - `destroy` destructor for manager object.
  - Error enum:
    - `fractional_scale_exists` (0): only one fractional-scale object per surface.
- **Per-surface interface**: `xx_fractional_scale_v2` (v1)
  - Event `scale_factor(scale_8_24:uint)`: compositor advertises scale.
  - Request `set_scale_factor(scale_8_24:uint)`: client advertises its scale.
  - `destroy` resets associated surface scale back to `1`.
  - Error enum:
    - `invalid_scale` (0): raised when client sends zero.
- **Numeric encoding**: 8.24 fixed-point (`uint`) for scale values.
- **Protocol constraints**
  - Compositor must not send zero scale.
  - Client must not send zero scale.
  - Initial compositor/client scales are `1`.

**Dependencies**
- Direct Wayland dependency on `wl_surface` lifecycle and object model (`new_id`, per-surface association).
- Implicit dependency on compositor/client support for fixed-point conversion and consistent coordinate transforms.

**Integration role**
- A negotiated auxiliary surface interface:
  - Compositor side: emit `scale_factor` when effective scale changes.
  - Client side: adjust rendering/buffer size and report chosen request-space scale via `set_scale_factor`.
- Enables higher-fidelity rendering on fractional DPI setups while preserving explicit protocol-level coordinate semantics.

**Risks**
- **Experimental namespace (`xx_`)**: unstable; potential incompatible changes/removal.
- **Mismatch risk**: if client and compositor scales diverge, compositor may resample, causing blur/artifacts.
- **Lifecycle/error handling**: creating duplicate per-surface objects or sending zero scale triggers protocol errors (can disconnect misbehaving clients).
- **Precision/interop risk**: incorrect 8.24 encode/decode can produce subtle sizing/input bugs.
- **Reset semantics**: destroying interface resets scale to `1`; clients/compositors must re-synchronize expectations.

**Study notes**
- Model this as two coordinate spaces:
  - logical space for content intent,
  - pixel space for buffers.
- Validate conversion path and rounding policy for 8.24 values in both directions.
- Audit event/request ordering in client code: apply new compositor scale, rerender, commit promptly.
- Confirm per-surface singleton enforcement in compositor implementation.

