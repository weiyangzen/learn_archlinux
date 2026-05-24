# Research: sources/gaming/wine/libs/mpg123/src/libmpg123/dither_impl.h

Source group: `group-020172-ee92d8f36b9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/mpg123/src/libmpg123/costabs.h`
- **Purpose:** Defines cosine coefficient tables used by MPEG synthesis DCT stages.
- **Important symbols/config:** `cos64/cos32/cos16/cos8/cos4`; compile-time branches `RUNTIME_TABLES`, `REAL_IS_FLOAT`, `REAL_IS_FIXED`; `ALIGNED(16)` for SIMD-friendly layout.
- **Dependencies:** Uses `real` typedef and alignment macros from internal headers; consumed through `INT123_pnts` indirection in decode code.
- **Integration role:** Supplies core constants for `INT123_dct64` and related synth paths.
- **Risks:** Float vs fixed tables must stay numerically consistent with scaling macros; runtime-generated vs static table mismatch would break decode quality.
- **Study notes:** Trace where `INT123_pnts` is initialized (`INT123_init_costabs`) and how each stage index maps to `cos*` tables.

## FILE: `sources/gaming/wine/libs/mpg123/src/libmpg123/dct64.c`
- **Purpose:** Plain-C 64-point DCT used in subband synthesis.
- **Important symbols/config:** `INT123_dct64()`, local `bufs[64]`, `REAL_MUL`, `REAL_SCALE_DCT64`, and `INT123_pnts[n]` table pointers.
- **Dependencies:** Requires decode tables from `costabs`; depends on `real` math and scaling macros from `mpg123lib_intern.h`.
- **Integration role:** Feeds synth output blocks (`out0`, `out1`) for layer decode output generation.
- **Risks:** Heavy pointer arithmetic and fixed output strides (`0x10*k`) assume caller-provided buffer layout/size; no bounds checks.
- **Study notes:** Read in three passes: butterfly decomposition, cumulative post-additions, final reordered/scaled output mapping.

## FILE: `sources/gaming/wine/libs/mpg123/src/libmpg123/decode.h`
- **Purpose:** Central decode/synthesis interface header and feature-matrix declarations.
- **Important symbols/config:** Output class constants (`OUT_*`, `OUT_FORMATS`), resample limits (`NTOM_MAX`), large set of `INT123_synth_*` and `INT123_dct64*` prototypes, runtime init hooks.
- **Dependencies:** Tied to `optimize.h`, build flags (`NO_16BIT`, `NO_8BIT`, `NO_DOWNSAMPLE`, `NO_NTOM`, `RUNTIME_TABLES`, etc.), and `mpg123_handle`.
- **Integration role:** Contract between decoder core, CPU-optimized synth implementations, and runtime function-selection code.
- **Risks:** Compile-time feature combinations can expose declarations with no implementation if build wiring is wrong.
- **Study notes:** Use this as the map of all possible synth backends; then verify actual selection flow in synth/control code.

## FILE: `sources/gaming/wine/libs/mpg123/src/libmpg123/dither.c`
- **Purpose:** Build-wrapper translation unit for dithering implementation.
- **Important symbols/config:** Only includes `dither_impl.h`.
- **Dependencies:** Depends entirely on implementation header content.
- **Integration role:** Ensures dither code is compiled in one TU for both libtool and non-libtool setups.
- **Risks:** Header-implementation pattern can cause duplicate symbol issues if included elsewhere incorrectly.
- **Study notes:** Real logic is in `dither_impl.h`; treat this file as a build artifact shim.

## FILE: `sources/gaming/wine/libs/mpg123/src/libmpg123/dither.h`
- **Purpose:** Public/internal interface for dithering noise generation.
- **Important symbols/config:** `DITHERSIZE`, `enum mpg123_noise_type`, `mpg123_noise()`, `INT123_dither_table_init()`.
- **Dependencies:** Needs `size_t` and shared build headers via includers.
- **Integration role:** Used by frame init/dither paths to allocate and fill reusable noise tables.
- **Risks:** Fixed table size and noise type semantics must match consumers’ expectations.
- **Study notes:** Check where `OPT_DITHER` gates usage to understand runtime cost and call frequency.

