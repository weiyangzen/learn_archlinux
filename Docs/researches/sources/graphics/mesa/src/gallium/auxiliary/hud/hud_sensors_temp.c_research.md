# Research: sources/graphics/mesa/src/gallium/auxiliary/hud/hud_sensors_temp.c

Source group: `group-020986-ce8a8d902c6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/hud/font.c`
- **Purpose:** Embeds a fixed 8x13 bitmap font (from freeglut) and uploads it into a Gallium texture for HUD text rendering.
- **Important symbols/config:** `SFG_Font`, `fgFontFixed8x13`, `Fixed8x13_Character_Map`, `util_font_draw_character`, `util_font_create_fixed_8x13`; texture layout is 16x16 glyph grid, each glyph `8x14` pixels.
- **Dependencies:** Gallium pipe interfaces (`pipe_context`, `pipe_screen`, resource/transfer APIs), uploader helpers (`pipe_texture_map/unmap`), util macros (`ARRAY_SIZE`).
- **Integration role:** Supplies `util_font_create(...)` used by HUD initialization; produces `util_font.texture`, `glyph_width`, `glyph_height` consumed by text vertex generation/shaders.
- **Risks:** Character map maintenance is error-prone (manual table); missing supported 8-bit texture format causes hard failure; font is fixed Latin-1 bitmap only.
- **Study notes:** `font->Height` is 14 (not 13), so packing math and shader normalization constants in HUD must match texture dimensions (`128x256`).

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/hud/font.h`
- **Purpose:** Public HUD font API and data contract.
- **Important symbols/config:** `enum util_font_name { UTIL_FONT_FIXED_8X13 }`, `struct util_font { texture, glyph_width, glyph_height }`, `util_font_create(...)`.
- **Dependencies:** Forward declarations for Gallium objects; `util/compiler.h` for `bool`.
- **Integration role:** Bridge between font atlas builder (`font.c`) and HUD renderer (`hud_context.c`).
- **Risks:** API currently assumes one built-in font; expanding fonts will require enum/API growth.
- **Study notes:** Header documents exact glyph-to-atlas coordinate math used by text draw path.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/hud/hud_context.c`
- **Purpose:** Core HUD orchestration: parse `GALLIUM_HUD*` env syntax, manage panes/graphs, collect query samples, build vertices, and render overlay.
- **Important symbols/config:** `hud_create/destroy/run/record_only`, `hud_parse_env_var`, `hud_pane_set_max_value`, `hud_graph_add_value`, global controls `huds_visible`, `hud_scale`, `hud_rotate`, `hud_opacity`; POSIX signal toggle handler.
- **Dependencies:** Gallium CSO/state APIs, TGSI text translation, uploader/util helpers, query install hooks from other HUD modules, OS env/signal/access APIs.
- **Integration role:** Central glue between metric providers (`hud_cpu`, `hud_driver_query`, etc.) and draw backend (font texture + shaders + accumulated vertex queues).
- **Risks:** Large monolithic parser/renderer makes behavior coupling high; global visibility/scale/rotation state is process-wide (shared across HUD contexts); manual env parsing is fragile; dynamic sort/ceiling logic is frame-incremental and can temporarily lag.
- **Study notes:**  
  - Draw flow: `hud_stop_queries` (collect + build vertices) -> `hud_draw_results` (render) -> `hud_start_queries` (arm next sampling).  
  - Supports multi-context sharing via `GALLIUM_HUD_SHARE=record_ctx,draw_ctx`.  
  - `simple,` mode bypasses graph boxes/lines and only prints text metrics.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/hud/hud_context.h`
- **Purpose:** External HUD lifecycle/runtime API.
- **Important symbols/config:** `hud_create`, `hud_destroy`, `hud_run`, `hud_record_only`, `hud_add_queue_for_monitoring`, callback typedef `hud_st_invalidate_state_func`.
- **Dependencies:** Forward decls for `cso_context`, `pipe_context/resource`, `st_context`, queue monitoring.
- **Integration role:** Entry points used by frontends/state tracker to attach HUD to a context and frame loop.
- **Risks:** Public API is minimal; callers must enforce correct context pairing (record vs draw).
- **Study notes:** `hud_run` expects target resource (typically backbuffer) and optional context filtering.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/hud/hud_cpu.c`
- **Purpose:** CPU and thread-related metric providers (CPU load, API/main thread busy %, queue counters).
- **Important symbols/config:** `get_cpu_stats` (OS-specific), `hud_cpu_graph_install`, `hud_thread_busy_install`, `hud_thread_counter_install`, `hud_get_num_cpus`, `HUD_COUNTER_*`.
- **Dependencies:** OS timing/thread helpers (`os_time_get`, `util_current_thread_get_time_nano`, `util_queue_get_thread_time_nano`), `/proc/stat` (Linux), `sysctl` (BSD), Win32 process/system time APIs.
- **Integration role:** Installs graph callbacks consumed by core HUD sampling loop.
- **Risks:** Platform semantics differ (Windows path measures process-centric times, not true per-core usage); Linux `cpuN` prefix match via `strstr(... ) == line` can be ambiguous for names like `cpu1` vs `cpu10`; queue counters are reset-on-read and can miss events if sampled irregularly.
- **Study notes:** Sampling is period-gated in microseconds from pane config; first sample initializes baselines only.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/hud/hud_cpufreq.c`
- **Purpose:** Optional (`HAVE_GALLIUM_EXTRA_HUD`) CPU frequency metrics from sysfs (`scaling_min/cur/max_freq`).
- **Important symbols/config:** `struct cpufreq_info`, global cache `gcpufreq_list`, `hud_get_num_cpufreq`, `hud_cpufreq_graph_install`, modes `CPUFREQ_MINIMUM/CURRENT/MAXIMUM`.
- **Dependencies:** Linux sysfs and directory scanning, mutex/list utilities.
- **Integration role:** Adds `cpufreq-*` graphs and emits values as Hz (KHz * 1000), with pane type set by parser to HZ.
- **Risks:** Static global objects are never freed; no hotplug refresh after initial scan; shared `cpufreq_info` state per CPU/mode can couple multiple graphs using same object.
- **Study notes:** Discovery adds 3 metrics per CPU only if `scaling_cur_freq` exists.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/hud/hud_diskstat.c`
- **Purpose:** Optional (`HAVE_GALLIUM_EXTRA_HUD`) block device throughput metrics from `/sys/block/*/stat`.
- **Important symbols/config:** `struct stat_s`, `struct diskstat_info`, `hud_get_num_disks`, `hud_diskstat_graph_install`, modes `DISKSTAT_RD/WR`.
- **Dependencies:** Linux sysfs scanning, mutex/list helpers, periodic sampling.
- **Integration role:** Exposes `diskstat-rd-*` / `diskstat-wr-*` providers; parser tags pane type as bytes.
- **Risks:** Initial device list is static (no hotplug updates); integer/float conversions can lose precision for small deltas; duplicate includes and broad scanning increase maintenance noise.
- **Study notes:** Throughput calculation uses sector delta * 512 normalized by configured sampling period.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/hud/hud_driver_query.c`
- **Purpose:** Generic Gallium query metric backend (driver queries + pipeline stats + batch query ring to reduce stalls).
- **Important symbols/config:** `NUM_QUERIES=8`, `hud_batch_query_context`, `hud_batch_query_update/begin/cleanup`, `hud_pipe_query_install`, `hud_driver_query_install`.
- **Dependencies:** `pipe_context` query APIs (`create_query`, `create_batch_query`, `begin/end/get_query_result`), timing/util alloc helpers.
- **Integration role:** Supplies reusable query plumbing for metrics named in `GALLIUM_HUD` and discovered from `get_driver_query_info`.
- **Risks:** If all ring slots stay busy, samples are dropped (explicit warning path); incompatible/too many batched queries can fail entire batch path; cumulative/average interpretation depends on `result_type`.
- **Study notes:** Non-batch path maintains per-graph query ring; batch path shares one batched object set across graphs for lower overhead.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/hud/hud_fps.c`
- **Purpose:** FPS and frametime graph providers.
- **Important symbols/config:** `struct fps_info { frametime, frames, last_time }`, `hud_fps_graph_install`, `hud_frametime_graph_install`, `query_fps`.
- **Dependencies:** `os_time_get`, HUD graph API.
- **Integration role:** Lightweight built-in metrics usually used as default/first HUD indicator.
- **Risks:** FPS graph period-based aggregation can smooth out spikes; frametime graph updates every frame and can be noisier.
- **Study notes:** Time units: frametime is milliseconds (`us / 1000`), FPS uses microsecond timing window.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/hud/hud_nic.c`
- **Purpose:** Optional (`HAVE_GALLIUM_EXTRA_HUD`) NIC utilization and wireless RSSI metrics.
- **Important symbols/config:** `struct nic_info`, `hud_get_num_nics`, `hud_nic_graph_install`, modes `NIC_DIRECTION_RX/TX/RSSI_DBM`; wireless ioctl paths `SIOCGIWRATE`, `SIOCGIWSTATS`.
- **Dependencies:** Linux `/sys/class/net`, socket/ioctl wireless extensions, mutex/list helpers.
- **Integration role:** Adds `nic-rx-*`, `nic-tx-*`, `nic-rssi-*` sources and reports RX/TX as percent of link speed.
- **Risks:** Depends on legacy wireless ioctls; speed detection may fail/return unexpected values; integer math in throughput conversion can under-report low traffic; static discovery (no dynamic NIC changes).
- **Study notes:** RSSI path reports negative dBm by negating wireless quality level value; parser sets pane type to DBM for RSSI.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/hud/hud_private.h`
- **Purpose:** Internal HUD data model and cross-module private APIs.
- **Important symbols/config:** `struct hud_context`, `struct hud_pane`, `struct hud_graph`, `enum hud_counter`, compile-time feature blocks (`HAVE_GALLIUM_EXTRA_HUD`, `HAVE_LIBSENSORS`), `ALL_CPUS`.
- **Dependencies:** Pipe/cso/font/context headers and Mesa util list.
- **Integration role:** Core contract that all HUD metric modules implement against (`query_new_value`, optional `begin_query`, cleanup callbacks).
- **Risks:** Tight coupling via shared mutable structs; many fields are lifecycle-sensitive (record/draw context split, shared buffers, query pointers).
- **Study notes:** `hud_graph.vertices` is a ring-like x/y array; pane `period` is in microseconds and drives all sampling cadence.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/hud/hud_sensors_temp.c`
- **Purpose:** Optional (`HAVE_LIBSENSORS`) lm-sensors-backed metrics for temperature, voltage, current, power.
- **Important symbols/config:** `struct sensors_temp_info`, `hud_get_num_sensors`, `hud_sensors_temp_graph_install`, modes `SENSORS_TEMP_*`, `SENSORS_VOLTAGE_CURRENT`, `SENSORS_CURRENT_CURRENT`, `SENSORS_POWER_CURRENT`.
- **Dependencies:** `libsensors` APIs (`sensors_init`, chip/feature/subfeature iteration, `sensors_get_value`), mutex/list utilities.
- **Integration role:** Exposes `sensors_*` query names consumed by env parser; maps units into HUD query types (set in parser) and scales some values (A/W to mA/mW).
- **Risks:** Sensor inventory is static after first scan; stores pointers to libsensors feature structures for long-term reuse; no explicit teardown path shown for sensor cache.
- **Study notes:** Builds readable names as `chip.feature`; graph labels are shortened (`chipname` truncated in display name) to fit HUD text.

