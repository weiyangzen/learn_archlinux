# Research: sources/multimedia/pipewire/src/modules/module-protocol-pulse/message-handler.c

Source group: `group-025638-fdde6775227f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/pipewire/src/modules/module-protocol-pulse/client.c`
- **Purpose:** Lifecycle + I/O queue management for Pulse protocol clients (attach/detach, disconnect/free, outgoing message flush, subscribe event queuing).
- **Important symbols/config:** `client_new`, `client_detach`, `client_disconnect`, `client_free`, `client_queue_message`, `client_flush_messages`, `client_queue_subscribe_event`; uses `MAX_*` and subscription constants from `defs.h`.
- **Dependencies:** `server`, `impl`, `message`, `stream`, `operation`, `pending-sample`, `pw_loop`, `pw_manager`, `pw_map`, spa lists/hooks.
- **Integration role:** Core per-connection state machine; bridges command/reply production to socket writes and manager-driven subscription notifications.
- **Risks/study notes:** Pruning logic for queued subscription events is subtle (reverse scan + partial-send guard via `out_index`); detach must happen before disconnect (`spa_assert(client->server == NULL)`).

## FILE: `sources/multimedia/pipewire/src/modules/module-protocol-pulse/client.h`
- **Purpose:** Public struct/API contract for Pulse client state.
- **Important symbols/config:** `struct client` (routing metadata, defaults, stream map, ops/sample queues, auth/disconnect bits), `struct descriptor`, `client_events`, `client_unref`.
- **Dependencies:** `pw_manager`, `pw_core`, `pw_properties`, `pw_map`, spa hooks/lists.
- **Integration role:** Shared state layout consumed by command handlers, manager sync logic, stream/sample subsystems.
- **Risks/study notes:** Many owned pointers and bitfields; ownership rules rely on `client_free` cleanup order.

## FILE: `sources/multimedia/pipewire/src/modules/module-protocol-pulse/cmd.c`
- **Purpose:** Parses and executes `pulse.cmd` config section commands.
- **Important symbols/config:** `do_load_module`, `do_cmd`, `parse_cmd`, `cmd_run`; supports `cmd`, `args`, `flags`, optional `condition`, `nofail`.
- **Dependencies:** `module_create/load`, `pw_context_conf_section_for_each`, SPA JSON, `impl->props`.
- **Integration role:** Startup/runtime automation hook for loading protocol modules from config.
- **Risks/study notes:** Unknown keys/commands are warned and mostly ignored; `nofail` can mask configuration errors intentionally.

## FILE: `sources/multimedia/pipewire/src/modules/module-protocol-pulse/cmd.h`
- **Purpose:** Declaration for command runner.
- **Important symbols/config:** `int cmd_run(struct impl *impl);`
- **Dependencies:** `internal.h` (`struct impl`).
- **Integration role:** Small integration point from module init flow.
- **Risks/study notes:** None beyond caller error handling of negative return codes.

## FILE: `sources/multimedia/pipewire/src/modules/module-protocol-pulse/collect.c`
- **Purpose:** Extracts/selects PipeWire manager object metadata into Pulse-facing summaries (card/profile/port/device/codec/link info).
- **Important symbols/config:** `select_object`, `update_object_info`, `collect_*_info`, `find_profile_index`, `find_port_index`, `collect_transport_codec_info`.
- **Dependencies:** `pw_manager_object` param lists, SPA pod parsing, `format_parse_param`, `volume_parse_param`, `defs` defaults.
- **Integration role:** Data normalization layer used by command replies and object message handlers.
- **Risks/study notes:** Heavy dependence on param presence/types; fallback paths can hide missing device/card metadata (e.g., defaulting active names).

## FILE: `sources/multimedia/pipewire/src/modules/module-protocol-pulse/collect.h`
- **Purpose:** Data model + APIs for object selection and info collection.
- **Important symbols/config:** `selector`, `device_info`, `card_info`, `profile_info`, `port_info`, `transport_codec_info`, `DEVICE_INFO_INIT`, `CARD_INFO_INIT`.
- **Dependencies:** `format.h`, `volume.h`, `internal.h`, PipeWire manager types.
- **Integration role:** Shared contract for command, message-handler, and device/card reporting code.
- **Risks/study notes:** Callers must allocate output arrays sized to expected param counts.

