# Research: sources/multimedia/pipewire/spa/plugins/alsa/compress-offload-api-util.h

Source group: `group-025567-cd9c0c340b0a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/spa/plugins/alsa/alsa-pcm.c`
- **Purpose:** Core SPA ALSA PCM engine for PipeWire audio nodes (open/close device, format negotiation, scheduling, sync, read/write, recovery, property plumbing).
- **Important symbols/config:**
  - Global card/state registries: `cards`, `states`; shared card lifecycle via `ensure_card()/release_card()`.
  - Property path: `alsa_set_param()`, `spa_alsa_enum_propinfo()`, `spa_alsa_add_prop_params()`, `spa_alsa_parse_prop_params()`.
  - Format negotiation: `spa_alsa_enum_format()`, `enum_pcm_formats()`, `enum_iec958_formats()`, `enum_dsd_formats()`, `spa_alsa_set_format()`.
  - Scheduling and sync: timer (`alsa_timer_wakeup_event`) vs IRQ (`alsa_irq_wakeup_event`), DLL-based drift correction in `update_time()`.
  - Follower/driver topology: `spa_alsa_reassign_follower()`, linking with `snd_pcm_link`, resample/matching decisions.
  - Bound ALSA controls exposed as params: `api.alsa.bind-ctl.*`, ctl poll integration.
- **Dependencies:** ALSA PCM/CTL/UCM APIs, SPA loop/system/timerfd/logging/pod/param APIs.
- **Integration role:** Backend used by ALSA source/sink node factories; emits node/port info and reacts to graph clocks/IO (`SPA_IO_Clock`, `SPA_IO_Position`, `SPA_IO_RateMatch`).
- **Risks / edge cases:**
  - Complex state machine (`opened/prepared/started/linked/following`) is easy to desync under error/recovery paths.
  - `spa_alsa_parse_prop_params()` increments `changed` even when key is ignored, potentially causing spurious param-change emission.
  - Bound ctl handling supports limited types for writes (bool/int); unsupported types are read-only-ish and warning-driven.
  - Large reliance on ALSA driver timestamp quality; fallback/disabling logic exists but may mask hardware quirks.
- **Study notes:** Start tracing from `spa_alsa_init()` → `spa_alsa_open()` → `spa_alsa_set_format()` → `spa_alsa_prepare()/start()` → wakeup handlers → `spa_alsa_write/read()`.

### `sources/multimedia/pipewire/spa/plugins/alsa/alsa-pcm.h`
- **Purpose:** Public/internal contract for PCM backend state, constants, helpers, and function declarations.
- **Important symbols/config:**
  - `struct state` is the central runtime object (device, format, latency, buffers, loops, clocking, ctl binding, follower linkage).
  - Defaults/macros: `DEFAULT_PERIOD`, `DEFAULT_RATE`, `MAX_CHANNELS`, `MAX_POLL`, `MAX_HTIMESTAMP_ERROR`.
  - Shared helper parsers: channel positions, allowed rates, IEC958 codec mask parsing.
- **Dependencies:** ALSA (`asoundlib`, UCM), SPA node/param/io/dll/ratelimit/loop infra.
- **Integration role:** Shared by PCM source/sink implementations and `alsa-pcm.c`.
- **Risks:** Very large mutable state surface increases coupling; many bitfields require strict lifecycle discipline.
- **Study notes:** Map struct fields to phases (discovery, format, scheduling, processing) to reduce cognitive load.

### `sources/multimedia/pipewire/spa/plugins/alsa/alsa-seq-bridge.c`
- **Purpose:** SPA node wrapper exposing ALSA sequencer ports as dynamic PipeWire MIDI/control ports.
- **Important symbols/config:**
  - Node methods: enum/set params, set IO, send Start/Pause/Suspend, per-port format/buffer/io/process handling.
  - Dynamic port management via `on_port_info()` + `update_stream_port()`.
  - Port metadata composition in `emit_port_info()` (path, alias, group, card, optional `control.ump`).
- **Dependencies:** ALSA sequencer APIs, SPA node/control/latency/buffer APIs, `alsa-seq.*`.
- **Integration role:** Control-plane bridge between PipeWire graph and low-level sequencer engine (`spa_alsa_seq_*`).
- **Risks:** Dynamic port churn + mixed thread/loop updates require careful lock handoff (`spa_loop_locked` helpers).
- **Study notes:** Read alongside `alsa-seq.c`; this file is mostly node interface glue.