## FILE: `sources/gaming/wine/libs/mpg123/src/libmpg123/dither_impl.h`
- **Purpose:** Implements white/TPDF/highpass-TPDF noise generation and dither table init.
- **Important symbols/config:** `rand_xorshift32()`, `white_noise()`, `tpdf_noise()`, `highpass_tpdf_noise()`, `init_seed`, `LAP`, `IEEE_FLOAT` branch.
- **Dependencies:** `config.h`, `compat.h`, `dither.h`; relies on float behavior and hardcoded IIR coefficients.
- **Integration role:** Provides deterministic dither/noise-shaping source for sample conversion paths.
- **Risks:** Fixed seed means deterministic/repeating noise; high-pass filter tuned for 44.1kHz may not be ideal at other rates.
- **Study notes:** Verify where `mpg123_noise()` vs `INT123_dither_table_init()` is used; they differ in selectable vs fixed profile.

## FILE: `sources/gaming/wine/libs/mpg123/src/libmpg123/equalizer.c`
- **Purpose:** Applies per-band equalizer gains.
- **Important symbols/config:** `INT123_do_equalizer(real *bandPtr, int channel, real equalizer[2][32])`.
- **Dependencies:** `REAL_MUL` macro and internal `real` type.
- **Integration role:** Post-processing on 32 subband values during decode.
- **Risks:** Assumes valid `channel` index and exactly 32-band layout.
- **Study notes:** Minimal logic; correctness mostly depends on caller’s EQ table maintenance.

## FILE: `sources/gaming/wine/libs/mpg123/src/libmpg123/format.c`
- **Purpose:** Negotiates output format and performs postprocessing conversions/endian fixes.
- **Important symbols/config:** `my_rates`, `my_encodings`, encoding range slices, `good_encodings`, `INT123_frame_output_format()`, `INT123_postprocess_buffer()`, conversion helpers.
- **Dependencies:** `mpg123lib_intern.h`, sample macros from `sample.h`, build flags (`NO_*`, `NO_SYNTH32`, `NO_NTOM`), output buffer structs.
- **Integration role:** Bridges decoder-native synth output and user-requested final encoding/rate/channels.
- **Risks:** Many flag combinations; fallback logic is complex and easy to regress; conversion assumes sufficient buffer size and whole-sample alignment.
- **Study notes:** Follow decision order in `INT123_frame_output_format()` (rate → channels → encoding → fallback) before auditing corner cases.

## FILE: `sources/gaming/wine/libs/mpg123/src/libmpg123/frame.c`
- **Purpose:** Lifecycle and state management for `mpg123_handle`, buffers, seek/index/gapless state, and volume/RVA application.
- **Important symbols/config:** `INT123_frame_init*`, `INT123_frame_buffers*`, `INT123_frame_reset/exit`, `INT123_frame_index_find`, `INT123_do_rva`, alignment helpers, many `#ifdef` feature paths.
- **Dependencies:** CPU flag detection, ID3/ICY modules, index module, synth setup, reader interface.
- **Integration role:** Central orchestrator connecting parser, decoder, buffers, metadata, and output policy.
- **Risks:** Very stateful; subtle coupling between reset/init paths and feature flags; manual memory/alignment handling requires careful invariants.
- **Study notes:** Map transitions: init → buffer alloc → decode loop → seek/reset → exit; verify which fields are “fixed reset” vs fully reallocated.

## FILE: `sources/gaming/wine/libs/mpg123/src/libmpg123/frame.h`
- **Purpose:** Defines core structs/types for decoder runtime state.
- **Important symbols/config:** `mpg123_handle_struct`, `mpg123_pars_struct`, `audioformat`, `outbuffer`, frame state flags, function prototypes.
- **Dependencies:** Includes most internal headers (`optimize.h`, `reader.h`, `id3.h`, `icy.h`, etc.) and many build-feature guards.
- **Integration role:** Shared ABI/internal contract across nearly all decode modules.
- **Risks:** Large monolithic struct increases coupling; field misuse across feature guards can cause hard-to-find bugs.
- **Study notes:** Use as canonical field map when tracing any decoder behavior in `.c` files.