## FILE: `sources/multimedia/pipewire/src/modules/module-protocol-pulse/commands.h`
- **Purpose:** Pulse protocol command ID registry and dispatch interface.
- **Important symbols/config:** `enum pulseaudio_command` up to `COMMAND_MAX`, access flags, `struct command {name, run, access}`.
- **Dependencies:** client/message types.
- **Integration role:** Central command namespace used by parser/dispatcher/reply code and debug dumps.
- **Risks/study notes:** Version comments matter for compatibility; mismatched payload expectations are protocol-critical.

## FILE: `sources/multimedia/pipewire/src/modules/module-protocol-pulse/dbus-name.c`
- **Purpose:** Acquire/release session D-Bus name for module service identity.
- **Important symbols/config:** `dbus_request_name`, `dbus_release_name`; uses `DBUS_NAME_FLAG_DO_NOT_QUEUE`.
- **Dependencies:** `pw_context` support discovery, `spa_dbus` interface, libdbus.
- **Integration role:** Optional singleton-style coordination to avoid duplicate name owners.
- **Risks/study notes:** Returns `EEXIST` if name taken; callers must treat this as non-start/alternate-path condition.

## FILE: `sources/multimedia/pipewire/src/modules/module-protocol-pulse/dbus-name.h`
- **Purpose:** D-Bus name helper declarations.
- **Important symbols/config:** `dbus_request_name`, `dbus_release_name`.
- **Dependencies:** forward `struct pw_context`.
- **Integration role:** Header boundary for context setup/teardown code.
- **Risks/study notes:** Opaque `void*` handle requires strict pairing with release call.

## FILE: `sources/multimedia/pipewire/src/modules/module-protocol-pulse/defs.h`
- **Purpose:** Protocol/module constants, enums, and errno↔Pulse error mapping.
- **Important symbols/config:** protocol flags/version (`PROTOCOL_VERSION 35`), limits (`MAXLENGTH`, `MAX_CLIENTS`, etc.), `res_to_err`, `err_to_res`, subscription/state enums, metadata keys.
- **Dependencies:** system errno + PipeWire node state.
- **Integration role:** Global compatibility and behavior constants shared across all module files.
- **Risks/study notes:** Error mapping affects client-visible semantics; changing limits/flags impacts wire compatibility.

## FILE: `sources/multimedia/pipewire/src/modules/module-protocol-pulse/extension.c`
- **Purpose:** Dispatches extension commands to module-specific handlers.
- **Important symbols/config:** `extension_process`, internal `find_extension_command`.
- **Dependencies:** `module->info->extension[]`, `message_get`, logging.
- **Integration role:** Allows modular expansion behind `COMMAND_EXTENSION`.
- **Risks/study notes:** Returns `-ENOTSUP` for unknown extension command; `process` must validate payload.

## FILE: `sources/multimedia/pipewire/src/modules/module-protocol-pulse/extension.h`
- **Purpose:** Extension dispatch interface definition.
- **Important symbols/config:** `struct extension {name, command, process}`, `extension_process`.
- **Dependencies:** client/message/module forward declarations.
- **Integration role:** Contract used by module implementations exposing extension subcommands.
- **Risks/study notes:** Command ID collisions across module extension tables would be ambiguous per module.

## FILE: `sources/multimedia/pipewire/src/modules/module-protocol-pulse/format.c`
- **Purpose:** Audio format/channel/encoding conversion and serialization helpers between Pulse conventions and SPA/PipeWire.
- **Important symbols/config:** large `audio_formats`/`audio_channels` maps; `sample_spec_*`, `channel_map_*`, `format_parse_param`, `format_build_param`, `format_info_*`.
- **Dependencies:** SPA audio format parsers/builders, JSON parser/builder, `pw_properties`.
- **Integration role:** Core translation layer for stream negotiation, metadata exposure, and protocol payload parsing/writing.
- **Risks/study notes:** Many edge paths (planar mapping, IEC958 handling, JSON value forms); invalid/mismatched channel maps are common failure points.

## FILE: `sources/multimedia/pipewire/src/modules/module-protocol-pulse/format.h`
- **Purpose:** Format-related types/constants/API declarations.
- **Important symbols/config:** `sample_format`, endianness aliases (`SAMPLE_*NE/RE`), `sample_spec`, `channel_map`, `encoding`, `format_info`, limits (`RATE_MAX`, `CHANNELS_MAX`).
- **Dependencies:** SPA defs + PipeWire properties.
- **Integration role:** Shared ABI between message, module args, collect, and stream code.
- **Risks/study notes:** Endianness macros directly affect wire interpretation and default format choices.