### `sources/multimedia/pipewire/spa/plugins/alsa/alsa-seq.c`
- **Purpose:** ALSA sequencer runtime engine (open sequencer clients, subscribe/unsubscribe ports, queue timing, MIDI/UMP read/write).
- **Important symbols/config:**
  - Dual connections: `sys` (topology events) and `event` (RT queue I/O).
  - UMP probing/enablement in `seq_open()` under `HAVE_ALSA_UMP`.
  - Event processing pipeline: `process_read()` (ALSA→SPA control sequence), `process_write()` (SPA controls→ALSA events).
  - Timing loop: DLL-based queue drift tracking in `update_time()`, timerfd wakeups in `alsa_on_timeout_event()`.
- **Dependencies:** ALSA seq + optional UMP API, SPA dll/loop/timer/control/pod utilities.
- **Integration role:** Data-plane engine used by `alsa-seq-bridge.c`.
- **Risks:** Timestamp/queue drift handling is subtle; malformed control buffers or oversized sysex can pressure buffer limits.
- **Study notes:** Follow start/pause transitions (`spa_alsa_seq_start/pause`) and the follower mode (`is_following`, reassign).

### `sources/multimedia/pipewire/spa/plugins/alsa/alsa-seq.h`
- **Purpose:** Header for sequencer bridge runtime types and API.
- **Important symbols/config:**
  - Core objects: `seq_state`, `seq_stream`, `seq_port`, `seq_conn`.
  - Port limits: `MAX_PORTS`, `MAX_BUFFERS`, `MAX_EVENT_SIZE`.
  - Validation/access macros (`CHECK_PORT`, `GET_PORT`).
- **Dependencies:** ALSA seq/UMP headers, SPA node/io/param/dll/list.
- **Integration role:** Shared contract for `alsa-seq.c` and `alsa-seq-bridge.c`.
- **Risks:** Static sizing can cap scalability (ports/buffer counts) and must match runtime expectations.
- **Study notes:** Use as schema reference while reading both seq C files.

### `sources/multimedia/pipewire/spa/plugins/alsa/alsa-udev.c`
- **Purpose:** SPA device enumerator/monitor for ALSA cards via udev + inotify; emits PCM and compress-offload device objects.
- **Important symbols/config:**
  - Card tracking (`struct card`) includes accessibility, emitted state, wireless USB status, per-device local IDs.
  - Discovery pipeline: `enum_cards()` + monitor callbacks (`impl_on_fd_events`, `impl_on_usb_events`) + `process_card()`.
  - Availability gates: `/dev/snd` access checks, busy checks via `/proc/asound` (unless `expose_busy`), ACP ignore/modem filtering.
  - Emission: `emit_added_object_info()` emits separate object infos for PCM and compress-offload.
- **Dependencies:** libudev, ALSA card metadata calls, filesystem/inotify, SPA device monitor APIs.
- **Integration role:** Hotplug source for ALSA device factories in PipeWire.
- **Risks / notable issue:**
  - In `impl_init()`, option parsing uses `else if` chain across different keys, so only the first matching key among provided options is applied.
  - Busy/access races are possible around device node creation/removal; mitigated with inotify retries.
- **Study notes:** Understand ID mapping (`(card+1)*2 [+1]`) to see how remove/add stability is maintained.

### `sources/multimedia/pipewire/spa/plugins/alsa/alsa.c`
- **Purpose:** Plugin entrypoint enumerating ALSA SPA handle factories.
- **Important symbols/config:** `spa_handle_factory_enum()` with compile-time gating for udev and compress-offload.
- **Dependencies:** SPA plugin API, factory symbols from ALSA modules.
- **Integration role:** Registration glue so PipeWire can instantiate ALSA components.
- **Risks:** Factory index ordering is ABI-sensitive for callers iterating by index.
- **Study notes:** Quick map of what features are compiled in.

### `sources/multimedia/pipewire/spa/plugins/alsa/alsa.h`
- **Purpose:** Shared ALSA plugin logging topic declaration/init helper.
- **Important symbols/config:** `alsa_log_topic`, `alsa_log_topic_init()`, `SPA_LOG_TOPIC_DEFAULT` override.
- **Dependencies:** SPA logging support.
- **Integration role:** Consistent log topic across ALSA plugin sources.
- **Risks:** Minimal.
- **Study notes:** Mostly infrastructure boilerplate.

