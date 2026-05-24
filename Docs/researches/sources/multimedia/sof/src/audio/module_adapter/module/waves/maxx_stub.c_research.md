# Research: sources/multimedia/sof/src/audio/module_adapter/module/waves/maxx_stub.c

Source group: `group-025778-030574e70385`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/module_adapter/module/waves/maxx_stub.c`

**Purpose**
- Provides a stub implementation of the MaxxEffect API surface so the Waves module can link/build without real DSP effect code.

**Important symbols/config**
- Stubbed functions: `MaxxEffect_GetMessageMaxSize`, `MaxxEffect_Process`, `MaxxEffect_Reset`, `MaxxEffect_GetEffectSize`, `MaxxEffect_Initialize`, `MaxxEffect_Message`, `MaxxEffect_Revision_Get`.
- All functions return `0` (`MaxxStatus_t` success), with no state changes and no output population.

**Dependencies**
- Includes MaxxEffect headers from `sof/audio/MaxxEffect/...` for types and prototypes.
- No internal SOF module logic here; only symbol providers.

**Integration role**
- Used with stub builds (paired with `CONFIG_WAVES_CODEC_STUB` usage in `waves.c`) to satisfy linker/runtime interface expectations.
- Lets module adapter path execute while bypassing actual Waves processing behavior.

**Risks**
- Silent-success behavior can mask integration bugs: callers assume buffers/sizes/revision were produced when they were not.
- Uninitialized output pointers/lengths may remain unchanged if callers don’t preinitialize them.
- Test results from stub path can diverge significantly from production DSP behavior.

**Study notes**
- Treat this file as build/test scaffolding, not functional audio logic.
- When debugging runtime behavior, verify whether stub or real MaxxEffect backend is selected.

---

## `sources/multimedia/sof/src/audio/module_adapter/module/waves/waves.c`

**Purpose**
- Implements SOF module-adapter integration for Waves MaxxEffect: lifecycle (`init/prepare/process/reset`), config message handling, and stream format validation/conversion.

**Important symbols/config**
- Core state: `struct waves_codec_data` (effect handle, stream formats, temp buffers, config cache, request/response capacities, init flag).
- Limits/constants: `MAX_CONFIG_SIZE_BYTES=8192`, `NUM_IO_STREAMS=1`.
- Config param IDs: `PARAM_NOP`, `PARAM_MESSAGE`, `PARAM_REVISION`.
- Key conversion/validation helpers:
  - `sample_format_convert_to_bytes`
  - `format_convert_sof_to_me`
  - `layout_convert_sof_to_me`
  - `format_is_supported`, `layout_is_supported`, `rate_is_supported`
- Lifecycle:
  - `waves_codec_init` allocates state/effect/response buffer, queries max message sizes.
  - `waves_codec_prepare` validates stream compatibility, initializes effect, allocates work buffers, applies config.
  - `waves_codec_process` copies one full internal block, runs `MaxxEffect_Process`, copies produced output.
  - `waves_codec_reset` calls `MaxxEffect_Reset`, frees in/out buffers.
- Runtime config path:
  - `waves_codec_set_configuration` uses `module_set_configuration`, applies on final fragment when initialized.
  - `waves_effect_apply_config` parses packed `module_param` records and dispatches by `param->id`.
  - `waves_effect_save_config_blob_to_cache` + `waves_effect_apply_config_blob_from_cache` preserve/apply messages across lifecycle.

**Dependencies**
- SOF runtime/module adapter infrastructure (`processing_module`, `module_data`, IPC stream metadata, module config fragments).
- MaxxEffect external API (`Initialize/Process/Reset/Message/Revision/GetEffectSize/GetMessageMaxSize`).
- Logging/trace (`comp_dbg/info/err`, `dump_hex`, `CONFIG_TRACEV`).
- Build-time branching for dynamic LLEXT manifest vs static module declaration.

**Integration role**
- Bridge layer between SOF stream buffers and MaxxEffect’s stream/buffer ABI.
- Enforces a constrained operating mode before entering effect processing:
  - Same src/sink rate/channels/format/layout.
  - Stereo only.
  - Interleaved only.
  - Rates limited to 44.1k/48k.
  - PCM integer formats (float explicitly rejected by support check).

**Risks**
- `waves_codec_free` is empty; allocations from init path (`waves_codec`, `effect`, `response`, cached blob) are not explicitly released there.
- `waves_codec_reset` frees input/output buffers but does not null pointers; repeated reset paths could risk double-free depending on framework behavior.
- `waves_codec_process` does not verify output buffer capacity before `memcpy_s(..., produced, ...)`; assumes framework-provided buffer is large enough.
- Stub backend + this adapter can report success without meaningful processing.
- Type-safety nuance: conversion helpers return `-EINVAL` through enum-typed return values; relies on signed-compatible enum behavior.
- Effect processing assumes block-style full internal buffer; if upstream delivers smaller chunks frequently, module returns `-ENODATA` and may increase latency.

**Study notes**
- Good file for understanding SOF module-adapter lifecycle and config-fragment application timing.
- Review with `module_set_configuration` semantics to confirm when `md->state` reaches `MODULE_INITIALIZED`.
- For production hardening, inspect teardown ownership and buffer-size contracts at module adapter boundaries.

---

## `sources/multimedia/sof/src/audio/module_adapter/module/waves/waves.toml`

**Purpose**
- Declares module manifest/config entry for the Waves component in SOF topology/config generation.

**Important symbols/config**
- `[[module.entry]]`:
  - `name = "WAVES"`
  - `uuid = UUIDREG_STR_WAVES`
  - `instance_count = "4"`
  - `affinity_mask = "0x1"`
  - `module_type = "13"`
  - `auto_start = "0"`
  - `sched_caps = [1, 0x00008000]`
  - `load_type = LOAD_TYPE` (macro default `"0"` if undefined)
- Pin declaration (`pin = [...]`) includes two pins (dir 0 and 1) with wildcard-like values (`0xfeef`, `0xf`, etc.).
- `mod_cfg = [0, 0, 0, 0, 4096, 1000000, 128, 128, 0, 0, 0]`:
  - Comments indicate fields map to `PAR_*`, byte/CPS/IBS/OBS/flags/etc.
- `index = __COUNTER__`.

**Dependencies**
- Consumed by SOF build/topology tooling; depends on macro definitions like `UUIDREG_STR_WAVES`, `LOAD_TYPE`.

**Integration role**
- Registers runtime-instantiable Waves module metadata and scheduler/resource defaults consistent with adapter implementation expectations.

**Risks**
- String-encoded numeric fields can be error-prone if tooling expectations differ.
- Wildcard-ish pin values require consistent interpretation across topology compiler/runtime.
- `mod_cfg` values are opaque without cross-checking parser definitions; misalignment can cause runtime behavior mismatches.

**Study notes**
- Pair this with module manifest consumers and topology generation docs to decode `module_type`, `sched_caps`, and exact `mod_cfg` field semantics.
- Confirm that declared buffer/scheduling values align with `waves.c` internal period/buffer assumptions.

