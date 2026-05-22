# Research: `sources/base-system/bluez/profiles/audio/transport.c`

## Purpose
Implements BlueZ `org.bluez.MediaTransport1` objects and lifecycle for multiple audio transport families (A2DP, BAP unicast/broadcast, ASHA). It centralizes D-Bus method handling (`Acquire`, `TryAcquire`, `Release`, `Select`, `Unselect`), transport ownership arbitration, stream state transitions, and per-profile media socket exposure (`fd`, MTUs).

## Important symbols and configuration
- Core state model:
  - `transport_state_t`: `IDLE`, `PENDING`, `BROADCASTING`, `REQUESTING`, `ACTIVE`, `SUSPENDING`.
  - `state2str`, `state_in_use`, `transport_set_state` map internal states to D-Bus-visible `State` and propagate profile-specific side effects.
- Main entities:
  - `struct media_transport`: path/device/adapter/endpoint/configuration/fd/mtu/state/ops/data.
  - `struct media_owner`: current D-Bus owner, disconnect watch, pending request.
  - `struct media_transport_ops`: per-profile vtable for init/resume/suspend/cancel/state/volume/delay/link handling.
- D-Bus surface:
  - Interface: `MEDIA_TRANSPORT_INTERFACE` (`org.bluez.MediaTransport1`).
  - Methods: `Acquire`, `TryAcquire`, `Release`, `Select`, `Unselect`.
  - Dynamic property sets for profile families:
    - A2DP: includes `Delay`, `Volume`, optional experimental `Endpoint`.
    - BAP UC/BC: includes `QoS`, `Location`, `Metadata`, `Links`, optional `Desynchronized` when testing.
    - ASHA: includes `Delay`, `Volume`.
- Compile/runtime gates:
  - `#ifdef HAVE_A2DP`, `HAVE_AVRCP`, `HAVE_ASHA`, `HAVE_VCP` alter feature set.
  - `btd_opts.testing` selects test property tables (notably BAP `Desynchronized`).
- Transport registry:
  - Global `GSList *transports` supports lookup by BAP stream/path and utility helpers like `media_transport_stream_path`.

## Dependencies
- Core BlueZ: adapter/device/service/profile machinery, logging, error helpers.
- D-Bus stack: `gdbus` method/property registration, disconnect watches, async replies.
- Shared audio stacks:
  - A2DP/AVDTP (`a2dp.*`, `avdtp.*`, sink/source state callbacks).
  - LE Audio BAP/BASS (`shared/bap.h`, `shared/bass.h`, stream QoS/metadata/link APIs).
  - ASHA (`asha.h`) and VCP bridge via `vcp.h` for LE volume.
- GLib primitives: `GSList`, GSource idle/watch callbacks, `GIOChannel` readiness handling.

## Integration role
- Acts as the converging boundary between profile-specific stream engines and a uniform `MediaTransport1` D-Bus contract consumed by user-space audio daemons.
- Maintains ownership correctness across asynchronous operations (request IDs, cancellation, client-disconnect cleanup).
- Synchronizes linked BAP transports (shared state and owner propagation) unless explicitly desynchronized in test mode.
- Bridges device-level volume propagation:
  - A2DP volume read/write helpers (`media_transport_get_a2dp_volume`, `media_transport_set_a2dp_volume`).
  - BAP volume operations routed to VCP (`bt_audio_vcp_get_volume` / `set_volume`).

## Risks and edge cases
- High async complexity: multiple completion/cancel paths (`resume_id`, `cancel_id`, pending request IDs) increase risk of stale-owner or double-reply bugs if changed carelessly.
- Linked BAP transport coupling relies on lookup by stream/path; missing link transport creation is handled defensively but can transiently suppress `linked` state.
- Behavior differs by profile and compile flags; test-only desync path can mask synchronization assumptions present in production.
- `Acquire` authorization depends on both owner presence and state thresholds; subtle regressions can break PulseAudio/PipeWire interoperability.
- Broadcast QoS update path includes special `BCode` handling (assistant-request fallback when zero code supplied); incorrect changes can break encrypted broadcast workflows.

## Study notes
- Start review from `transport_ops[]` and `media_transport_find_ops` to map UUID -> behavior table.
- Trace a full `Acquire`/`Release` flow separately for A2DP vs BAP vs ASHA; completion logic differs significantly.
- For LE Audio debugging, focus on:
  - `bap_state_changed` (state machine entry point),
  - `bap_transport_fd_ready` (ISO fd readiness),
  - `bap_update_qos` / `bap_update_bcast_qos` / link propagation.
- For volume behavior, pair this file with `vcp.c` because BAP `Volume` property semantics depend on VCP session availability.
