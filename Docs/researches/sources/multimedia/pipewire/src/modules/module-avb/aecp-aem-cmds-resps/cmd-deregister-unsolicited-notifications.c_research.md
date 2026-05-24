# Research: sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-deregister-unsolicited-notifications.c

Source group: `group-025629-4772506925a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-audio-mappings.c`
- **Purpose:** Placeholder handlers for Milan v1.2 audio mapping commands (`GET_AUDIO_MAP`, `ADD_AUDIO_MAPPINGS`, `REMOVE_AUDIO_MAPPINGS`).
- **Key symbols/config:** `handle_cmd_*_audio_mappings_milan_v12`, all return `reply_not_implemented`.
- **Dependencies/integration:** Uses `aecp`, AEM headers, and `cmd-resp-helpers.h`; wired into AECP command dispatch elsewhere.
- **Risks:** Feature gap is explicit; controllers expecting mapping support will always get `NOT_IMPLEMENTED`.
- **Study notes:** Good stub point for future implementation; reply path already standards-aligned via helper.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-audio-mappings.h`
- **Purpose:** Declares Milan v1.2 audio mapping handler APIs.
- **Key symbols/config:** Three function prototypes matching the `.c` stubs.
- **Dependencies/integration:** Includes `aecp-aem.h`; likely consumed by central command table.
- **Risks:** None in header itself; behavior risk lives in unimplemented `.c`.
- **Study notes:** Naming is consistent with per-command-per-version pattern used across this directory.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-available.c`
- **Purpose:** Implements `ENTITY_AVAILABLE` response based on entity lock state.
- **Key symbols/config:** Availability flag macros (`AECP_AEM_AVAIL_*`), `handle_cmd_entity_available_milan_v12`.
- **Dependencies/integration:** Reads entity descriptor/state (`server_find_descriptor`, `aecp_aem_entity_milan_state`), uses `reply_success`/`reply_status`.
- **Risks:** Only lock-related flags are populated; acquired/subentity flags are defined but unused. Uses stack buffer and input copy, so length checks are critical (present).
- **Study notes:** Logic treats expired lock as unlocked (`expire_timeout < now`), which aligns with periodic lock-expiry flow.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-available.h`
- **Purpose:** Declares Milan v1.2 `ENTITY_AVAILABLE` command handler.
- **Key symbols/config:** `handle_cmd_entity_available_milan_v12`.
- **Dependencies/integration:** Header-only declaration for dispatcher integration.
- **Risks:** None directly.
- **Study notes:** Doxygen note indicates strict Milan-specific implementation.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-deregister-unsolicited-notifications.c`
- **Purpose:** Removes controller from unsolicited-notification registry.
- **Key symbols/config:** `handle_cmd_deregister_unsol_notif_milan_v12`, scans `unsol_notif_state[AECP_AEM_MILAN_MAX_CONTROLLER]`.
- **Dependencies/integration:** Requires entity descriptor state; uses controller GUID from AECP header and response helpers.
- **Risks:** Uses `controller_id = htobe64(p->aecp.controller_guid)` (endianness handling must match rest of codebase conventions).
- **Study notes:** Success is returned even if controller wasn’t registered (idempotent deregistration).

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-deregister-unsolicited-notifications.h`
- **Purpose:** Declares unsolicited deregistration handler.
- **Key symbols/config:** `handle_cmd_deregister_unsol_notif_milan_v12`.
- **Dependencies/integration:** References IEEE/Milan sections in comments.
- **Risks:** None in header.
- **Study notes:** Useful spec breadcrumbs for behavior validation.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-get-as-path.c`
- **Purpose:** Implements `GET_AS_PATH` command and unsolicited emission helper.
- **Key symbols/config:** `fill_get_as_path_body`, `handle_cmd_get_as_path_milan_v12`, `cmd_get_as_path_emit_unsol_milan_v12`.
- **Dependencies/integration:** Pulls gPTP data (`avb_gptp_get_clock_id`, `get_path_trace`, `is_grandmaster`), uses AECP length macros and unsolicited helper.
- **Risks:** Dual buffer sizes (2048 for command, 256 for unsolicited) mean truncation path exists; handled by bounds checks.
- **Study notes:** Correctly adjusts CDL for AECP framing and appends local clock ID to path as required by logic.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-get-as-path.h`
- **Purpose:** Declares GET_AS_PATH request and unsolicited APIs.
- **Key symbols/config:** `handle_cmd_get_as_path_milan_v12`, `cmd_get_as_path_emit_unsol_milan_v12`.
- **Dependencies/integration:** Used by periodic/state-change code paths.
- **Risks:** None in header.
- **Study notes:** Distinguishes command-response vs push-notification entrypoints cleanly.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-get-counters.c`
- **Purpose:** Implements `GET_COUNTERS` responses and periodic unsolicited counter updates.
- **Key symbols/config:** Counter bit definitions by descriptor type, `COUNTERS_BLOCK_LEN=128`, `COUNTERS_VALID_BIT`, `cmd_get_counters_periodic_milan_v12`.
- **Dependencies/integration:** Descriptor states (`stream_input/output`, `avb_interface`), unsolicited helper, periodic caller (`avb_aecp_aem_periodic` per comment), timing via `now` + monotonic clock.
- **Risks:** Direct cast writes in `put_counter` may rely on alignment assumptions; typo field `seq_mistmatch` reflects underlying struct naming. Clock-domain counters returned valid but values always zero here.
- **Study notes:** Strong spec mapping comments (Milan tables) are key; periodic path enforces “dirty + ≤1Hz per descriptor” and synthetic media-unlock timeout detection.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-get-counters.h`
- **Purpose:** Declares GET_COUNTERS handler and periodic unsolicited emitter.
- **Key symbols/config:** `handle_cmd_get_counters_milan_v12`, `cmd_get_counters_periodic_milan_v12`.
- **Dependencies/integration:** Intended once-per-second scheduler hook.
- **Risks:** None in header.
- **Study notes:** Header docs describe intended periodic fan-out semantics.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-get-dynamic-info.c`
- **Purpose:** Builds `GET_DYNAMIC_INFO` response across descriptors in a configuration.
- **Key symbols/config:** `handle_cmd_get_dynamic_info_milan_v12`; emits per-type records for ENTITY, AUDIO_UNIT, STREAM_IN/OUT, CLOCK_DOMAIN.
- **Dependencies/integration:** Uses descriptor list iteration (`spa_list_for_each`), descriptor body helpers, direct send via `avb_server_send_packet`.
- **Risks:** Truncates when buffer full (warn + partial response). No explicit lock/consistency guard while reading mutable descriptor fields.
- **Study notes:** Good MTU safety checks; skips descriptor types without mutable runtime state by design.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-get-dynamic-info.h`
- **Purpose:** Declares Milan `GET_DYNAMIC_INFO` handler.
- **Key symbols/config:** `handle_cmd_get_dynamic_info_milan_v12`.
- **Dependencies/integration:** Command-dispatch surface.
- **Risks:** None in header.
- **Study notes:** Minimal declaration, behavior entirely in `.c`.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-get-set-clock-source.c`
- **Purpose:** Implements GET/SET clock source for clock-domain descriptors, plus unsolicited notify on set.
- **Key symbols/config:** `handle_cmd_get_clock_source_milan_v12`, `handle_cmd_set_clock_source_milan_v12`, `reply_invalid_clock_source`.
- **Dependencies/integration:** Descriptor lookup, clock-domain descriptor fields, unsolicited helper with controller exclusion logic.
- **Risks:** Uses `htobe64` on incoming controller GUID in multiple places; correctness depends on shared convention. Limited validation of descriptor type beyond lookup.
- **Study notes:** On invalid source index, returns success payload with current value (as coded/commented), matching “echo current” style behavior.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-get-set-clock-source.h`
- **Purpose:** Declares clock-source GET/SET handlers.
- **Key symbols/config:** `handle_cmd_set_clock_source_milan_v12`, `handle_cmd_get_clock_source_milan_v12`.
- **Dependencies/integration:** Used by AECP AEM command map.
- **Risks:** None in header.
- **Study notes:** Straightforward API surface.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-get-set-configuration.c`
- **Purpose:** Implements `SET_CONFIGURATION` and `GET_CONFIGURATION` for entity descriptor.
- **Key symbols/config:** `handle_cmd_set_configuration_milan_v12`, `handle_cmd_get_configuration_common`; disabled unsolicited block under `#if 0`.
- **Dependencies/integration:** Reads/modifies entity descriptor (`current_configuration`, `configurations_count`), uses reply helpers.
- **Risks:** `SET_CONFIGURATION` failure paths still use `reply_success` instead of status-specific errors; comments note TODO around index logic and streaming-state checks.
- **Study notes:** Much Milan-required policy (stream running, lock ownership) is documented but not fully enforced yet.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-get-set-configuration.h`
- **Purpose:** Declares configuration GET/SET handlers.
- **Key symbols/config:** `handle_cmd_set_configuration_milan_v12`, `handle_cmd_get_configuration_common`.
- **Dependencies/integration:** Shared/common naming suggests non-Milan reuse for GET path.
- **Risks:** None in header.
- **Study notes:** No include of `aecp` headers here; depends on external inclusion order.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-get-set-control.c`
- **Purpose:** Implements GET/SET_CONTROL framework; currently supports identify control type only.
- **Key symbols/config:** `controls_handlers[]` table with control type `0x90e0f00000000001`; `handle_cmd_{get,set}_control_milan_v12`; validation helpers.
- **Dependencies/integration:** Uses control descriptor/value format structs, unsolicited helper, AECP reply helpers.
- **Risks:** Unknown control type returns `-1` rather than AEM status reply; endian conversion on `control_type` uses `htobe64`; potential interoperability issue if conventions differ.
- **Study notes:** Extensible dispatch pattern is clear; `reply_control_badargs` intentionally echoes current value per Milan/1722.1 expectations.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-get-set-control.h`
- **Purpose:** Declares Milan control GET/SET handlers.
- **Key symbols/config:** `handle_cmd_set_control_milan_v12`, `handle_cmd_get_control_milan_v12`.
- **Dependencies/integration:** Command table entrypoints.
- **Risks:** None in header.
- **Study notes:** Docs explicitly mention identify-only current scope.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-get-set-max-transit-time.c`
- **Purpose:** Stub for `GET/SET_MAX_TRANSIT_TIME`.
- **Key symbols/config:** `handle_cmd_get_max_transit_time_milan_v12`, `handle_cmd_set_max_transit_time_milan_v12` both return `NOT_IMPLEMENTED`.
- **Dependencies/integration:** Reply helper only.
- **Risks:** Missing command support; comment notes dependent plumbing exists elsewhere.
- **Study notes:** File documents intended future hookup (descriptor field + stream propagation).

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-get-set-max-transit-time.h`
- **Purpose:** Declares max-transit-time command handlers.
- **Key symbols/config:** GET/SET prototypes.
- **Dependencies/integration:** Includes `aecp.h`.
- **Risks:** None.
- **Study notes:** Simple API placeholder.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-get-set-name.c`
- **Purpose:** Implements `GET_NAME`/`SET_NAME` across descriptor types; includes unsolicited push on set.
- **Key symbols/config:** `get_name_ptr` descriptor-specific routing; `handle_cmd_get_name_common`; `handle_cmd_set_name_common`.
- **Dependencies/integration:** Descriptor lookup/body access, reply and unsolicited helpers.
- **Risks:** No UTF-8/termination validation yet (explicit TODO); descriptor-layout assumptions (`object_name` at offset 0) are hard-coded.
- **Study notes:** ENTITY and STRINGS descriptors get special handling per spec table; other unsupported name indices correctly reject.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-get-set-name.h`
- **Purpose:** Declares common name GET/SET handlers.
- **Key symbols/config:** `handle_cmd_set_name_common`, `handle_cmd_get_name_common`.
- **Dependencies/integration:** Used by command dispatcher for both Milan/common paths.
- **Risks:** None in header.
- **Study notes:** API is protocol-version-agnostic in naming (`_common`).

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-get-set-sampling-rate.c`
- **Purpose:** Implements sampling-rate GET (common) and Milan SET with constraints.
- **Key symbols/config:** `valid_sample_rate_audio_unit_compat`, `valid_sample_rate_milan_v12` (192k/96k/48k only), invalid-response helper returning `NOT_SUPPORTED` + current value.
- **Dependencies/integration:** Audio-unit descriptor fields (`sampling_rates`, `current_sampling_rate`), unsolicited helper.
- **Risks:** Pull/multiplier handling is TODO; limited descriptor-type coverage (audio unit only).
- **Study notes:** Behavior intentionally checks both descriptor-advertised compatibility and Milan profile whitelist.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-get-set-sampling-rate.h`
- **Purpose:** Declares sampling-rate SET (Milan) and GET (common) handlers.
- **Key symbols/config:** `handle_cmd_set_sampling_rate_milan_v12`, `handle_cmd_get_sampling_rate_common`.
- **Dependencies/integration:** Command dispatch surface.
- **Risks:** None in header.
- **Study notes:** Version split in function names mirrors implementation.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-get-set-stream-format.c`
- **Purpose:** Implements GET/SET stream format for stream descriptors and sends unsolicited update on set.
- **Key symbols/config:** `handle_cmd_get_stream_format_milan_v12`, `handle_cmd_set_stream_format_milan_v12`, `send_unsol_stream_format`.
- **Dependencies/integration:** Stream descriptor formats list/current format; updates runtime stream state (`si->common.stream.format` / `so->common.stream.format`).
- **Risks:** Stream-running/bound enforcement is TODO only; unsupported requested format returns `BAD_ARGUMENTS` with current format echo.
- **Study notes:** Correctly rejects non-stream descriptor types and preserves command/reply shape.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-get-set-stream-format.h`
- **Purpose:** Declares Milan stream-format GET/SET handlers.
- **Key symbols/config:** GET and SET prototypes.
- **Dependencies/integration:** Included by command table.
- **Risks:** None in header.
- **Study notes:** Minimal, standard pattern.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-get-set-stream-info.c`
- **Purpose:** Implements Milan `GET_STREAM_INFO`, partial `SET_STREAM_INFO` (output-side latency), and unsolicited emitter.
- **Key symbols/config:** Fixed response length/CDL macros, `prepare_full_response`, `populate_input_response`, `populate_output_response`, `cmd_get_stream_info_emit_unsol_milan_v12`.
- **Dependencies/integration:** ACMP state, MSRP/MRP attributes, MAAP address allocation, descriptor runtime states, unsolicited helper.
- **Risks:** Complex flag semantics are easy to regress; many values depend on multiple FSM/registrar states. `SET_STREAM_INFO` supports only `MSRP_ACC_LAT_VALID`; others return `NOT_SUPPORTED`.
- **Study notes:** Rich inline Milan references make this a core interoperability file (especially with Hive controller behavior).

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-get-set-stream-info.h`
- **Purpose:** Declares stream-info GET/SET and unsolicited push API.
- **Key symbols/config:** `cmd_get_stream_info_emit_unsol_milan_v12(struct server *, ...)` designed for ACMP callers.
- **Dependencies/integration:** Bridges AECP and ACMP layers by accepting `server*`.
- **Risks:** None in header.
- **Study notes:** Header comment explains UI-cache synchronization motivation.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-lock-entity.c`
- **Purpose:** Implements `LOCK_ENTITY`, timeout-based lock expiry handler, and unsolicited lock-state updates.
- **Key symbols/config:** `AECP_AEM_LOCK_ENTITY_EXPIRE_TIMEOUT_SECOND` usage, `handle_cmd_lock_entity_milan_v12`, `handle_cmd_lock_entity_expired_milan_v12`.
- **Dependencies/integration:** Entity descriptor lock state, periodic caller for expiry, unsolicited helper.
- **Risks:** Lock timeout extension on relock by same controller is additive; ensure intended semantics. Several branches rely on endian-converted controller IDs.
- **Study notes:** Internal timeout-triggered unsol sets `controller_entity_id=0` + `internal=true` to notify all controllers, including prior lock owner.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-lock-entity.h`
- **Purpose:** Declares lock command and periodic expiry check; defines lock constants.
- **Key symbols/config:** `AECP_AEM_LOCK_ENTITY_EXPIRE_TIMEOUT_SECOND`, `AECP_AEM_LOCK_ENTITY_FLAG_UNLOCK`.
- **Dependencies/integration:** Used by AECP periodic + command dispatch.
- **Risks:** Constant choice (60s) is policy-critical for controller UX.
- **Study notes:** Documentation clarifies periodic invocation contract.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-register-unsolicited-notifications.c`
- **Purpose:** Registers controller for unsolicited notifications.
- **Key symbols/config:** `handle_cmd_register_unsol_notif_milan_v12`; duplicate-check then first-free-slot allocation.
- **Dependencies/integration:** Entity Milan state unsol table; uses controller GUID and source MAC from incoming frame.
- **Risks:** Capacity bound by `AECP_AEM_MILAN_MAX_CONTROLLER`; full table returns `NO_RESOURCES`.
- **Study notes:** Idempotent behavior for already-registered controller simplifies repeated registration attempts.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-register-unsolicited-notifications.h`
- **Purpose:** Declares unsolicited registration handler.
- **Key symbols/config:** `handle_cmd_register_unsol_notif_milan_v12`.
- **Dependencies/integration:** Spec references in comments.
- **Risks:** None in header.
- **Study notes:** Paired with deregister file for unsol lifecycle.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-resp-helpers.h`
- **Purpose:** Inline AECP AEM reply helpers for common statuses.
- **Key symbols/config:** `reply_status`, `reply_success`, `reply_not_supported`, `reply_not_implemented`, `reply_entity_locked`, plus `direct_reply_*` adapters.
- **Dependencies/integration:** `avb_server_send_packet`, AECP header macros, used by nearly every command handler.
- **Risks:** `reply_status` copies incoming packet bytes and trusts caller-provided `len`; callers must validate minimal frame structure.
- **Study notes:** Central behavior enforces “echo command shape, mutate status/message type,” important for controller compatibility.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-start-stop-streaming.c`
- **Purpose:** Implements Milan START/STOP_STREAMING behavior on stream inputs.
- **Key symbols/config:** `change_started_state`, `handle_cmd_start_streaming_milan_v12`, `handle_cmd_stop_streaming_milan_v12`.
- **Dependencies/integration:** Stream input runtime state (`started`, `stream_info_dirty`, listener stream_id), reply helpers.
- **Risks:** Stream “bound” check is inferred via `stream_id != 0`; ensure this matches all binding paths.
- **Study notes:** Correctly returns `NOT_SUPPORTED` for stream outputs per Milan comments.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/cmd-start-stop-streaming.h`
- **Purpose:** Declares start/stop streaming handlers.
- **Key symbols/config:** Two Milan v1.2 prototypes.
- **Dependencies/integration:** Dispatcher API.
- **Risks:** None in header.
- **Study notes:** Thin, version-specific interface.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/reply-unsol-helpers.c`
- **Purpose:** Core fan-out implementation for unsolicited AECP notifications.
- **Key symbols/config:** `reply_unsolicited_notifications`, `reply_unsol_send`, min packet size constants (`AECP_AEM_MIN_PACKET_LENGTH=60`).
- **Dependencies/integration:** Reads unsol registry from entity Milan state, rewrites controller_guid/sequence_id per recipient, sends with `avb_server_send_packet`.
- **Risks:** Uses small temp buffer (`AECP_UNSOL_BUFFER_SIZE=128`) only for padding path; callers with larger packets rely on in-place `packet` memory being valid. Endianness and per-controller sequencing must stay consistent.
- **Study notes:** `internal` flag controls whether originator controller is excluded (normal updates) or included (internal/timeout events).

## FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-cmds-resps/reply-unsol-helpers.h`
- **Purpose:** Declares unsolicited notification helper API.
- **Key symbols/config:** `reply_unsolicited_notifications(struct aecp*, struct aecp_aem_base_info*, void *packet, size_t len, bool internal)`.
- **Dependencies/integration:** Shared by many SET/periodic handlers that push state changes.
- **Risks:** Contract relies on caller supplying a correctly shaped AECP/AEM packet template.
- **Study notes:** Key entrypoint for all Milan 5.4.2.21 / IEEE 7.5.2 push behavior in this module set.

