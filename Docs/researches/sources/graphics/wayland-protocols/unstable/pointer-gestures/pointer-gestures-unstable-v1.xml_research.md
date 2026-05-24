# Research: sources/graphics/wayland-protocols/unstable/pointer-gestures/pointer-gestures-unstable-v1.xml

Source group: `group-022230-f84c59d6502c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/wayland-protocols/unstable/pointer-gestures/README`

**Purpose**
- Minimal package-level descriptor for the unstable Wayland pointer gestures protocol.
- Identifies protocol scope (“Pointer gestures protocol”) and maintainer ownership.

**Important symbols/configuration**
- Maintainer metadata:
  - `Carlos Garnacho <carlosg@gnome.org>`
  - Handle: `@carlosg`

**Dependencies**
- No technical/runtime dependencies declared here; this is documentation metadata.

**Integration role**
- Serves as entry-point context for the protocol directory and contributor routing (who maintains spec changes).

**Risks**
- Sparse content: no usage/version guidance in this file itself; implementers must rely on XML spec.

**Study notes**
- Treat this as maintainer/ownership metadata only; technical behavior is defined entirely in the XML file.

---

### FILE: `sources/graphics/wayland-protocols/unstable/pointer-gestures/pointer-gestures-unstable-v1.xml`

**Purpose**
- Defines experimental Wayland protocol `pointer_gestures_unstable_v1` for semantic touchpad gestures bound to a `wl_pointer`.
- Standardizes gesture lifecycle signaling for `swipe`, `pinch`, and (since v3) `hold`.

**Important symbols/configuration**
- Global manager interface: `zwp_pointer_gestures_v1` (version `3`)
  - Requests:
    - `get_swipe_gesture(id, pointer)` -> `zwp_pointer_gesture_swipe_v1`
    - `get_pinch_gesture(id, pointer)` -> `zwp_pointer_gesture_pinch_v1`
    - `release` (destructor, since `2`)
    - `get_hold_gesture(id, pointer)` -> `zwp_pointer_gesture_hold_v1` (since `3`)
- Gesture object interfaces (all version `3`):
  - `zwp_pointer_gesture_swipe_v1`
    - Events: `begin(serial,time,surface,fingers)`, `update(time,dx,dy)`, `end(serial,time,cancelled)`
  - `zwp_pointer_gesture_pinch_v1`
    - Events: `begin(...)`, `update(time,dx,dy,scale,rotation)`, `end(...,cancelled)`
    - `scale` is absolute vs begin; `rotation` is delta vs previous begin/update
  - `zwp_pointer_gesture_hold_v1` (since `3`)
    - Events: `begin(...)`, `end(...,cancelled)`; no update stage
- Destructors:
  - `destroy` on gesture objects
  - Manager `release` separate from child gesture object lifetime
- Protocol stability model:
  - Explicitly unstable (`z` prefix, versioned names); backward-incompatible changes may occur via new protocol/interface names.

**Dependencies**
- Core Wayland protocol types/interfaces:
  - `wl_pointer` (input association)
  - `wl_surface` (target surface in begin events)
  - scalar types `uint`, `int`, `fixed`
- Compositor implementation details are intentionally unspecified (gesture detection/cancellation policy).

**Integration role**
- Client side:
  - Bind global `zwp_pointer_gestures_v1`, create per-pointer gesture listeners, react to begin/update/end lifecycles.
  - Defer irreversible UI state until `end(cancelled=0)`.
- Compositor side:
  - Emits semantic gesture streams from touchpad/hardware recognition.
  - Enforces exclusivity: no simultaneous hold/pinch/swipe on same pointer/seat.

**Risks**
- Unstable protocol: ABI/API churn risk across compositor/protocol versions.
- Behavioral variance:
  - Gesture detection thresholds and cancellation causes are implementation-dependent.
  - Clients must handle missing updates, cancellation rollbacks, and differing gesture transition behavior.
- Lifecycle pitfalls:
  - Mismanaging manager/object destruction order can leak resources or drop events.
  - Assumptions about concurrent gesture types on same seat will break (spec forbids simultaneity).

**Study notes**
- Focus first on lifecycle contracts per gesture type:
  - Swipe/Pinch: `begin -> [update]* -> end`
  - Hold: `begin -> end`
- Pay attention to coordinate semantics:
  - `dx/dy` are relative deltas; pinch `scale` is absolute-from-begin; `rotation` is relative-to-previous event.
- Version-aware implementation is required:
  - `release` exists from v2; hold gesture exists from v3 only.

