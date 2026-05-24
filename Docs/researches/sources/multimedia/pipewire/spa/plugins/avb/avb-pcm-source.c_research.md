# Research: sources/multimedia/pipewire/spa/plugins/avb/avb-pcm-source.c

Source group: `group-025582-8004538220c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/spa/plugins/avb/avb-pcm-sink.c`
- **Purpose:** SPA node implementation for AVB PCM **sink** (`Audio/Sink`), exposing one **input** port and forwarding queued client buffers into AVB transmit path (`spa_avb_write`).
- **Important symbols/config:**
  - `CHECK_PORT` enforces only `(INPUT, port 0)`.
  - Node params: `PropInfo`, `Props`, `IO`, `ProcessLatency`.
  - Port params: `EnumFormat`, `Format`, `Buffers`, `Meta`, `IO`, `Latency`.
  - `reset_props()` seeds AVB defaults (`ifname`, MAC, streamid, mtt, uncertainty, frames/pdu).
- **Dependencies:** heavy SPA node/pod APIs plus AVB backend helpers in `avb-pcm.c` (`spa_avb_set_format/start/pause/write/...`).
- **Integration role:** control-plane and buffer-lifecycle wrapper around shared AVB core; handles param negotiation, IO wiring (`SPA_IO_Buffers`, `SPA_IO_RateMatch`, `SPA_IO_Clock`, `SPA_IO_Position`), then enqueues filled buffers to `port->ready` in `impl_node_process`.
- **Risks/edge cases:**
  - Start requires both format and buffers; otherwise `-EIO`.
  - Buffer mapping hard requirement (`d[0].data != NULL`), no fallback.
  - `impl_node_process` freewheel path forces `NEED_DATA`, potentially masking downstream starvation behavior.
- **Study notes:** compare with source variant to understand directional inversions; most logic is shared and differs mainly in process loop and latency direction handling.

## `sources/multimedia/pipewire/spa/plugins/avb/avb-pcm-source.c`
- **Purpose:** SPA node implementation for AVB PCM **source** (`Audio/Source`), exposing one **output** port and delivering AVB-received audio to graph buffers.
- **Important symbols/config:**
  - `CHECK_PORT` enforces only `(OUTPUT, port 0)`.
  - Same node/port param surfaces as sink, with output-side semantics.
  - `impl_node_process` dequeues from `port->ready` and reports `SPA_STATUS_HAVE_DATA`.
- **Dependencies:** same SPA APIs and shared AVB core (`spa_avb_read`, `spa_avb_recycle_buffer`, `spa_avb_start/pause`).
- **Integration role:** bridges AVB receive ringbuffer (filled asynchronously by socket callback in core) into PipeWire pull model; recycles old `io->buffer_id` before publishing next one.
- **Risks/edge cases:**
  - If not `following`, process returns `SPA_STATUS_OK` even with empty ready list; timing model depends on follower assignment.
  - Same mapped-memory assumption for buffers.
  - Latency enum adds process latency only when `latency.direction == OUTPUT` (sink uses INPUT); easy to break if refactoring both files together.
- **Study notes:** file is intentionally near-mirror of sink; keep diffs minimal and direction-aware during maintenance.

## `sources/multimedia/pipewire/spa/plugins/avb/avb-pcm.c`
- **Purpose:** shared AVB PCM engine for both node types: property parsing, format enum/setup, socket/timer setup, AVB packet I/O, ringbuffer staging, scheduling/start/pause.
- **Important symbols/config:**
  - Config keys handled by `avb_set_param`: audio defaults and AVB transport knobs (`avb.ifname`, `avb.macaddr`, `avb.streamid`, `avb.mtt`, `avb.time-uncertainty`, `frames-per-pdu`, internal latency, `clock.name`).
  - AVB timing: `TAI_OFFSET`, `SO_TXTIME`, `SCM_TXTIME`, `CLOCK_TAI` vs realtime timerfd conversion.
  - Format conversion helpers: `spa_format_to_aaf`, `spa_rate_to_aaf`, `calc_frame_size`.
  - Runtime loops: `avb_on_socket_event` (RX), `avb_on_timeout_event` (periodic TX/RX service), `set_timers`, follower reassignment.
