# Research: sources/multimedia/alsa-lib/src/pcm/pcm_ladspa.c

Source group: `group-022901-2eec96c7e933`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-lib/src/pcm/pcm_ioplug.c`
- Purpose: Implements ALSA’s external I/O PCM plugin SDK (`ioplug`) so user-space “driver-like” plugins can expose PCM devices via callbacks.
- Important symbols/configuration: `ioplug_priv_t`; callback-driven state machine (`start/stop/pointer/transfer/...`); `snd_pcm_ioplug_ops` and `snd_pcm_ioplug_fast_ops`; hw-constraint APIs (`snd_pcm_ioplug_set_param_list/minmax`, `params_reset`); status reinit (`snd_pcm_ioplug_reinit_status`).
- Dependencies: `pcm_local.h`, `pcm_ioplug.h`, `pcm_ext_parm.h`, `pcm_generic.h`; heavy use of mmap pointer helpers and hw_params refinement helpers.
- Integration role: Bridges ALSA core PCM lifecycle to plugin callbacks, including hw/sw params negotiation, poll/mmap behavior, drain/pause/resume logic, and exported creation/deletion APIs.
- Risks: Callback reentrancy/deadlocks (some callbacks run under PCM lock), fragile state transitions around drain/XRUN, pointer wrap handling (`BOUNDARY_WA`), and plugin-provided poll/chmap correctness.
- Study notes: Mandatory callbacks are `start`, `stop`, `pointer`; version-gated features (`delay`, chmap ops) are conditionally enabled.

## `sources/multimedia/alsa-lib/src/pcm/pcm_ladspa.c`
- Purpose: PCM plugin that inserts a LADSPA effect chain between ALSA client and slave PCM.
- Important symbols/configuration: `snd_pcm_ladspa_t`, `snd_pcm_ladspa_plugin_t`, `snd_pcm_ladspa_instance_t`; policies `NONE` vs `DUPLICATE`; config parsers for `bindings`/`controls`; dynamic plugin discovery via label/id/path.
- Dependencies: `ladspa.h`, `dlopen/dlsym`, directory scanning (`dirent`), locale handling, math (`exp/log/sqrt`), ALSA plugin framework.
- Integration role: Forces float sample flow, builds playback/capture plugin lists, instantiates LADSPA handles per depth/channel policy, wires ports, then runs `desc->run()` during read/write area transfer.
- Risks: Complex dynamic memory graph (instances, buffers, bindings), plugin lookup fragility, policy auto-fallback behavior, and runtime dependency on external LADSPA .so correctness.
- Study notes: `duplicate` only remains active for 1-in/1-out audio-port plugins; otherwise it silently degrades to `none`.

## `sources/multimedia/alsa-lib/src/pcm/pcm_lfloat.c`
- Purpose: Converts linear integer PCM to/from linear float PCM formats.
- Important symbols/configuration: `snd_pcm_lfloat_t`; index helpers `snd_pcm_lfloat_get_s32_index`/`put_s32_index`; conversion functions using `plugin_ops.h` label tables; GCC-compat `BUGGY_GCC` fallback.
- Dependencies: `pcm_plugin.h`, `plugin_ops.h`, `pcm_linear` index helpers, endian utilities.
- Integration role: Negotiates opposite-side format family (linear vs float), selects conversion direction at `hw_params`, and performs per-frame area conversion in read/write hooks.
- Risks: Computed-goto/macro-heavy conversion path is hard to audit; accuracy/clipping behavior is implicit in macro ops; plugin disabled on old GCC.
- Study notes: Runtime picks one function pointer (`func`) plus precomputed indices for fast transfer.

## `sources/multimedia/alsa-lib/src/pcm/pcm_linear.c`
- Purpose: Converts between linear integer PCM formats (width/sign/endian variants).
- Important symbols/configuration: `snd_pcm_linear_t`; index builders (`convert_index`, `get_index`, `put_index`); two conversion modes (`convert` vs `getput`) for normal vs packed/20-bit cases.
- Dependencies: `plugin_ops.h`, ALSA plugin base, endian helpers.
- Integration role: Standard format-adapter plugin between client and slave PCM, constraining both ends then transforming frames during area transfers.
- Risks: Packed 24-bit and 20-bit handling is subtle; index math errors would corrupt audio; no explicit dithering/saturation policy in this layer.
- Study notes: `use_getput` is enabled for 24-physical-width or 20-bit formats to route through 32-bit intermediate logic.

## `sources/multimedia/alsa-lib/src/pcm/pcm_local.h`
- Purpose: Core internal PCM header defining data structures, ops tables, inline math/availability helpers, lock behavior, and internal APIs.
- Important symbols/configuration: `struct _snd_pcm`; `snd_pcm_ops_t`/`snd_pcm_fast_ops_t`; mmap pointer helpers; hw/sw param internal APIs; access/format bitmask macros; timestamp helper `gettimestamp`.
- Dependencies: `local.h`, interval/mask internals, pthread/time headers, config macros.
- Integration role: Shared contract for all PCM core code and plugins (lifecycle, callbacks, pointer/boundary arithmetic, locking policy, hw-refine pipeline).
- Risks: Internal ABI coupling is high; subtle boundary and lock semantics can break plugins; many inline helpers assume initialized pointers/setup state.
- Study notes: Distinguishes forced locks (`__snd_pcm_lock`) from conditional plugin locks (`snd_pcm_lock`) via `need_lock` and `lock_enabled`.

## `sources/multimedia/alsa-lib/src/pcm/pcm_meter.c`
- Purpose: Meter PCM plugin plus scope framework for waveform/analysis consumers.
- Important symbols/configuration: `snd_pcm_meter_t`, `snd_pcm_scope_t`, meter worker thread, scope ops lifecycle (`enable/start/update/reset/...`), optional dynamic scope loading, `s16` pseudo-scope converter.
- Dependencies: pthreads/condvars, `dlfcn`, conversion helpers (linear/alaw/mulaw/adpcm), generic PCM plugin API.
- Integration role: Wraps slave PCM, captures a rolling copy of samples, tracks logical “now”, and periodically drives attached scopes at configured frequency.
- Risks: Thread/atomic/mutex interplay is non-trivial; reset/running transitions can race; memory footprint grows with 1s+ ring and per-scope conversion buffers.
- Study notes: Playback path copies on commit; capture path updates on `avail_update`; scope modules can be configured via `pcm_scope_type`.

## `sources/multimedia/alsa-lib/src/pcm/pcm_misc.c`
- Purpose: Misc PCM utilities for format traits, sizing, silence patterns, linear-format composition, and control-ID parsing.
- Important symbols/configuration: `snd_pcm_format_*` family (`signed`, `float`, `width`, `physical_width`, `size`, `silence_*`), `snd_pcm_build_linear_format`, deprecated `snd_pcm_parse_control_id`.
- Dependencies: format enums, endian/bswap helpers, ALSA config/control APIs.
- Integration role: Foundational helper layer reused by conversion plugins and control-config consumers.
- Risks: Large format switch tables must stay in sync with enum evolution; endian-specific silence constants are error-prone; strict parser rejects unknown fields.
- Study notes: Explicit special-casing for DSD and packed-width formats (3-byte 24/20/18, 4-bit ADPCM).

## `sources/multimedia/alsa-lib/src/pcm/pcm_mmap.c`
- Purpose: Generic mmap plumbing for PCM buffers and mmap-backed read/write transfer helpers.
- Important symbols/configuration: pointer adjustors (`snd_pcm_mmap_appl/hw_{forward,backward}`), mmap transfer adapters (`snd_pcm_mmap_{writei,writen,readi,readn}`), mapper lifecycle (`snd_pcm_mmap`/`snd_pcm_munmap`), channel layout helper `snd_pcm_channel_info_shm`.
- Dependencies: `mmap`, optional SysV SHM, poll, ALSA area-copy and lock helpers.
- Integration role: Central shared implementation that maps channel areas, handles interleaved/noninterleaved access, and bridges mmap buffers to plugin read/write callbacks.
- Risks: Resource lifecycle is complex (shared mappings, SHM ownership, aliasing channels); deadlock avoidance depends on correct unlock/relock around callbacks; partial-failure cleanup paths are delicate.
- Study notes: `mmap_shadow` skips local mapping and relies on underlying slave mappings; access mode determines first/step layout.

