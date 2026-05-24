# Research: sources/gaming/wine/libs/mpg123/src/libmpg123/synth_real.c

Source group: `group-020174-fdf556d38cae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/mpg123/src/libmpg123/newhuffman.h`
- **Purpose:** Defines precomputed Huffman decode lookup tables (radix-4 style) used by MP3 entropy decoding.
- **Important symbols/config:** `struct newhuff`, large `tab*_` arrays, `ht[]` main Huffman table map (incl. `linbits` for tables 16/24 variants), `htc[]` for count1 tables.
- **Dependencies:** Consumed by Layer III Huffman decode logic (not in this file); pure data header.
- **Integration role:** Performance-critical constant data; maps MPEG Huffman table numbers to decoder tables and linbit behavior.
- **Risks:** Opaque encoding of table entries and negative branch offsets is hard to validate/modify; small corruption here can silently break decoding.
- **Study notes:** Treat as generated/authoritative data; when debugging decode mismatches, verify table index selection and linbits before touching table contents.

## `sources/gaming/wine/libs/mpg123/src/libmpg123/ntom.c`
- **Purpose:** Implements N-to-M sample rate conversion bookkeeping (frame/sample count mapping and per-frame output estimation).
- **Important symbols/config:** `SAFE_NTOM`, `INT123_synth_ntom_set_step`, `INT123_ntom_val`, `INT123_ntom_frmouts`, `INT123_ntom_ins2outs`, `INT123_ntom_frameoff`; uses `NTOM_MUL`, `NTOM_MAX`, `NTOM_MAX_FREQ`.
- **Dependencies:** `mpg123_handle` fields (`spf`, `af.rate`, `ntom_step`, `INT123_ntom_val[]`, `num`) and frame frequency from `INT123_frame_freq()`.
- **Integration role:** Keeps resampling output stable across decode and seek paths by deterministic fixed-point phase tracking.
- **Risks:** `SAFE_NTOM` loops are overflow-safe but can be expensive for huge frame offsets; non-safe path has multiplication overflow risk on narrow `int64_t`.
- **Study notes:** For seek drift bugs, inspect `INT123_ntom_set_ntom()` and consistency between `frame -> outsamples` and reverse mapping (`frameoff`).

## `sources/gaming/wine/libs/mpg123/src/libmpg123/optimize.c`
- **Purpose:** Runtime decoder/synth optimization selection (CPU feature-based and user-selected), plus synth function table binding.
- **Important symbols/config:** `synth_base`, `INT123_set_synth_functions`, `INT123_frame_cpu_opt`, `find_dectype`, `INT123_decclass`, `mpg123_decoders`, `mpg123_supported_decoders`.
- **Dependencies:** `optimize.h` enums/names/macros, CPU flag helpers (`getcpuflags.h`), many arch-specific synth symbols, build flags (`OPT_*`, `NO_*`).
- **Integration role:** Central dispatch layer linking output format/resample mode + CPU capabilities to actual synthesis implementations and decode table initializers.
- **Risks:** Heavy preprocessor branching can create build-specific dead paths; decoder detection relies on pointer identity; fallback behavior is complex.
- **Study notes:** Read with `optimize.h` side-by-side; test matrix should include different `dec_enc`, `down_sample`, mono/stereo, and forced decoder strings.

## `sources/gaming/wine/libs/mpg123/src/libmpg123/optimize.h`
- **Purpose:** Declares decoder optimization enums/interfaces and compile-time policy for allowed optimization combinations.
- **Important symbols/config:** `enum optdec`, `enum optcla`, decoder name table (`decname[]` under `I_AM_OPTIMIZE`), `defopt`, many `OPT_*` implication macros.
- **Dependencies:** Build configuration macros (`OPT_*`, `NO_*`, `REAL_IS_FIXED`, etc.) and internal decoder function declarations elsewhere.
- **Integration role:** Compile-time contract shaping both runtime selection behavior and available decoder list exposure.
- **Risks:** Preprocessor complexity is high; typo-like macro check `defined_OPT_ALTIVEC` in safety guard looks suspicious and may weaken intended validation.
- **Study notes:** Treat as policy header; validate produced defines in generated build config for each platform target.

