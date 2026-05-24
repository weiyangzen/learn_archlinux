# Research: sources/multimedia/alsa-lib/src/pcm/pcm_mmap_emul.c

Source group: `group-022902-4c35281e13a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-lib/src/pcm/pcm_mmap_emul.c`

- **Purpose:** Wraps a slave PCM to emulate `MMAP_*` access when hardware only supports `RW_*`, so mmap-oriented apps can still run.
- **Important symbols/config:**
  - `mmap_emul_t` tracks `mmap_emul` mode and independent `hw_ptr`/`appl_ptr`.
  - `snd_pcm_mmap_emul_hw_refine()` and `snd_pcm_mmap_emul_hw_params()` implement ACCESS fallback (`MMAP_*` -> `RW_*`) while preserving client-visible mmap semantics.
  - `sync_slave_write()` / `sync_slave_read()` bridge ring-buffer deltas between emulated mmap buffer and slave I/O path.
  - Config entry: `type mmap_emul`, `slave ...`.
- **Dependencies/integration role:** Uses generic wrapper ops (`pcm_generic.h`) and core hw/sw-param APIs (`pcm_params` flow). Often inserted by higher-level `plug` when mmap is requested but unsupported.
- **Risks:** Pointer-sync logic is delicate (boundary wrap, start-threshold hacks). Emulation may diverge from true mmap timing/latency behavior, especially around commit/update ordering.
- **Study notes:** Trace `mmap_commit` + `avail_update` for playback vs capture separately; that’s where emulation correctness lives.

---

## `sources/multimedia/alsa-lib/src/pcm/pcm_mulaw.c`

- **Purpose:** Converts between μ-law and linear PCM (or between μ-law and a linear slave format) as a plugin layer.
- **Important symbols/config:**
  - Codec primitives: `s16_to_ulaw()` and `ulaw_to_s16()`.
  - Transfer engines: `snd_pcm_mulaw_encode()` / `snd_pcm_mulaw_decode()` with `plugin_ops.h` get/put jump tables.
  - `snd_pcm_mulaw_t` stores `getput_idx`, selected conversion `func`, and slave format `sformat`.
  - Config entry: `type mulaw`, `slave ...` with mandatory slave format validation.
- **Dependencies/integration role:** Built on `snd_pcm_plugin_t` framework (`pcm_plugin.c/h`), plus linear format index helpers (`snd_pcm_linear_get_index/put_index`).
- **Risks:** Narrow format assumptions (16-bit intermediate) and macro/goto conversion tables are hard to audit; format-index mismatch would corrupt samples.
- **Study notes:** Verify direction logic in `snd_pcm_mulaw_hw_params()` (playback vs capture, slave μ-law vs slave linear).

---

## `sources/multimedia/alsa-lib/src/pcm/pcm_multi.c`

- **Purpose:** Aggregates multiple slave PCMs into one logical PCM with channel bindings across devices/substreams.
- **Important symbols/config:**
  - `snd_pcm_multi_t` holds slaves, channel map (`channels[]`), `master_slave`, and synthetic pointers.
  - `reset_links()`, `snd_pcm_multi_link_slaves()`, `snd_pcm_multi_link()/unlink()` manage trigger-link topology.
  - `snd_pcm_multi_hw_refine()` iteratively intersects constraints across all slaves.
  - Custom `mmap` exposes per-channel slave mmap areas as a combined complex layout.
  - Config entry: `type multi`, `slaves {}`, `bindings {}`, optional `master`.
- **Dependencies/integration role:** Relies on generic PCM core calls (`hw_refine/params`, poll, status, link/unlink); intended upstream of route/plug for interleaved-friendly conversion.
- **Risks:** Synchronization drift across slaves (different hw_ptr progress), partial rewind/forward realignment complexity, link-state edge cases.
- **Study notes:** Focus on `snd_pcm_multi_hwptr_update()` (min/max avail policy by stream direction) and channel binding validation in `_snd_pcm_multi_open()`.

---

## `sources/multimedia/alsa-lib/src/pcm/pcm_null.c`

- **Purpose:** Null sink/source PCM: playback discards data, capture yields synthetic stream behavior (using `/dev/full` fd for pollability).
- **Important symbols/config:**
  - `snd_pcm_null_t` stores PCM state, pointers, poll fd, optional fixed channel-map query.
  - Fast ops implement minimal state machine (`prepare/start/drop/pause/...`) and pointer movement on read/write/mmap_commit.
  - `snd_pcm_null_hw_refine()` enforces sane min period size and advertises mmap/resume/pause capability bits.
  - Config entry: `type null`, optional `chmap`.
- **Dependencies/integration role:** Mostly standalone pseudo-device but conforms to ALSA hw/sw param and mmap APIs, useful for testing/pipelines.
- **Risks:** Behavioral mismatch vs real capture hardware (always “available” model), and unusual `/dev/full` read choice may surprise maintainers.
- **Study notes:** State transitions are intentionally shallow; verify consumers don’t assume real-time hardware progression semantics.

---

## `sources/multimedia/alsa-lib/src/pcm/pcm_params.c`

