# Research: sources/multimedia/pipewire/spa/plugins/alsa/alsa-compress-offload-device.c

Source group: `group-025566-0465b6871ac5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/spa/plugins/alsa/90-pipewire-alsa.rules`
- **Purpose:** udev rules for ALSA card change events; apply PipeWire/ACP quirks by setting env vars like `ACP_PROFILE_SET`, `ACP_IGNORE`, and `ID_ID`.
- **Important symbols/config:** early filters (`SUBSYSTEM!="sound"`, `ACTION!="change"`, `KERNEL!="card*"`), bus routing labels (`pipewire_check_usb`, `pipewire_check_pci`, `pipewire_firewire_quirk`), many vendor/product ID mappings to profile-set `.conf` files.
- **Dependencies:** Linux udev matching, ALSA card sysfs attributes, downstream ACP profile-set files referenced by name.
- **Integration role:** bridges hardware detection to PipeWire ALSA ACP policy; determines which profile logic ACP uses before nodes are exposed.
- **Risks:** static ID tables can age; wrong/duplicate IDs misapply quirks; file is auto-overwritten on updates (local edits won’t persist).
- **Study notes:** trace behavior with `udevadm monitor --property`; verify each `ACP_PROFILE_SET` filename exists in ACP profile-set assets.

### `sources/multimedia/pipewire/spa/plugins/alsa/acp-tool.c`
- **Purpose:** interactive/one-shot CLI tool to probe ACP cards and inspect/control profiles, ports, volume, and mute.
- **Important symbols/config:** `struct data`, `command_list[]`, `do_probe()` (builds ACP property dict including `use-ucm=true`), `do_prompt()` poll loop, card event callbacks (`profile_changed`, `port_available`, etc.).
- **Dependencies:** `acp/acp.h` API, SPA JSON parser (`spa_json_*`) for `--properties`, POSIX I/O/poll.
- **Integration role:** developer diagnostics for ACP behavior used by ALSA device plugins.
- **Risks:** fixed arrays (`items[64]`, `argv[64]`) can truncate inputs; `cmd_card` is effectively a stub; minimal validation on numeric args.
- **Study notes:** useful commands are `list-verbose`, `set-profile`, `set-port`, `get/set-volume`, `get/set/toggle-mute`; compare callback output with runtime behavior in device plugins.

### `sources/multimedia/pipewire/spa/plugins/alsa/alsa-acp-device.c`
- **Purpose:** SPA `Device` implementation that exposes ACP-managed ALSA card profiles/routes and emits per-device nodes.
- **Important symbols/config:** `struct impl`, `emit_node()`, `emit_info()`, `build_profile()`, `build_route()`, `impl_enum_params()`, `impl_set_param()`; props `api.acp.auto-profile` and `api.acp.auto-port`.
- **Dependencies:** ACP core (`acp_card_*`, `acp_device_*`), SPA device/param/event APIs, loop source integration via ACP poll descriptors.
- **Integration role:** high-level ALSA card policy layer (profiles/ports/availability) between ACP and PipeWire session managers.
- **Risks:** `MAX_POLL` cap may miss descriptors on unusual hardware; route/profile validation is strict and may reject partial client requests; `alloca`-based temporary allocations depend on bounded sizes.
- **Study notes:** watch how ACP callbacks increment `params[*].user` to flip `SPA_PARAM_INFO_SERIAL`; this is key for notifying session managers of live topology changes.

### `sources/multimedia/pipewire/spa/plugins/alsa/alsa-compress-offload-device.c`
- **Purpose:** SPA `Device` enumerator for ALSA Compress-Offload endpoints (`/dev/snd/comprC*D*`) with simple `off/on` profiles.
- **Important symbols/config:** `set_profile()` scans `/dev/snd`, `emit_node()` builds sink node metadata, `build_profile()` exposes `off`/`on`.
- **Dependencies:** ALSA control API (`snd_ctl_*`), filesystem scan (`opendir/readdir`), helper `get_compress_offload_device_direction()`.
- **Integration role:** creates node objects for compress-offload sinks so session manager can instantiate `api.alsa.compress.offload.sink`.
- **Risks:** relies on `/dev/snd` naming and `d_type == DT_CHR`; capture path intentionally disabled (`#if 0`); direction detection failure aborts enumeration.
- **Study notes:** profile `0` removes nodes (disabled state); profile `1` re-enumerates nodes and updates class counts (`n_playback`, `n_capture`).