## `sources/gaming/wine/libs/mpg123/src/libmpg123/parse.c`
- **Purpose:** Core frame/header parsing, sync/re-sync, metadata tag handling (ID3/Xing/LAME/APE), and frame progression state updates.
- **Important symbols/config:** `INT123_read_frame`, `decode_header`, `apply_header`, `check_lame_tag`, `do_readahead`, `skip_junk`, `wetwork`, `INT123_set_pointer`; bitrate/freq tables.
- **Dependencies:** Reader interface (`fr->rd`), header bit macros (`mpeghead.h`), bitreader (`getbits.h`), many state flags and handle fields.
- **Integration role:** Main ingest pipeline from byte stream to decoded frame metadata/body, including robustness against malformed streams.
- **Risks:** Very stateful control flow (`goto` paths, retry/resync loops); feeder/backtracking interplay can regress easily; tag parsing offsets are brittle.
- **Study notes:** For parser issues, trace transitions among `PARSE_*` codes and header/body state coupling (`nhdr` then `apply_header`).

## `sources/gaming/wine/libs/mpg123/src/libmpg123/parse.h`
- **Purpose:** Public internal declarations for parser/frame utility functions.
- **Important symbols/config:** `INT123_read_frame*`, `INT123_frame_bitrate/freq`, `INT123_set_pointer`, `INT123_compute_bpf`.
- **Dependencies:** `frame.h` for `mpg123_handle`.
- **Integration role:** Interface boundary used by decode/control modules.
- **Risks:** Declares `INT123_read_frame_recover()` as “dead?” comment; possible stale API surface.
- **Study notes:** Cross-check declarations against actual definitions to identify legacy or orphaned entry points.

## `sources/gaming/wine/libs/mpg123/src/libmpg123/reader.h`
- **Purpose:** Defines reader abstraction, reader state, feeder bufferchain structures, and reader mode flags.
- **Important symbols/config:** `struct reader`, `struct reader_data`, `struct bufferchain`, `READER_*` flags/types, feeder API declarations.
- **Dependencies:** Internal handle/types (`MPG123_H_INTERN`), optional feeder support (`NO_FEEDER`).
- **Integration role:** Unifies file/stream/feed input behavior behind function pointers consumed by parser.
- **Risks:** Multiple reader modes with mixed seek semantics; macro constants are duplicated in `readers.c` (potential drift risk).
- **Study notes:** Key to understanding parser behavior is mapping `fr->rd` method contracts (`head_read`, `skip_bytes`, `back_bytes`, `forget`).

## `sources/gaming/wine/libs/mpg123/src/libmpg123/readers.c`
- **Purpose:** Implements concrete reader backends (plain stream, ICY stream, feeder, buffered variants) and bufferchain memory logic.
- **Important symbols/config:** `fdread/fdseek`, `plain_fullread`, `icy_fullread`, `stream_skip_bytes`, `generic_head_*`, `buffered_fullread`, bufferchain ops (`bc_*`), reader table `readers[]`.
- **Dependencies:** `reader.h` contracts, IO callbacks in `reader_data`, parser expectations for rewind/backtracking/forget.
- **Integration role:** Supplies all low-level byte transport semantics and buffering to parsing/decoding pipeline.
- **Risks:** Complex partial-read and EOF behavior; many mode-specific branches; TODO notes indicate known fragility around `read()` returning 0 in loops.
- **Study notes:** Debugging desync/need-more issues usually requires checking `READER_MORE` propagation and bufferchain `firstpos/pos/fileoff` handling.

