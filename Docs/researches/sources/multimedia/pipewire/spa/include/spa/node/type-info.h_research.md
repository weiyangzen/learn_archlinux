# Research: sources/multimedia/pipewire/spa/include/spa/node/type-info.h

Source group: `group-025555-b9d8f08564b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/multimedia/pipewire/spa/include/spa/node/command.h](/home/sansha/Github/learn_archlinux/sources/multimedia/pipewire/spa/include/spa/node/command.h)
- **Purpose:** Defines node-level command IDs and command property keys for SPA command PODs.
- **Important symbols/configuration:** `enum spa_node_command` (`Suspend`, `Pause`, `Start`, `ParamBegin/ParamEnd`, `RequestProcess`, `User`); `SPA_NODE_COMMAND_ID`, `SPA_NODE_COMMAND_INIT`; `enum spa_command_node` with `SPA_COMMAND_NODE_extra` string field and user/custom ID ranges.
- **Dependencies:** `<spa/pod/command.h>` for generic command typing/macros.
- **Integration role:** Shared contract between host and node implementations for lifecycle/state/control commands in `spa_node_send_command()`.
- **Risks:** Misordered transactions (`ParamBegin`/`ParamEnd`) or wrong command type IDs can cause ignored/invalid control flow.
- **Study notes:** Treat `RequestProcess` as driver-facing scheduling signal; user/custom ranges are reserved extension points.

## FILE: [sources/multimedia/pipewire/spa/include/spa/node/event.h](/home/sansha/Github/learn_archlinux/sources/multimedia/pipewire/spa/include/spa/node/event.h)
- **Purpose:** Defines node event IDs and event property keys for SPA event PODs.
- **Important symbols/configuration:** `enum spa_node_event` (`Error`, `Buffering`, `RequestRefresh`, `RequestProcess`, `User`); `SPA_NODE_EVENT_ID`, `SPA_NODE_EVENT_INIT`; `enum spa_event_node` includes `SPA_EVENT_NODE_extra`.
- **Dependencies:** `<spa/pod/event.h>` for base event model/macros.
- **Integration role:** Typed out-of-band event channel consumed by node listeners (`spa_node_events.event` / POD event handling).
- **Risks:** Confusing command vs event semantics (`RequestProcess` exists in both) can create wrong directionality (host->node vs node->driver).
- **Study notes:** `User` event and custom key ranges mirror command extensibility pattern.

## FILE: [sources/multimedia/pipewire/spa/include/spa/node/io.h](/home/sansha/Github/learn_archlinux/sources/multimedia/pipewire/spa/include/spa/node/io.h)
- **Purpose:** Defines shared-memory IO area types and structs used between host and node/ports during graph processing.
- **Important symbols/configuration:** `enum spa_io_type` (`Buffers`, `Clock`, `Position`, `RateMatch`, etc.); buffer status bits (`SPA_STATUS_NEED_DATA`, `HAVE_DATA`, `STOPPED`, `DRAINED`); core structs `spa_io_buffers`, `spa_io_clock`, `spa_io_position`, `spa_io_segment`, `spa_io_rate_match`, `spa_io_async_buffers`.
- **Dependencies:** `<spa/utils/defs.h>`, `<spa/pod/pod.h>` plus referenced SPA scalar structs (`spa_fraction`, `spa_rectangle`, `spa_pod_sequence`).
- **Integration role:** Real-time data/control plane for `spa_node_process()`, clock propagation from driver, timeline mapping, and resampler coordination.
- **Risks:** Threading/race hazards on mutable IO blocks; incorrect status transitions can stall pipeline; clock/segment discontinuity flags require explicit handling; many fields are “currently not used in PipeWire,” so compatibility assumptions should be cautious.
- **Study notes:** Distinguish driver-owned clock updates (`SPA_IO_Clock`) from graph-wide read-only timeline view (`SPA_IO_Position`); segment array supports future scheduled timeline changes (`SPA_IO_POSITION_MAX_SEGMENTS`).

## FILE: [sources/multimedia/pipewire/spa/include/spa/node/keys.h](/home/sansha/Github/learn_archlinux/sources/multimedia/pipewire/spa/include/spa/node/keys.h)
- **Purpose:** Central string key constants for node/port metadata dictionaries.
- **Important symbols/configuration:** Node keys like `SPA_KEY_NODE_NAME`, `DESCRIPTION`, `LATENCY`, `DRIVER`, `ALWAYS_PROCESS`, `PAUSE_ON_IDLE`; port keys like `SPA_KEY_PORT_NAME`, `ALIAS`, `MONITOR`, `IGNORE_LATENCY`, `GROUP`.
- **Dependencies:** None beyond C preprocessor usage.
- **Integration role:** Stable metadata namespace for `spa_dict` props exchanged in node/port info and creation/config APIs.
- **Risks:** Typos or hardcoded string variants outside these macros break interoperability/discovery.
- **Study notes:** Keys express capability/policy hints, not method calls; behavior depends on component honoring them.

## FILE: [sources/multimedia/pipewire/spa/include/spa/node/node.h](/home/sansha/Github/learn_archlinux/sources/multimedia/pipewire/spa/include/spa/node/node.h)
- **Purpose:** Primary SPA node interface definition: info models, event/callback vtables, method vtable, and inline dispatch helpers.
- **Important symbols/configuration:** `struct spa_node_info`, `spa_port_info` with change masks/flags; `spa_node_events` (main-thread notifications); `spa_node_callbacks` (RT-thread callbacks); `spa_node_methods` (full control/data API: params, IO, ports, buffers, process); wrappers `spa_node_*` and `*_fast`.
- **Dependencies:** SPA core utilities (`type`, `hook`, `defs`), buffer API, node command/event headers.
- **Integration role:** Contract between host graph manager and plugin nodes, separating control-path (main thread) from processing-path (data thread).
- **Risks:** Violating documented thread affinity (many methods main-thread only, `process`/`port_reuse_buffer` data-thread); async result sequencing misuse; incorrect buffer lifecycle handling can cause underruns/overruns.
- **Study notes:** Return codes include sync success, `-errno`, and async tokens; match async completions via `spa_node_events.result` `seq`.

## FILE: [sources/multimedia/pipewire/spa/include/spa/node/type-info.h](/home/sansha/Github/learn_archlinux/sources/multimedia/pipewire/spa/include/spa/node/type-info.h)
- **Purpose:** Registers human-readable/introspection type tables for node IO types, node events, and node commands.
- **Important symbols/configuration:** `spa_type_io`, `spa_type_node_event_id`, `spa_type_node_event`, `spa_type_node_command_id`, `spa_type_node_command`; `SPA_TYPE_INFO_*` name prefixes.
- **Dependencies:** `<spa/utils/type.h>`, plus node `command.h`, `event.h`, `io.h`.
- **Integration role:** Supports type-system lookup, debugging, and serialization/introspection tooling across SPA.
- **Risks:** Enum/table drift can produce misleading names or failed lookups; extension values must remain consistent with declared bases.
- **Study notes:** Two-level mapping pattern is consistent: property namespace table points to ID subtable.

## FILE: [sources/multimedia/pipewire/spa/include/spa/node/utils.h](/home/sansha/Github/learn_archlinux/sources/multimedia/pipewire/spa/include/spa/node/utils.h)
- **Purpose:** Convenience helpers/macros around node result handling, synchronous param enumeration, and event/callback dispatch.
- **Important symbols/configuration:** `spa_result_func_node_params`; `spa_node_enum_params_sync`, `spa_node_port_enum_params_sync`; emit macros (`spa_node_emit_*`); callback macros (`spa_node_call_*`).
- **Dependencies:** `<spa/pod/builder.h>`, `<spa/node/node.h>`.
- **Integration role:** Bridges async result events into simple sync-style iteration by temporarily attaching a listener and copying returned POD into caller builder memory.
- **Risks:** Builder capacity/alignment limits can drop results; helper assumes result callback path delivers expected type; temporary listener scope must remain valid for call duration.
- **Study notes:** Sync helpers enumerate one item per call (`max=1`), update caller index via `next`, and normalize positive async-like return to `0` when no param was captured.

