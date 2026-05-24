# Research: sources/graphics/wayland-protocols/staging/ext-idle-notify/ext-idle-notify-v1.xml

Source group: `group-022200-f1beb0d4c527`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/wayland-protocols/staging/ext-idle-notify/README`

**Purpose**
- Minimal metadata for the staging protocol: identifies this as the `idle_notify` protocol and names maintainer contact.

**Important symbols/configuration**
- Maintainer entry: `Simon Ser <contact@emersion.fr> (@emersion)`.
- No protocol semantics, versioning, or build/config knobs here.

**Dependencies**
- Indirectly depends on the XML spec file in the same directory for actual protocol definition.

**Integration role**
- Repository bookkeeping/documentation anchor for ownership and review routing.

**Risks**
- Sparse content: implementers cannot infer behavior from README alone and must consult XML spec.
- Potential staleness if maintainer/contact changes and README is not updated.

**Study notes**
- Treat as index metadata only; technical analysis should focus on `ext-idle-notify-v1.xml`.


### FILE: `sources/graphics/wayland-protocols/staging/ext-idle-notify/ext-idle-notify-v1.xml`

**Purpose**
- Defines Wayland staging protocol `ext_idle_notify_v1` for clients to monitor seat idle state via notification objects.
- Supports two tracking modes: general idle state (affected by idle inhibitors) and input-only idle state (ignores inhibitors).

**Important symbols/configuration**
- Protocol: `ext_idle_notify_v1`.
- Interfaces:
  - `ext_idle_notifier_v1` (version `2`): manager/global clients bind to.
  - `ext_idle_notification_v1` (version `2`): per-subscription state machine.
- Requests on manager:
  - `destroy` (destructor): manager object destroyed; child notifications remain valid.
  - `get_idle_notification(id, timeout:uint, seat:wl_seat)`: creates notification influenced by idle inhibitors.
  - `get_input_idle_notification(...)` (`since=2`): creates notification that ignores idle inhibitors and tracks user input activity only.
- Notification object behavior:
  - `destroy` (destructor).
  - Events: `idled`, `resumed`.
  - Event ordering constraints:
    - No duplicate `idled` without `resumed`.
    - No duplicate `resumed` without `idled`.
    - `resumed` cannot occur before first `idled`.
- Timeout semantics:
  - `timeout` is minimum idle duration in milliseconds.
  - `timeout=0` is valid and requests notification as soon as seat is inactive.

**Dependencies**
- Core Wayland type: `wl_seat`.
- Behavioral interaction with idle inhibition concept (`zwp_idle_inhibitor_v1` referenced in description for semantics).
- Requires compositor support for this staging global and correct event/state tracking.

**Integration role**
- Client side: power/session helpers, status daemons, lock/screen tools subscribe to idle transitions.
- Compositor side: emits state transitions per seat and per notification object with strict protocol-state correctness.
- Versioned evolution point: v2 adds input-only monitoring path without breaking v1 behavior.

**Risks**
- Semantics are compositor-specific for what counts as “activity” (input, presence sensor, etc.), so cross-compositor behavior can differ.
- Easy implementation bug surface in event ordering/state machine; protocol errors are explicitly defined.
- Confusion risk between `get_idle_notification` vs `get_input_idle_notification` can lead to wrong inhibitor behavior.
- As a `staging` protocol, API/semantics may still evolve versus stable protocols.

**Study notes**
- Model each notification object as a two-state automaton (`active`/`idle`) with strict transition guards.
- Track constructor origin (idle-sensitive vs input-only) as part of object state to enforce inhibitor semantics.
- Validate timeout edge case (`0`) and multi-seat behavior explicitly in tests.