## FILE: `sources/gaming/wine/libs/mpg123/src/libmpg123/gapless.h`
- **Purpose:** Inline gapless sample index transforms and decoded-buffer trimming.
- **Important symbols/config:** `sample_adjust`, `sample_unadjust`, `frame_buffercheck`, macros `SAMPLE_ADJUST`, `FRAME_BUFFERCHECK`.
- **Dependencies:** `mpg123_handle` fields (`begin_os`, `end_os`, `fullend_os`, frame counters, buffer state), `INT123_samples_to_bytes`.
- **Integration role:** Ensures external sample timeline hides encoder delay/padding while internal decode still processes full frames.
- **Risks:** Off-by-one and seek-interaction edge cases; behavior disabled when frame position not accurate.
- **Study notes:** Pay attention to first-frame and last-frame cut ordering; it intentionally cuts end first then beginning.

## FILE: `sources/gaming/wine/libs/mpg123/src/libmpg123/getbits.h`
- **Purpose:** Inlined bitstream read helpers for hot decode paths.
- **Important symbols/config:** `getbits()`, macros `getbits_fast`, `skipbits`, `get1bit`, `backbits`, `getbyte`.
- **Dependencies:** Relies on `mpg123_handle` bitstream fields (`wordpointer`, `bitindex`, `bits_avail`) and debug macros.
- **Integration role:** Fundamental primitive for Huffman/scalefactor extraction in layer decoders.
- **Risks:** Macro-heavy side effects and pointer math are fragile; callers must maintain bit reservoir invariants.
- **Study notes:** Different helpers trade safety vs speed; `getbits()` has explicit underflow check while “fast” macros assume valid context.

## FILE: `sources/gaming/wine/libs/mpg123/src/libmpg123/getcpuflags.h`
- **Purpose:** CPU feature flag definitions and runtime-detection wrapper/macros.
- **Important symbols/config:** `struct cpuflags`, `INT123_getcpuflags()`, feature masks (`FLAG_SSE3`, `FLAG_AVX`, etc.), capability macros `cpu_*`.
- **Dependencies:** `config.h`, compile flags (`OPT_X86`, `OPT_MULTI`, `OPT_NEON*`).
- **Integration role:** Enables runtime selection of optimized synth/DCT backends.
- **Risks:** Architecture-conditional fake macros return “true” in non-multi builds; misuse can mask real capability assumptions.
- **Study notes:** Distinguish true runtime detection path (`OPT_CPU_FLAGS`) from compile-time forced path.

## FILE: `sources/gaming/wine/libs/mpg123/src/libmpg123/huffman.h`
- **Purpose:** Stores static Huffman decode trees/tables for MPEG Layer III.
- **Important symbols/config:** many `tab*` arrays, `struct newhuff`, `ht[]` main table mappings, `htc[]` count1 tables.
- **Dependencies:** Consumed by Layer III Huffman decode logic (not shown here).
- **Integration role:** Data backbone for bitstream symbol decoding performance.
- **Risks:** Hardcoded compressed-tree encoding is hard to audit manually; accidental edits are high risk for silent decode corruption.
- **Study notes:** Understand table format semantics (negative branch offsets vs leaf values) before touching decoder code.

## FILE: `sources/gaming/wine/libs/mpg123/src/libmpg123/icy.c`
- **Purpose:** Minimal lifecycle helpers for ICY metadata state.
- **Important symbols/config:** `INT123_init_icy`, `INT123_clear_icy`, `INT123_reset_icy`.
- **Dependencies:** `icy.h`, heap allocation (`free`).
- **Integration role:** Keeps ICY metadata memory ownership clean across stream resets.
- **Risks:** Simple but duplicated init calls in reset path; correctness depends on consistent use by callers.
- **Study notes:** Confirm all metadata update paths call `clear/reset` before replacing `icy->data`.

## FILE: `sources/gaming/wine/libs/mpg123/src/libmpg123/icy.h`
- **Purpose:** ICY metadata struct/API declarations with no-op stubs when disabled.
- **Important symbols/config:** `struct icy_meta { data, interval, next }`, `NO_ICY` macro substitution.
- **Dependencies:** `compat.h`, `mpg123.h`.
- **Integration role:** Isolates optional SHOUTcast metadata support from core decode.
- **Risks:** `NO_ICY` macro stubs can hide accidental calls expecting side effects.
- **Study notes:** Track `interval/next` updates in reader/stream code to understand metadata injection timing.

