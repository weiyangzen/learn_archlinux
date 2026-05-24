# Research: sources/multimedia/alsa-lib/src/pcm/pcm.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/alsa-lib/src/pcm/pcm.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/alsa-lib/src/pcm/pcm.c/chunk-20064c975e13-00001-of-00002_research.md` |
| 2 | 262144-288401 | `Docs/researches/chunks/sources/multimedia/alsa-lib/src/pcm/pcm.c/chunk-20064c975e13-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-20064c975e13-00001-of-00002`

## CHUNK: `sources/multimedia/alsa-lib/src/pcm/pcm.c` (bytes 0–262144, part 1/2)

### Purpose
Core ALSA PCM front-end implementation: public API surface, state/parameter validation, stream control, transfer helpers, plugin/device open path, and utility conversions/dumps. This file is effectively the central dispatcher between user-facing `snd_pcm_*` APIs and backend plugin `ops`/`fast_ops`.

### Important Symbols / Configuration
- State/error gating:
  - `pcm_state_to_error()`, `bad_pcm_state()`
  - state bit macros: `P_STATE(...)`, `P_STATE_RUNNABLE`
- Lifecycle and mode:
  - `snd_pcm_open*`, `snd_pcm_close`, `snd_pcm_nonblock`, `snd_pcm_async`
- Param control:
  - `snd_pcm_hw_params*`, `snd_pcm_sw_params*`, `snd_pcm_hw_free`
  - many “get/set/test/near/min/max/first/last” wrappers for HW params
- Runtime/control:
  - `snd_pcm_prepare/start/drop/drain/pause/resume/reset`
  - `snd_pcm_wait`, `snd_pcm_wait_nocheck`, `snd_pcm_avail*`, `snd_pcm_delay`
- I/O paths:
  - RW: `snd_pcm_writei/writen/readi/readn`
  - MMAP: `snd_pcm_mmap_begin/commit`, `__snd_pcm_mmap_begin_generic`
  - area helpers: `snd_pcm_area_copy/silence`, `snd_pcm_areas_copy/_wrap`
- Poll/event integration:
  - `snd_pcm_poll_descriptors*`, revents “demangling”
- Plugin/config loading:
  - `snd_pcm_open_conf`, `build_in_pcms[]`, dynamic open symbol resolution via `snd_dlobj_cache_get`
- Thread-safety knobs:
  - compile-time `THREAD_SAFE_API`, runtime env `LIBASOUND_THREAD_SAFE`
- Compatibility/deprecation:
  - symbol-versioning macros, deprecated tick/start/xrun APIs, old wrapper symbols

### Dependencies
- Internal ALSA core: `pcm_local.h` (`snd_pcm_t`, ops tables, locks, rb pointers)
- Config system: `snd_config_*`, `snd_config_search_definition`
- Dynamic module loader cache: `snd_dlobj_cache_get/put`
- Async subsystem: `snd_async_*`
- OS/syscalls: `poll`, `mmap`, signals, errno, pthread mutexes (when enabled)

### Integration Role
- Acts as the glue layer:
  - Validates state/mode/params
  - Applies consistent locking policy
  - Delegates actual hardware/plugin behavior through `ops` / `fast_ops`
  - Exposes stable ABI including legacy compatibility symbols
- Connects high-level PCM names/configuration to concrete plugin modules (`hw`, `plug`, `dmix`, etc.).

### Risks / Sharp Edges
- Locking complexity:
  - Explicit comments about disabled lock in `snd_pcm_nonblock()` due potential signal-handler deadlock.
  - Async mode can disable lock behavior; MT + async interactions are sensitive.
- State-machine misuse:
  - many APIs require `pcm->setup`; wrong state returns `-EIO`, `-EBADFD`, `-EPIPE`, `-ESTRPIPE`.
- Config-driven module loading:
  - behavior depends on config correctness (`type`, `open`, `lib`); failures surface as runtime open errors.
- API surface bloat/legacy:
  - extensive deprecated wrappers and versioned symbols increase maintenance and audit complexity.
- Low-level memory ops:
  - area copy/silence paths use width/step arithmetic and alignment assumptions; format/step mismatches can cause subtle bugs.