- **Dependencies:**
  - Linux AF_PACKET/raw TSN, multicast membership, timestamping socket opts.
  - SPA loop/system/ringbuffer/dll utilities and AVBTP packet macros (`avbtp/packets.h`).
- **Integration role:** actual transport/data plane behind both SPA nodes; node files mostly delegate here.
- **Risks/edge cases:**
  - **Key mismatch likely bug:** `spa_avb_add_prop_params` writes `"avb.macadr"` while parser expects `"avb.macaddr"`; round-trip props may lose MAC updates.
  - TX/RX robustness relies on strict packet size/subtype checks; invalid packets dropped with logs only.
  - Overrun/underrun handling is warn-and-continue; no adaptive recovery beyond dropping/zero-filling.
  - `close(state->sockfd/timerfd)` in clear paths assumes valid descriptors; safety depends on initialization discipline.
- **Study notes:** this is the main file to understand behavior; trace path: `spa_avb_set_format` -> `spa_avb_start` -> timeout/socket callbacks -> `spa_avb_write/read`.

## `sources/multimedia/pipewire/spa/plugins/avb/avb-pcm.h`
- **Purpose:** shared definitions for AVB PCM plugin state, ports, buffers, defaults, and public helper prototypes.
- **Important symbols/config:**
  - Defaults: interface/MAC/streamid/timing/frame settings (`DEFAULT_*` constants).
  - Core structs: `props`, `buffer`, `port`, `state` (includes node state, clock/position IO, socket/timer machinery, ringbuffer, latency).
  - Inline parsers/formatters: `parse_addr`, `parse_streamid`, stringify counterparts, `spa_avb_parse_rates`.
- **Dependencies:** Linux networking headers, AVBTP packet types, SPA plugin/node/audio/ringbuffer/json APIs.
- **Integration role:** contract between node wrappers (`*-sink.c`, `*-source.c`) and shared engine (`avb-pcm.c`).
- **Risks/edge cases:**
  - `spa_avb_parse_rates` uses relaxed JSON parsing and `atoi`; weak validation for malformed rate entries.
  - State struct is dense and cross-cutting; lifetime/order bugs can appear if init/clear paths diverge.
- **Study notes:** use as field map when reading control/data flow across files.

## `sources/multimedia/pipewire/spa/plugins/avb/avb.c`
- **Purpose:** plugin entrypoint exporting handle factories.
- **Important symbols/config:**
  - `SPA_LOG_TOPIC_DEFINE(avb_log_topic, "spa.avb")`.
  - `spa_handle_factory_enum` returns sink then source factories by index.
- **Dependencies:** SPA plugin/log APIs; extern factories from sink/source units.
- **Integration role:** glue that makes both AVB node types discoverable by SPA loader.
- **Risks/edge cases:** minimal; only index-based factory enumeration and argument validation.
- **Study notes:** confirms plugin exposes exactly two factories.

## `sources/multimedia/pipewire/spa/plugins/avb/avb.h`
- **Purpose:** AVB plugin-local logging header.
- **Important symbols/config:**
  - Declares `avb_log_topic`.
  - `avb_log_topic_init()` helper wraps `spa_log_topic_init`.
- **Dependencies:** SPA logging.
- **Integration role:** shared logging setup used during node init.
- **Risks/edge cases:** none significant.
- **Study notes:** tiny utility header, useful for tracing log-topic scope.

## `sources/multimedia/pipewire/spa/plugins/avb/meson.build`
- **Purpose:** build definition for AVB SPA shared module.
- **Important symbols/config:**
  - Builds `spa-avb` from `avb.c`, `avb.h`, `avb-pcm-sink.c`, `avb-pcm-source.c`, `avb-pcm.c`.
  - Depends on `spa_dep`, `mathlib`, `epoll_shim_dep`.
  - Installs to `spa_plugindir / 'avb'`.
- **Dependencies/integration role:** packaging point that turns source set into loadable SPA plugin.
- **Risks/edge cases:** header (`avb.h`) listed in sources is harmless but non-essential; dependency correctness (especially Linux socket/timestamp features via platform shims) is key for portability.
- **Study notes:** confirms module boundary and runtime install location.

