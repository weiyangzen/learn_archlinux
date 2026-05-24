# Research: sources/graphics/wayland-protocols/unstable/pointer-constraints/pointer-constraints-unstable-v1.xml

Source group: `group-022229-13aee80e2fa8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wayland-protocols/unstable/pointer-constraints/README`

**Purpose**
- Minimal module marker for the unstable Wayland pointer constraints protocol.
- Identifies maintainer contact (`Jonas Ådahl`) for protocol ownership/questions.

**Important symbols/configuration**
- No protocol symbols or runtime config here; only metadata.

**Dependencies**
- Indirectly depends on the XML spec file in the same directory for actual interface definitions.

**Integration role**
- Acts as lightweight provenance/ownership documentation in the protocol tree.

**Risks**
- Very sparse: no usage guidance, versioning notes, or migration hints beyond what exists in XML.

**Study notes**
- Treat this as attribution only; real behavior is fully specified in `pointer-constraints-unstable-v1.xml`.

---

## `sources/graphics/wayland-protocols/unstable/pointer-constraints/pointer-constraints-unstable-v1.xml`

**Purpose**
- Defines unstable Wayland protocol `pointer_constraints_unstable_v1` for pointer locking and confinement on `wl_surface`.
- Supports two constraint modes: lock pointer position or confine pointer to a region.

**Important symbols/configuration**
- Global manager interface: `zwp_pointer_constraints_v1` (v1).
- Factory requests: `lock_pointer(...) -> zwp_locked_pointer_v1`, `confine_pointer(...) -> zwp_confined_pointer_v1`.
- Error enum: `already_constrained` when another constraint is active/requested for same surface+seat pointer context.
- Lifetime enum: `oneshot` (defunct after deactivation), `persistent` (may reactivate).
- Constraint objects:
  - `zwp_locked_pointer_v1`: requests `set_cursor_position_hint`, `set_region`; events `locked`, `unlocked`.
  - `zwp_confined_pointer_v1`: request `set_region`; events `confined`, `unconfined`.
- Region semantics: effective constraint region is intersection of provided `wl_region` and surface input region; `null` region means input region.
- Buffering semantics: region updates and cursor hint are double-buffered and applied via `wl_surface.commit`.

**Dependencies**
- Core Wayland objects: `wl_surface`, `wl_pointer`, `wl_region`.
- Behavioral coupling to `wl_surface.commit` for state application.
- Interop note with relative pointer protocol: lock suppresses `wl_pointer.motion`, but relative events can still come from `wp_relative_pointer` objects.
- Input events interactions: axis/button unaffected by lock; confinement region updates may emit `wl_pointer.motion` on warp.

**Integration role**
- Compositor advertises global; clients bind and request per-surface constraints.
- Typical use cases: FPS camera capture (lock + relative motion), bounded interaction zones (confine).
- Enforces seat/surface exclusivity: one active/requested constraint across seat pointers for a surface.

**Risks**
- Unstable protocol: backward-incompatible changes expected before stabilization.
- Activation is not guaranteed; compositor may never satisfy activation conditions and need not error.
- Lifetime/object lifecycle pitfalls: objects become defunct after certain events (especially `oneshot`) and must be destroyed correctly.
- Event-model surprises: compositor warps may generate `wl_pointer.motion` (confine path) or suppress relative events in specific warp scenarios.
- Potential implementation ambiguity in compositor policy (when to activate, whether to warp, whether to unconfine on region change).

**Study notes**
- Model this as an async state machine: `requested -> active (event) -> deactivated (event) -> defunct/reactivatable` by lifetime.
- Pay close attention to focus and in-region preconditions guaranteed at activation time.
- Track double-buffered updates with commit boundaries to avoid stale assumptions.
- Note minor doc inconsistency: one sentence references `wp_locked_pointer.unlock` while event is named `unlocked`; likely wording artifact, not extra API.

