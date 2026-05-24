# Research: sources/multimedia/pipewire/src/modules/module-avb/acmp-cmds-resps/acmp-legacy-avb.h

Source group: `group-025628-7697bf2028e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/src/modules/module-avb/acmp-cmds-resps/acmp-common.c`
- **Purpose:** Shared ACMP helpers: stream lookup by direction/index and standardized `NOT_SUPPORTED` reply creation/sending.
- **Important symbols/configuration:** `find_stream()`, `acmp_reply_not_supported()`, descriptor types `AVB_AEM_DESC_STREAM_INPUT/OUTPUT`, status `AVB_ACMP_STATUS_NOT_SUPPORTED`.
- **Dependencies:** `server_find_descriptor()`, AEM stream state structs (`aecp_aem_stream_input_state`, `...output_state`), `stream` object, `avb_server_send_packet()`, ACMP packet macros.
- **Integration role:** Common utility layer used by both legacy AVB and Milan handlers to avoid repeated packet/descriptor plumbing.
- **Risks:** `uint8_t buf[len]` is VLA on stack from packet length; no explicit upper bound check. Error log typo (`"Unkown direction"`), minor.
- **Study notes:** This file is the bridge between descriptor model and runtime stream objects.

### `sources/multimedia/pipewire/src/modules/module-avb/acmp-cmds-resps/acmp-common.h`
- **Purpose:** Shared ACMP base types and cross-implementation API.
- **Important symbols/configuration:** `struct acmp` base (`server`, `server_listener`), `struct acmp_legacy_avb` pending queues + `sequence_id[3]`, `struct acmp_milan_v12` timer/pending lists + `sequence_id[2]`, `PENDING_*` constants.
- **Dependencies:** PipeWire SPA list/hook types, `acmp.h`.
- **Integration role:** Defines memory/layout contract for protocol-specific implementations cast from `struct acmp*`.
- **Risks:** Cast-heavy polymorphism requires strict init discipline; misuse can corrupt list state.
- **Study notes:** `sequence_id` partitioning reflects protocol-specific request tracking models (legacy pending vs Milan timer FSM).

### `sources/multimedia/pipewire/src/modules/module-avb/acmp-cmds-resps/acmp-legacy-avb.c`
- **Purpose:** Legacy AVB ACMP connect/disconnect command-response flow with minimal retry/timeout pending tracking.
- **Important symbols/configuration:** `struct pending`, `pending_new/find/free/destroy`, handlers for `CONNECT_TX/RX`, `DISCONNECT_TX/RX`, `acmp_periodic_avb_legacy()`, timeout constants (`AVB_ACMP_TIMEOUT_*`).
- **Dependencies:** ACMP packet macros, server send/descriptor APIs, stream activation/deactivation, SPA lists, endian helpers.
- **Integration role:** Implements classic listener↔talker relay behavior: listener command creates pending talker request; talker response is translated back to listener response.
- **Risks:**  
  - `pending_destroy()` loops `list_id < PENDING_CONTROLLER`, so controller list index is skipped.  
  - Uses one-retry timeout policy only; could fail noisy links quickly.  
  - VLA/stack packet buffers (`buf[len]`) and copied packet sizes need trusted input bounds.  
  - Silent `return 0` paths can hide protocol mismatches.
- **Study notes:** Good reference for simpler ACMP transaction lifecycle before Milan FSM complexity.

### `sources/multimedia/pipewire/src/modules/module-avb/acmp-cmds-resps/acmp-legacy-avb.h`
- **Purpose:** Public API for legacy ACMP server lifecycle, periodic timeout processing, and command/response handlers.
- **Important symbols/configuration:** init/destroy/periodic exports and six handler entry points.
- **Dependencies:** `acmp.h` base type and legacy implementation.
- **Integration role:** Dispatch target from module-level ACMP message router when legacy profile is selected.
- **Risks:** Header is straightforward; correctness depends on caller invoking periodic timeout function.
- **Study notes:** Use this as map of externally reachable legacy paths.

### `sources/multimedia/pipewire/src/modules/module-avb/acmp-cmds-resps/acmp-milan-v12.c`
- **Purpose:** Full Milan v1.2 ACMP implementation with listener FSM, talker command handling, ADP/MSRP-driven events, and timer-driven transitions.
- **Important symbols/configuration:**  
  - FSM states/events (`fsm_acmp_state_milan_v12`, `fsm_acmp_evt_milan_v12`).  
  - Probing statuses (`DISABLED/PASSIVE/ACTIVE/COMPLETED`).  
  - Timer policies (`NO_RESP`, `RETRY`, `DELAY`, `NO_TK`).  
  - Dispatch tables (`listener_*` arrays, `cmd_listeners_states`).  
  - Entity/stream-id conversion helpers (`entity_id_from_peer_id`, `peer_id_from_entity_id`).  
  - Periodic talker SRP keepalive logic (15s probe window).
- **Dependencies:** `adp`, `aecp-aem`, descriptor state structs, MSRP/MRP attributes, stream activation/deactivation, server descriptor lookup/send functions, AVB utils.
- **Integration role:** Central Milan control-plane state machine coordinating ACMP messaging with discovery (ADP), reservation (MSRP), and data-path stream lifecycle.
- **Risks:**  
  - Many handlers `memcpy(buf, m, len)` into fixed `uint8_t buf[512]` with no `len <= 512` guard.  
  - Several `FIXME/TODO` note incomplete GET_RX_STATE table conformance.  
  - `is_accessible_entity_id()` only checks listener GUID despite comment about lock/access control.  
  - Descriptor iteration breaks on first missing index; assumes contiguous descriptor indexing.  
  - Timer registration/removal correctness is state-sensitive; stale timers are tolerated as no-op but can complicate reasoning.
- **Study notes:**  
  - Best read path: dispatch entrypoints → generic handlers → per-state tables → per-transition function.  
  - Comments cite Milan sections; these are the normative anchors for validating behavior.

### `sources/multimedia/pipewire/src/modules/module-avb/acmp-cmds-resps/acmp-milan-v12.h`
- **Purpose:** Public Milan ACMP interface and state enum definition.
- **Important symbols/configuration:** exported state enum, lifecycle APIs, command handlers, ADP/MSRP event hooks, diagnostics (`acmp_log_state_milan_v12`), CLI hook.
- **Dependencies:** `acmp-common.h`, `msrp.h`.
- **Integration role:** Module-level contract for Milan profile dispatch and integration with ADP/MSRP subsystems.
- **Risks:** API breadth means router must correctly map message types/events; wrong mapping breaks FSM assumptions.
- **Study notes:** Header cleanly mirrors `.c` entrypoints; useful checklist when tracing call graph from module dispatcher.