## FILE: `sources/gaming/wine/libs/mpg123/src/libmpg123/icy2utf8.c`
- **Purpose:** Converts ICY metadata text from CP-1252 to UTF-8, with UTF-8 passthrough detection.
- **Important symbols/config:** mapping tables `cp1252_utf8`, `tblofs`; validators `is_utf8`; converter `INT123_icy2utf8(const char*, int)`.
- **Dependencies:** `config.h`, `compat.h`, libc string/memory functions.
- **Integration role:** Normalizes stream metadata text for user-facing APIs.
- **Risks:** UTF-8 validator is heuristic and may accept/reject edge cases; manual table logic is maintenance-heavy.
- **Study notes:** `force` flag bypasses UTF-8 detection; useful when metadata source is known broken.

## FILE: `sources/gaming/wine/libs/mpg123/src/libmpg123/icy2utf8.h`
- **Purpose:** Declaration gate for ICY-to-UTF8 conversion.
- **Important symbols/config:** `INT123_icy2utf8()` behind `#ifndef NO_ICY`.
- **Dependencies:** Compile-time ICY feature flag.
- **Integration role:** Keeps conversion symbol out when ICY support is disabled.
- **Risks:** None significant beyond feature-flag consistency.
- **Study notes:** Check caller code for null-handling when conversion alloc fails.

## FILE: `sources/gaming/wine/libs/mpg123/src/libmpg123/id3.c`
- **Purpose:** Parses ID3v2 tags (subset of v2.2/2.3/2.4), stores metadata lists, handles replay gain and pictures, and converts text encodings to UTF-8.
- **Important symbols/config:** `INT123_parse_new_id3`, `INT123_id3_to_utf8`, list management (`add_id3_text`, `add_id3_picture`), frame handlers (`process_text/comment/extra/picture`), encoding converters.
- **Dependencies:** `mpg123lib_intern.h`, `id3.h`, debug/logging, reader callbacks, many feature flags (`NO_ID3V2`, `MPG123_*` options).
- **Integration role:** Metadata ingestion path tied into frame reading; populates `fr->id3v2`, RVA values, and optional raw tag storage.
- **Risks:** Complex manual parsing with many pointer/length mutations; malformed tags are numerous edge cases; update-tag semantics are intentionally partial.
- **Study notes:** Separate concerns when studying: tag transport/storage, frame iteration, per-frame payload decode, and list overwrite/merge behavior.

## FILE: `sources/gaming/wine/libs/mpg123/src/libmpg123/id3.h`
- **Purpose:** ID3 parser/converter interface and feature-disable shims.
- **Important symbols/config:** init/reset/link prototypes, `INT123_parse_new_id3`, `INT123_id3_to_utf8`, `NO_ID3V2` no-op macro replacements.
- **Dependencies:** Includes `frame.h` for handle types.
- **Integration role:** Public internal entry points used by frame/parser pipeline.
- **Risks:** Macro no-op mode can hide missing metadata initialization assumptions in callers.
- **Study notes:** Confirm call sites tolerate ID3-disabled builds identically.

## FILE: `sources/gaming/wine/libs/mpg123/src/libmpg123/index.c`
- **Purpose:** Implements adaptive frame-index storage for accurate seeks with bounded memory.
- **Important symbols/config:** `INT123_fi_init/exit/resize/add/set/reset`, internal `fi_shrink`, `fi_next`.
- **Dependencies:** `index.h`, debug macros, `INT123_safe_realloc`.
- **Integration role:** Maintains frame-number → byte-offset checkpoints used by seek routines in `frame.c`.
- **Risks:** Shrink/grow logic changes index resolution dynamically; off-by-one errors would impact seek precision.
- **Study notes:** `fi->step` is the key invariant; after any resize/shrink, recompute expected `next`.

## FILE: `sources/gaming/wine/libs/mpg123/src/libmpg123/index.h`
- **Purpose:** Declares frame index data structure and APIs.
- **Important symbols/config:** `struct frame_index` fields (`data`, `step`, `next`, `size`, `fill`, `grow_size`), `FI_NEXT` macro.
- **Dependencies:** `config.h`, `compat.h`.
- **Integration role:** Shared contract for parsing/seek code to append and query index points.
- **Risks:** `FI_NEXT` macro assumes strict frame-number progression logic in caller.
- **Study notes:** Understand memory policy: fixed-size compaction vs growth via `grow_size` directly affects seek behavior over long streams.