### Study Notes
- Follow call chains from public API to internals: `snd_pcm_* -> __snd_pcm_* / _snd_pcm_* -> ops/fast_ops`.
- Track pointer model (`hw.ptr`, `appl.ptr`, `boundary`) and how `avail/delay/hwsync` interact.
- Pay attention to nonblocking + no-period-wakeup constraints (`snd_pcm_hw_params_set_period_wakeup`).
- This chunk ends mid-compatibility macro expansion; remaining legacy symbol section likely continues in chunk 2.

### Chunk 2: `chunk-20064c975e13-00002-of-00002`

### `sources/multimedia/alsa-lib/src/pcm/pcm.c` (chunk `chunk-20064c975e13-00002-of-00002`)

**Purpose (this chunk)**
- Implements late-file PCM utility/API surface focused on:
  - Legacy ABI compatibility shims for old `hw_params`/`sw_params` symbols.
  - Channel map query/get/set, string conversion, formatting, and config parsing helpers.
  - High-level runtime recovery (`snd_pcm_recover`) for common stream errors.
  - Convenience setup/readback helpers (`snd_pcm_set_params`, `snd_pcm_get_params`).

**Important symbols and configuration**
- Legacy wrappers/macros:
  - `__OLD_SET_FL`, `__OLD_SET_FL1`, `__OLD_GET_SW`, `OBSOLETE1(...)`.
  - These bridge old ALSA 0.9-era API symbol names/behaviors to current internals.
- Channel-map APIs:
  - Public: `snd_pcm_query_chmaps`, `snd_pcm_free_chmaps`, `snd_pcm_get_chmap`, `snd_pcm_set_chmap`.
  - Name lookup: `snd_pcm_chmap_type_name`, `snd_pcm_chmap_name`, `snd_pcm_chmap_long_name`.
  - String/parse: `snd_pcm_chmap_print`, `snd_pcm_chmap_from_string`, `snd_pcm_chmap_parse_string`.
  - Internal helpers: `_snd_pcm_make_single_query_chmaps`, `_snd_pcm_copy_chmap`, `_snd_pcm_copy_chmap_query`, `_snd_pcm_choose_fixed_chmap`, `_snd_pcm_parse_config_chmaps`.
- Error recovery:
  - `snd_pcm_recover` handles `-EINTR`, `-EPIPE`, `-ESTRPIPE`; uses `snd_pcm_prepare`, `snd_pcm_resume`, `poll`.
- Setup helpers:
  - `snd_pcm_set_params` applies common hw/sw params sequence: access/format/channels/rate/latency/buffer/period/start threshold/avail_min.
  - `snd_pcm_get_params` reads current buffer and period sizes.

**Dependencies**
- PCM ops vtable hooks: `pcm->ops->query_chmaps`, `get_chmap`, `set_chmap`.
- ALSA config APIs: `snd_config_*` iteration/getters for config-defined channel maps.
- ALSA hw/sw param internals via `INTERNAL(...)` wrappers.
- libc/system: `malloc/calloc/free/memcpy/memcmp`, `snprintf`, `strtoul`, ctype funcs, `poll`, errno constants.

**Integration role**
- Serves as an adapter layer between plugin/device-specific PCM implementations (`ops`) and stable user-facing ALSA API.
- Centralizes “safe default” flows used by applications that want one-call setup/recovery instead of manual parameter negotiation.

**Risks / edge cases**
- `snd_pcm_set_chmap` silently no-ops on equal map; equality relies on exact channel count/position match only.
- `snd_pcm_chmap_print` can return `-ENOMEM` on truncation; callers must treat that as formatting buffer-too-small.
- `snd_pcm_chmap_parse_string` accepts bounded `tmp_map[64]`; >64 channels fail with `NULL`.
- `str_to_chmap`/parse behavior depends on tokenization heuristics (`isalnum`, optional `[INV]`), so malformed separators can fail hard.
- `snd_pcm_set_params` is strict on exact sample rate match (`rrate != rate` => `-EINVAL`), which may reject usable near rates.
- Recovery loop for suspend (`-ESTRPIPE`) blocks in 1s poll intervals until resume succeeds or fallback prepare path runs.

**Study notes**
- This chunk is API-heavy and macro-driven; understanding symbol-versioning macros is key for ABI maintenance.
- Channel-map support is both runtime (`ops`) and config-driven (`_snd_pcm_parse_config_chmaps`), indicating dual source of topology metadata.
- `snd_pcm_set_params` shows ALSA’s practical negotiation strategy: try buffer-time path first, then fallback to period-time/buffer-size path.