### `sources/multimedia/pipewire/spa/plugins/alsa/alsa-compress-offload-sink.c`
- **Purpose:** SPA `Node` sink that writes compressed bitstreams (MP3/AAC/FLAC/etc.) to ALSA Compress-Offload hardware.
- **Important symbols/config:** `struct impl` state machine, codec mapping `known_codecs[]`, format setup `init_audio_codec_info()` + `port_set_format()`, queued buffer writer `write_queued_output_buffers()`, timer-driven scheduling (`driver_timerfd`, `on_driver_timeout()`).
- **Dependencies:** `compress-offload-api.*` wrapper, ALSA compressed codec enums, SPA node/port/io/event APIs, data loop + timerfd system.
- **Integration role:** actual playback engine for compressed passthrough/offload pipelines; can operate as graph driver with custom pacing.
- **Risks:** parser expects `hw:<card>,<device>` while comments mention `:` separator; partial-write/queue logic is complex and timing-sensitive; unsupported codec/profile combinations return hard errors; freewheel/following transitions must stay race-free.
- **Study notes:** device starts only after enough queued data to avoid underrun; `SPA_PARAM_EnumPortConfig` forces passthrough mode; good place to inspect driver/follower behavior in real-time sinks.

### `sources/multimedia/pipewire/spa/plugins/alsa/alsa-pcm-device.c`
- **Purpose:** SPA `Device` enumerator for standard ALSA PCM playback/capture nodes with `off/on` profiles.
- **Important symbols/config:** `set_profile()`/`activate_profile()` iterate `snd_ctl_pcm_next_device`, `emit_node()` publishes per-stream node properties (`pcm.id`, `pcm.name`, `pcm.sync_id`).
- **Dependencies:** ALSA ctl/pcm info APIs, SPA device object/info/param APIs.
- **Integration role:** low-level ALSA card discovery path for regular PCM sinks/sources.
- **Risks:** node IDs are reassigned on each profile activation (session code must tolerate churn); no hotplug callback inside this component itself.
- **Study notes:** profile `0` cleanly removes emitted nodes; profile `1` enumerates both playback and capture per ALSA device number.

### `sources/multimedia/pipewire/spa/plugins/alsa/alsa-pcm-sink.c`
- **Purpose:** SPA `Node` sink for PCM playback (raw, IEC958, DSD) using shared ALSA PCM backend helpers.
- **Important symbols/config:** `impl_node_*`/`impl_node_port_*` methods, `port_set_format()`, `impl_node_process()` queue/write path, props include `SPA_PROP_device` and `SPA_PROP_latencyOffsetNsec`, optional `SPA_PROP_iec958Codecs`.
- **Dependencies:** shared `alsa-pcm.h` helper layer (`spa_alsa_*` functions), ALSA PCM API, SPA node/port/io/latency/tag APIs.
- **Integration role:** standard playback endpoint factory `SPA_NAME_API_ALSA_PCM_SINK`.
- **Risks:** format-sensitive behavior (different subtype parsers); buffer lifecycle relies on correct `SPA_IO_Buffers` ownership transitions; pause/start ordering influences underrun recovery.
- **Study notes:** unlike compress-offload sink, heavy runtime logic is delegated to shared `spa_alsa_*`; this file is mainly SPA interface glue and parameter policy.

### `sources/multimedia/pipewire/spa/plugins/alsa/alsa-pcm-source.c`
- **Purpose:** SPA `Node` source for PCM capture (raw audio) using the shared ALSA PCM backend.
- **Important symbols/config:** mirrors sink structure with output port direction; `impl_node_process()` recycles used buffers and dequeues captured buffers from `ready` list.
- **Dependencies:** `alsa-pcm.h` shared runtime, ALSA PCM capture path, SPA node/port/io/latency/tag APIs.
- **Integration role:** standard recording endpoint factory `SPA_NAME_API_ALSA_PCM_SOURCE`.
- **Risks:** only accepts `SPA_MEDIA_SUBTYPE_raw`; correct buffer recycling is critical to avoid starvation; following/freewheel path changes capture behavior.
- **Study notes:** compare with sink to understand symmetry: source manages `free` + `ready` queues and supports `port_reuse_buffer`, while sink marks outbound buffers and writes them out.