## FILE: `sources/multimedia/pipewire/src/modules/module-protocol-pulse/internal.h`
- **Purpose:** Internal top-level runtime structures (`impl`, `defs`, `stats`) and module-global event hooks.
- **Important symbols/config:** `struct impl` fields for loops/context/work queue/maps, `struct defs` defaults/limits, `broadcast_subscribe_event`.
- **Dependencies:** PipeWire impl, timer/work queue, `server.h`, `format.h`.
- **Integration role:** Central shared state across server/client/module/message subsystems.
- **Risks/study notes:** Highly coupled; mutations to `defs` or maps affect behavior system-wide.

## FILE: `sources/multimedia/pipewire/src/modules/module-protocol-pulse/log.h`
- **Purpose:** Logging topic wiring for this module.
- **Important symbols/config:** `PW_LOG_TOPIC_EXTERN(mod_topic)`, `PW_LOG_TOPIC_DEFAULT mod_topic`.
- **Dependencies:** PipeWire log framework.
- **Integration role:** Consistent log categorization.
- **Risks/study notes:** Minimal; topic consistency matters for debug filtering.

## FILE: `sources/multimedia/pipewire/src/modules/module-protocol-pulse/manager.c`
- **Purpose:** Tracks PipeWire registry objects, merges info/params, emits normalized add/update/remove/metadata/sync events, and stores per-object auxiliary data.
- **Important symbols/config:** object lifecycle (`registry_event_global/remove`, `object_destroy`), param staging (`pending_list`, `object_update_params`), metadata routing, `pw_manager_object_add(_temporary)_data`.
- **Dependencies:** `pw_core`, `pw_registry`, proxy listeners, SPA pod/param APIs, timer queue.
- **Integration role:** Authoritative object cache/event bus feeding Pulse command replies and state updates.
- **Risks/study notes:** Async sync sequencing (`sync_seq`) is critical; stale pending params or missed `core_done` handling can desync object state.

## FILE: `sources/multimedia/pipewire/src/modules/module-protocol-pulse/manager.h`
- **Purpose:** Public manager API/types.
- **Important symbols/config:** `pw_manager_events`, `pw_manager_object`, `pw_manager_param`, object classification helpers (`is_sink`, `is_card`, etc.).
- **Dependencies:** PipeWire core/registry/proxy, SPA pod/list.
- **Integration role:** Shared abstraction consumed broadly by collect/client/message-handler code.
- **Risks/study notes:** Callers rely on `creating/removing` flags and `change_mask`; misuse leads to racey object views.

## FILE: `sources/multimedia/pipewire/src/modules/module-protocol-pulse/message-handler.c`
- **Purpose:** Implements object-message command handlers (core control/diagnostics and BlueZ card codec operations).
- **Important symbols/config:** `core_object_message_handler`, `bluez_card_object_message_handler`, metadata toggles for mono output and BT autoswitch, `register_object_message_handlers`.
- **Dependencies:** manager metadata APIs, module registry introspection, JSON builder, optional `malloc_info/trim`.
- **Integration role:** Backend for `COMMAND_SEND_OBJECT_MESSAGE` semantics.
- **Risks/study notes:** Params are mostly ad-hoc strings/JSON tokens; validation and permission checks depend on lower layers (`pw_manager_set_metadata`).

## FILE: `sources/multimedia/pipewire/src/modules/module-protocol-pulse/message-handler.h`
- **Purpose:** Declaration for message handler registration.
- **Important symbols/config:** `register_object_message_handlers`.
- **Dependencies:** `pw_manager_object`.
- **Integration role:** Called when objects become available/updated.
- **Risks/study notes:** Handler path generation uses object properties; name/path stability matters for clients.

## FILE: `sources/multimedia/pipewire/src/modules/module-protocol-pulse/message.c`
- **Purpose:** Binary protocol codec for Pulse messages (tagged read/write), message pooling, and debug dumping.
- **Important symbols/config:** `message_get`, `message_put`, `message_alloc/free`, `message_dump`; tag readers/writers; volume conversion (`cbrt` mapping).
- **Dependencies:** `format`, `volume`, `remap`, command table, network byte order helpers.
- **Integration role:** Core wire-format engine used by virtually all request/reply paths.
- **Risks/study notes:** Bounds handling is robust but complex (`ensure_size`, tag/value matching); malformed input can trigger protocol errors; remap logic mutates property keys/values.