- **Purpose:** Core PCM parameter refinement/selection engine (`hw_params`, `sw_params`, masks/intervals, constraint propagation rules).
- **Important symbols/config:**
  - Public setters/getters: `snd_pcm_hw_param_set_*`, `snd_pcm_hw_param_get_*`, `snd_pcm_hw_refine()`.
  - Soft rule solver: `snd_pcm_hw_refine_soft()` using `refine_rules[]`, `refine_masks[]`, `refine_intervals[]`.
  - Slave negotiation helpers: `snd_pcm_hw_refine_slave()` and `snd_pcm_hw_params_slave()`.
  - Final installer: `_snd_pcm_hw_params_internal()` chooses config, runs `hw_params`, populates runtime fields, applies default sw params, and mmaps.
- **Dependencies/integration role:** Foundational for essentially all PCM plugins/devices; every plugin’s `hw_refine/hw_params` hooks into this machinery.
- **Risks:** Very high coupling and subtle boundary/dir semantics (`openmin/openmax`, `SND_TRY` rollback). Small changes can regress many plugins.
- **Study notes:** Keep a mental model of `cmask/rmask` propagation and iterative refine loops; that explains most negotiation behavior.

---

## `sources/multimedia/alsa-lib/src/pcm/pcm_plug.c`

- **Purpose:** Automatic conversion orchestrator for access/format/channels/rate, dynamically stacking converter plugins between client and requested slave.
- **Important symbols/config:**
  - `snd_pcm_plug_t` stores requested slave constraints (`sformat/schannels/srate`), route policy/ttable, rate converter config.
  - Negotiation pipeline: `snd_pcm_plug_hw_refine_*` + `snd_pcm_plug_hw_params()`.
  - Dynamic chain builder: `snd_pcm_plug_insert_plugins()` running ordered transforms (mmap emul, format, route, rate, etc.).
  - Conversion selectors: `snd_pcm_plug_slave_format()`, channel policy (`COPY/AVERAGE/DUP/DEFAULT`), `check_access_change()`.
  - Config entry: `type plug`, `slave`, optional `ttable`, `route_policy`, `rate_converter`.
- **Dependencies/integration role:** Central high-level “compatibility” plugin; depends on many optional plugin modules (`rate`, `route`, `linear`, `mulaw`, `alaw`, `adpcm`, `iec958`, `mmap_emul`).
- **Risks:** Ordering-sensitive chain insertion; compile-time feature matrix changes behavior. Route/rate interactions can produce unexpected negotiated params.
- **Study notes:** Debugging usually means inspecting chosen `sparams` and which transform function in `funcs[]` actually fires.

---

## `sources/multimedia/alsa-lib/src/pcm/pcm_plugin.c`

- **Purpose:** Shared runtime engine for conversion plugins based on `snd_pcm_plugin_t`: read/write area transfer loops, pointer sync, undo handling, and fast ops.
- **Important symbols/config:**
  - Initialization and defaults: `snd_pcm_plugin_init()`, default undo callbacks.
  - Data paths: `snd_pcm_plugin_write_areas()`, `snd_pcm_plugin_read_areas()`, `snd_pcm_plugin_mmap_commit()`.
  - Pointer/status sync: `snd_pcm_plugin_sync_hw_ptr*()`, `snd_pcm_plugin_avail_update()`, `snd_pcm_plugin_status()`.
  - Wait heuristic: `snd_pcm_plugin_may_wait_for_avail_min_conv()` dynamically adjusts slave `avail_min` for mmap capture edge cases.
  - Exported ops table: `snd_pcm_plugin_fast_ops`.
- **Dependencies/integration role:** Underpins plugins like μ-law/alaw/adpcm/linear converters and extplug-like generic wrappers.
- **Risks:** Complex partial-commit undo and capture mmap sync logic; mistakes can cause drift, underrun/overrun, or excessive waiting.
- **Study notes:** For timing bugs, inspect capture mmap path first (`avail_update` consuming/committing slave data is non-obvious but intentional).

---

## `sources/multimedia/alsa-lib/src/pcm/pcm_plugin.h`

- **Purpose:** Internal header defining plugin transfer interfaces, plugin state struct, and exported helper APIs/symbol aliases.
- **Important symbols/config:**
  - Core type: `snd_pcm_plugin_t` (`gen`, read/write callbacks, undo callbacks, init, local pointers).
  - Function pointer typedefs for area-transfer and undo paths.
  - Externs/prototypes for shared plugin runtime (`snd_pcm_plugin_*`) and codec helpers (`linear`, `alaw`, `mulaw`, `adpcm`).
  - Symbol remapping macros (`#define snd_pcm_* snd1_pcm_*`) for internal namespace isolation.
- **Dependencies/integration role:** Contract between per-format plugins and `pcm_plugin.c` generic engine; also exposes codec helper APIs used across plugin modules.
- **Risks:** Macro aliasing can obscure symbol origins during debugging; callback contracts (sizes/undo semantics) must be followed exactly.
- **Study notes:** Read this alongside `pcm_plugin.c` to understand required behavior of plugin `read/write/undo` implementations.