### `sources/multimedia/pipewire/spa/plugins/alsa/compress-offload-api-util.c`
- **Purpose:** Utility wrapper to query compress-offload device direction while keeping conflicting ALSA headers isolated.
- **Important symbols/config:** `get_compress_offload_device_direction()` maps kernel direction to local enum.
- **Dependencies:** `compress-offload-api.*`, kernel compress constants.
- **Integration role:** Bridge helper for modules that need direction but cannot include both header families.
- **Risks:** Direction unknown path returns `-EINVAL`; callers must treat as unsupported.
- **Study notes:** Small shim, but important for header-conflict boundary.

### `sources/multimedia/pipewire/spa/plugins/alsa/compress-offload-api-util.h`
- **Purpose:** Public utility declarations and visibility macro for compress-offload helper layer.
- **Important symbols/config:** `COMPR_API_PRIVATE`, `enum spa_compress_offload_direction`, direction query API.
- **Dependencies:** SPA log headers.
- **Integration role:** Shared interface between ALSA plugin code and compress-offload utility implementation.
- **Risks:** Visibility macro portability nuances across compilers.
- **Study notes:** Documents the core reason for the wrapper (header conflicts).

### `sources/multimedia/pipewire/spa/plugins/alsa/compress-offload-api.c`
- **Purpose:** Thin ioctl-based API around Linux ALSA compress-offload device nodes.
- **Important symbols/config:**
  - Context lifecycle: `compress_offload_api_open/close`.
  - Capability/codec introspection: `get_caps`, `get_codec_caps`, `supports_codec`.
  - Stream control: `start/stop/pause/resume/drain`.
  - Data path: `compress_offload_api_write`, timestamps, available space.
- **Dependencies:** Linux `sound/compress_*` ioctls, POSIX fd/ioctl/write.
- **Integration role:** Low-level backend used by higher-level ALSA compress-offload node/device components.
- **Risks / notable issues:**
  - `compress_offload_api_close()` closes fd only when `fd > 0`; `fd == 0` would leak.
  - Assertion in `compress_offload_api_set_params()` appears to compare `fragment_size <= caps.max_fragments` instead of `num_fragments <= ...` (likely typo).
  - Uses `assert` for parameter validation; behavior differs in release builds.
- **Study notes:** This file is intentionally PipeWire-light; useful candidate for isolated unit tests/mocks.

### `sources/multimedia/pipewire/spa/plugins/alsa/compress-offload-api.h`
- **Purpose:** API contract for compress-offload abstraction layer.
- **Important symbols/config:** Opaque context + full operation set (open/configure/query/control/write).
- **Dependencies:** kernel compress headers, SPA logging type, util header.
- **Integration role:** Stable interface boundary for compress-offload users in plugin.
- **Risks:** API assumes caller enforces sequencing (e.g., set params before start/write).
- **Study notes:** Read comments for design intent (replacement for tinycompress and possible backend swapping).

### `sources/multimedia/pipewire/spa/plugins/alsa/meson.build`
- **Purpose:** Build wiring for ALSA SPA plugin, optional udev/compress-offload, and helper tools.
- **Important symbols/config:**
  - `spa_alsa_sources` base list plus conditional append for `alsa-udev.c` and compress-offload files.
  - `spa_alsa_dependencies` includes `alsa_dep`, `epoll_shim_dep`, `libinotify_dep`, optional `libudev_dep`.
  - Produces shared library `spa-alsa` and test executables `test-timer`, `test-hw-params`, plus `spa-acp-tool`.
- **Dependencies:** Meson options (`compress_offload_option`, `libudev_dep`), ACP subdir lib.
- **Integration role:** Determines feature matrix and install artifacts.
- **Risks:** Feature-dependent source inclusion can hide integration breakage unless CI covers all option combinations.
- **Study notes:** Use this as the authoritative map for compile-time toggles.

### `sources/multimedia/pipewire/spa/plugins/alsa/test-hw-params.c`
- **Purpose:** Standalone diagnostic tool to inspect ALSA device identity, channel maps, and hardware params.
- **Important symbols/config:** CLI flags `--device`, `--capture`; uses `snd_pcm_info`, `snd_pcm_query_chmaps`, `snd_pcm_hw_params_dump`.
- **Dependencies:** ALSA asoundlib; minimal SPA (`spa/utils/defs.h`).
- **Integration role:** Developer test aid, not runtime plugin path.
- **Risks:** None major; primarily observability tooling.
- **Study notes:** Useful for reproducing format/channel-map negotiation behavior seen in `alsa-pcm.c`.