## `sources/gaming/wine/libs/mpg123/src/libmpg123/stringbuf.c`
- **Purpose:** Safe-ish dynamic string utility for `mpg123_string` lifecycle, mutation, copying, UTF-8-aware length counting.
- **Important symbols/config:** `mpg123_new/delete/init/free_string`, `mpg123_resize/grow_string`, `mpg123_add/set_*`, `mpg123_strlen`, `mpg123_chomp_string`.
- **Dependencies:** `INT123_safe_realloc`, struct layout from mpg123 headers.
- **Integration role:** Reusable metadata/text container helper used across tag/UI-facing paths.
- **Risks:** Caller must honor `fill` semantics (includes terminator); UTF-8 count is heuristic (counts non-continuation bytes, no strict validation).
- **Study notes:** Good candidate for unit tests around edge cases (`NULL`, zero size, embedded NULs, resize truncation).

## `sources/gaming/wine/libs/mpg123/src/libmpg123/synth.c`
- **Purpose:** Builds/hosts 16-bit PCM synthesis implementations, including generic template expansions and arch-specific optimized wrappers.
- **Important symbols/config:** Template includes (`synth.h`, `synth_mono.h`, `synth_ntom.h`), many `INT123_synth_*` variants, `BLOCK` switches, optional dither paths.
- **Dependencies:** `mpg123_handle` synth buffers/state (`bo`, `real_buffs`, `buffer.fill`), DCT funcs, optional asm routines by `OPT_*`.
- **Integration role:** Final decoding stage converting subband samples into output PCM (or intermediate for wrappers).
- **Risks:** Large compile-time matrix; wrapper/asm parity is critical; buffer fill increments must match sample format exactly.
- **Study notes:** Trace one canonical path first (generic `INT123_synth_1to1`) before architecture-specific variants.

## `sources/gaming/wine/libs/mpg123/src/libmpg123/synth.h`
- **Purpose:** Macro-template for core polyphase synthesis loop reused for multiple formats/resample factors.
- **Important symbols/config:** `SYNTH_NAME`, `SAMPLE_T`, `WRITE_SAMPLE`, `BLOCK`, optional `NO_AUTOINCREMENT`, optional `USE_DITHER`.
- **Dependencies:** Caller-provided macro context plus `INT123_dct64`/`INT123_dct64_i386`, decoder windows/buffers in handle.
- **Integration role:** Single source of truth for generic synth arithmetic across 16-bit/8-bit/float/s32.
- **Risks:** Preprocessor-driven codegen is hard to reason about; pointer arithmetic/backpedal constants are easy to break.
- **Study notes:** When auditing correctness, compare generated variants by preprocessing output (`-E`) to inspect actual instantiated code.

## `sources/gaming/wine/libs/mpg123/src/libmpg123/synth_8bit.c`
- **Purpose:** Instantiates 8-bit output synth functions (generic/i386), including wrappers that convert optimized 16-bit synth output to 8-bit.
- **Important symbols/config:** `WRITE_8BIT_SAMPLE`, `INT123_synth_*_8bit`, `INT123_synth_1to1_8bit_wrap*`.
- **Dependencies:** Template headers (`synth.h`, `synth_mono.h`, `synth_8bit.h`, `synth_ntom.h`), `conv16to8` table setup.
- **Integration role:** Supports lower-quality/legacy 8-bit decode output while preserving optimized 16-bit backend reuse.
- **Risks:** Wrapper path relies on temporary stack buffers and conversion table correctness; format-specific buffer fill math must stay aligned.
- **Study notes:** Verify `INT123_make_conv16to8_table()` initialization path in optimize/setup flow.

## `sources/gaming/wine/libs/mpg123/src/libmpg123/synth_8bit.h`
- **Purpose:** Template wrappers converting signed-16 synth output to 8-bit for plain/mono/m2s variants.
- **Important symbols/config:** `BASE_SYNTH_NAME`, `SYNTH_NAME`, `MONO_NAME`, `MONO2STEREO_NAME`, `BLOCK`.
- **Dependencies:** `fr->conv16to8`, `AUSHIFT`, temporary `short samples_tmp[BLOCK]`.
- **Integration role:** Adapter layer when optimized synth exists only for 16-bit but caller requested 8-bit.
- **Risks:** Stack temp buffers per call; implicit assumption of `BLOCK` sizing and channel interleave behavior.
- **Study notes:** Good place to check if 8-bit path performance/quality regressions appear after synth backend changes.

