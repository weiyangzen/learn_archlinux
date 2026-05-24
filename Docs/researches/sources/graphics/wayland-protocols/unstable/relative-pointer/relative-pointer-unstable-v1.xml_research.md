# Research: sources/graphics/wayland-protocols/unstable/relative-pointer/relative-pointer-unstable-v1.xml

Source group: `group-022232-c0c70be240cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/unstable/relative-pointer/README`

- **Purpose**: Minimal ownership metadata for the unstable relative pointer protocol.
- **Important symbols/configuration**: Lists maintainer `Jonas Ådahl`; no protocol constants, versioning, or behavioral config here.
- **Dependencies**: Human/process dependency only (who maintains spec changes).
- **Integration role**: Acts as a maintenance pointer for contributors reviewing or proposing protocol updates.
- **Risks**: Sparse documentation; implementers must rely on the XML spec for all technical behavior.
- **Study notes**: Treat this file as provenance/contact context, not implementation guidance.

## FILE: `sources/graphics/wayland-protocols/unstable/relative-pointer/relative-pointer-unstable-v1.xml`

- **Purpose**: Defines Wayland unstable v1 protocol `relative_pointer_unstable_v1` for relative pointer motion that is not clipped by screen edges/barriers.
- **Important symbols/configuration**:
- `zwp_relative_pointer_manager_v1` (global, version `1`): factory interface.
- `get_relative_pointer(id, pointer)`: binds a `zwp_relative_pointer_v1` to a `wl_pointer`.
- `zwp_relative_pointer_v1` (version `1`): per-pointer event channel.
- `relative_motion` event fields: `utime_hi`, `utime_lo` (64-bit microsecond timestamp split), `dx`, `dy`, `dx_unaccel`, `dy_unaccel`.
- Lifecycle via `destroy` destructors on manager/object.
- Explicit unstable warning: backward-incompatible changes may occur across protocol-name/version bumps.
- **Dependencies**:
- Core Wayland objects: `wl_registry` (for global discovery), `wl_pointer`, and seat focus semantics from core input model.
- Client codegen/bindings from Wayland XML protocol files.
- **Integration role**:
- Adds relative motion stream alongside normal `wl_pointer` events.
- Intended for apps needing unconstrained motion deltas (for example camera/look controls), while still using `wl_pointer` for buttons/focus.
- Keeps relative stream logically tied to same seat focus as the associated `wl_pointer`.
- **Risks**:
- Unstable protocol namespace (`zwp_*_v1`) means API/ABI churn risk for clients/compositors.
- Event ordering is not guaranteed relative to `wl_pointer.motion`; consumers must not assume strict pairing/order.
- `dx_unaccel/dy_unaccel` are pre-acceleration but not guaranteed true raw device deltas.
- Relative events may appear without absolute motion and vice versa; naive synchronization logic can break.
- Timestamp split handling can be implemented incorrectly if 64-bit reconstruction is mishandled.
- **Study notes**:
- Implement buffering/state machines that tolerate independent absolute/relative streams.
- Reconstruct timestamp as `(utime_hi << 32) | utime_lo` and treat as microseconds.
- Gate behavior by protocol availability/version at runtime; keep fallback paths for compositors without this global.
- Preserve clear distinction between accelerated (`dx/dy`) and unaccelerated (`dx_unaccel/dy_unaccel`) semantics in input pipelines.