## FILE: `sources/multimedia/pipewire/src/modules/module-protocol-pulse/message.h`
- **Purpose:** Message structure, tag constants, and codec API declarations.
- **Important symbols/config:** `struct message` (queue link, payload buffer, type-specific metadata), `enum TAG_*`, `enum message_type`.
- **Dependencies:** `struct impl`, SPA list/log.
- **Integration role:** Shared payload abstraction between command parser, client queueing, and stream/control paths.
- **Risks/study notes:** `offset/length/allocated` invariants must hold; queue ownership managed externally.

## FILE: `sources/multimedia/pipewire/src/modules/module-protocol-pulse/module.c`
- **Purpose:** Module metadata discovery, creation/load/unload lifecycle, argument parsing/validation, and audio-info conversion from args.
- **Important symbols/config:** `module_create/load/unload`, `module_schedule_unload`, `module_args_add_props`, `module_args_check`, `module_args_to_audioinfo(_keys)`, `module_info_find/next`.
- **Dependencies:** `impl->modules` map, work queue, `format` conversion, `remap` key maps.
- **Integration role:** Pluggable extension system backing `load-module` command and built-in module registrations.
- **Risks/study notes:** `load_once` enforcement via map scan; args parsing supports quoting/escapes but is permissive and can silently drop malformed tails.

## FILE: `sources/multimedia/pipewire/src/modules/module-protocol-pulse/module.h`
- **Purpose:** Module framework declarations and metadata structures.
- **Important symbols/config:** `module_info` callbacks (`prepare/load/unload`), `DEFINE_MODULE_INFO` linker section macro, `module_args`, `module_events`, `struct module`.
- **Dependencies:** `internal.h`, SPA hooks/audio raw.
- **Integration role:** Contract for individual Pulse submodules.
- **Risks/study notes:** Linker-section registration implies build/link ordering assumptions.

## FILE: `sources/multimedia/pipewire/src/modules/module-protocol-pulse/operation.c`
- **Purpose:** Tracks asynchronous client operations keyed by tag and completes with callback or ACK.
- **Important symbols/config:** `operation_new(_cb)`, `operation_find`, `operation_complete`, `MAX_OPERATIONS`.
- **Dependencies:** client operation list/counters, `pw_manager_sync`, reply helpers.
- **Integration role:** Ensures async commands return completion to correct request tag.
- **Risks/study notes:** Operation leaks/missed completion would block client-visible acknowledgments.

## FILE: `sources/multimedia/pipewire/src/modules/module-protocol-pulse/operation.h`
- **Purpose:** Operation struct/API declarations.
- **Important symbols/config:** `struct operation`, inline `operation_free_by_tag`.
- **Dependencies:** client + SPA list.
- **Integration role:** Shared helper for async command paths and disconnect cleanup.
- **Risks/study notes:** Tag uniqueness per client is assumed by lookup semantics.

## FILE: `sources/multimedia/pipewire/src/modules/module-protocol-pulse/pending-sample.c`
- **Purpose:** Manages async `PLAY_SAMPLE` lifecycle bridging `sample_play` callbacks to operation replies and deferred cleanup.
- **Important symbols/config:** `pending_sample_new/free`, callback chain (`on_sample_play_ready/done`, `sample_play_ready_reply`), finish scheduling via work queue.
- **Dependencies:** `sample_play`, `operation`, `reply`, `client` listeners, manager `id_to_index`.
- **Integration role:** Coordinates sample playback completion and protocol responses without use-after-free on client disconnect.
- **Risks/study notes:** Dual-state completion (`done` + `replied`) is correctness-critical; disconnect path explicitly cancels pending op tag.

## FILE: `sources/multimedia/pipewire/src/modules/module-protocol-pulse/pending-sample.h`
- **Purpose:** Pending sample state declaration/API.
- **Important symbols/config:** `struct pending_sample` fields (`replied`, `done`, hooks, tag), `pending_sample_new/free`.
- **Dependencies:** client/sample/sample_play types, SPA list/hook.
- **Integration role:** Header contract for sample playback async handling.
- **Risks/study notes:** Lifetime crosses client and work queue contexts; hooks must always be removed in cleanup.

