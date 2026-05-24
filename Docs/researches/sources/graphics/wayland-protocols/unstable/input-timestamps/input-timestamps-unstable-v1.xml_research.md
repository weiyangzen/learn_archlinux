# Research: sources/graphics/wayland-protocols/unstable/input-timestamps/input-timestamps-unstable-v1.xml

Source group: `group-022225-0c0bcf8aa4d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/unstable/input-timestamps/README`

**Purpose**
- Minimal descriptor for the unstable Wayland input-timestamps protocol: provides high-resolution timestamps for input events.
- Records maintainer ownership (`Alexandros Frantzis`, Collabora context).

**Important symbols/configuration**
- No protocol symbols here; this file acts as a pointer/summary and maintainer metadata.

**Dependencies**
- Implicitly tied to Wayland protocol definitions in the sibling XML file.

**Integration role**
- Entry-point documentation for humans browsing protocol directories; signals scope and responsible maintainer.

**Risks**
- Very sparse content; implementers must rely on XML spec details and may miss lifecycle/compat warnings if they read only README.

**Study notes**
- Treat this README as an index, not normative behavior documentation.


## FILE: `sources/graphics/wayland-protocols/unstable/input-timestamps/input-timestamps-unstable-v1.xml`

**Purpose**
- Defines unstable Wayland extension `input_timestamps_unstable_v1` to let clients subscribe to high-resolution timestamps correlated with timestamped input events (`wl_keyboard`, `wl_pointer`, `wl_touch`).

**Important symbols/configuration**
- Interfaces:
  - `zwp_input_timestamps_manager_v1` (global factory/subscription manager).
  - `zwp_input_timestamps_v1` (per-subscription event source).
- Manager requests:
  - `destroy` (destructor).
  - `get_keyboard_timestamps(id, keyboard)`.
  - `get_pointer_timestamps(id, pointer)`.
  - `get_touch_timestamps(id, touch)`.
- Subscription object:
  - `destroy` (destructor).
  - `timestamp(tv_sec_hi, tv_sec_lo, tv_nsec)` event.
- Timestamp encoding:
  - 64-bit seconds split into two `uint32` (`tv_sec_hi`, `tv_sec_lo`) + nanoseconds `tv_nsec`.
  - Valid `tv_nsec` range: `[0, 999999999]`.
- Versioning/stability:
  - Explicitly unstable/experimental; backward-incompatible changes may appear via new protocol/interface names and version reset.

**Dependencies**
- Core Wayland interfaces: `wl_keyboard`, `wl_pointer`, `wl_touch`.
- Generated bindings/tooling that consume Wayland XML protocol definitions.

**Integration role**
- Adds precision timing without replacing existing input event timestamps.
- Client flow: bind manager global -> create per-device subscription object -> consume `timestamp` events and map each to the first subsequent timestamped input event in that subscription set.
- Lifecycle coupling: if bound input object becomes invalid, subscription becomes inert and should be explicitly destroyed by client.

**Risks**
- Unstable protocol namespace (`zwp_*_v1`): API/ABI churn risk for clients/compositors.
- Correlation semantics are subtle (“first subsequent input event”): incorrect event matching can produce latency/ordering bugs.
- Potential misuse of timestamp reconstruction (endianness/bit assembly) or invalid `tv_nsec` handling.
- Inert-object behavior after source device invalidation can cause resource leaks if client forgets destruction.

**Study notes**
- Focus review on event ordering guarantees between `timestamp` and input events in compositor implementations.
- Validate clock-domain assumptions: high-res timestamp is same domain as base input timestamp, so cross-domain comparisons still require care.
- When implementing clients, centralize helper for `uint32 hi/lo -> uint64 sec` reconstruction and bounds checks.