## `sources/gaming/wine/libs/mpg123/src/libmpg123/synth_mono.h`
- **Purpose:** Template mono and mono-to-stereo wrappers over a channel synth function.
- **Important symbols/config:** `MONO_NAME`, `MONO2STEREO_NAME`, `SYNTH_NAME`, `BLOCK`, `SAMPLE_T`.
- **Dependencies:** Caller-provided synth variant and handle buffer fields.
- **Integration role:** Avoids duplicating mono handling across all sample formats/resample modes.
- **Risks:** Relies on temporary buffer decode-then-copy pattern; incorrect `BLOCK` or sample size assumptions will corrupt output layout.
- **Study notes:** Cross-compare with `synth_ntom.h` mono handling (runtime output length differs there).

## `sources/gaming/wine/libs/mpg123/src/libmpg123/synth_ntom.h`
- **Purpose:** Template for ntom resampling synth and its mono wrappers using runtime fractional step (`ntom_step`).
- **Important symbols/config:** `INT123_ntom_val[]` phase usage, `NTOM_MUL`, inner `while(ntom >= NTOM_MUL)` output loop.
- **Dependencies:** `ntom.c` setup functions (`INT123_synth_ntom_set_step` etc.), DCT and window buffers.
- **Integration role:** Low-cost resample path integrated directly inside synth stage.
- **Risks:** Quality is intentionally simple; output sample count depends on phase and can be tricky for buffer accounting if modified.
- **Study notes:** Any seek/resume desync in ntom mode should be investigated jointly with `ntom.c` phase initialization.

## `sources/gaming/wine/libs/mpg123/src/libmpg123/synth_real.c`
- **Purpose:** Instantiates floating-point output synth variants (generic + some optimized arch paths).
- **Important symbols/config:** `WRITE_REAL_SAMPLE`, `INT123_synth_*_real`, optimized stereo variants (`*_real_stereo_*`, `*_fltst_*`).
- **Dependencies:** Non-fixed-point build (`#ifndef REAL_IS_FIXED`), template headers, arch asm entry points.
- **Integration role:** High-precision decode output path for float consumers.
- **Risks:** Large architecture matrix; output byte increments differ from int16 paths (256 per stereo 1to1 call), easy to mismatch.
- **Study notes:** Confirm naming consistency (`real_stereo` vs `fltst`) when wiring in optimizer tables.

## `sources/gaming/wine/libs/mpg123/src/libmpg123/synth_s32.c`
- **Purpose:** Instantiates signed-32-bit integer output synth variants (generic + optimized arch paths).
- **Important symbols/config:** `WRITE_S32_SAMPLE`, `INT123_synth_*_s32`, stereo optimized functions per arch.
- **Dependencies:** Non-fixed-point build, template headers, asm backends.
- **Integration role:** 24/32-bit output pipeline (often used as intermediate for 24-bit encoding).
- **Risks:** Preprocessor typo risk: `#ifndef OPT_x86_64` uses lowercase `x` (likely unintended and build-dependent).
- **Study notes:** Validate compiled symbol selection on AVX/non-x86_64 builds; this file is sensitive to macro spelling consistency.

## `sources/gaming/wine/libs/mpg123/src/libmpg123/synths.h`
- **Purpose:** Declares synth function pointer types, resample/format enums, and synth dispatch table struct.
- **Important symbols/config:** `func_synth*` typedefs, `enum synth_resample`, `enum synth_format`, `struct synth_s`.
- **Dependencies:** Included via internal frame/header dependency chain; compile-time feature macros prune enum members.
- **Integration role:** Core type system used by optimizer (`optimize.c`) and decode flow to select concrete synth implementations.
- **Risks:** Enum layout varies by build flags (`NO_*`), so table construction must match exactly at compile time.
- **Study notes:** This is the schema for runtime dispatch; understanding `r_limit`/`f_limit` dimensions is key before touching synth selection logic.

