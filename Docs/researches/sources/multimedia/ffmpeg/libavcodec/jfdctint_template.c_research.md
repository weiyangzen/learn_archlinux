# Research: sources/multimedia/ffmpeg/libavcodec/jfdctint_template.c

Source group: `group-023345-b8fdd7c2d66c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/ivi_dsp.c`
- **Purpose:** Implements Indeo 4/5 DSP primitives: wavelet recomposition (`ff_ivi_recompose53`, `ff_ivi_recompose_haar`), inverse Haar/slant transforms (4x4/8x8, row/col/DC variants), block copy/DC placement, and motion compensation (4x4/8x8, delta/no-delta, bidirectional average).
- **Important symbols/config:** Macro-heavy transform kernels (`INV_HAAR8`, `INV_HAAR4`, `IVI_INV_SLANT8`, `IVI_INV_SLANT4`), `COMPENSATE` redefined per pass to control rounding/scaling, MC templates (`IVI_MC_TEMPLATE`, `IVI_MC_AVG_TEMPLATE`) generating multiple API functions.
- **Dependencies:** `ivi.h` for `IVIPlaneDesc`; `ivi_dsp.h` API contracts; `libavutil/common.h` for clipping; `string.h` for zeroing.
- **Integration role:** Core math backend used by Indeo decoder path after coefficient decode and before final pixel reconstruction / MC blending.
- **Risks:** Boundary handling is pointer-sensitive; many algorithms assume exactly four wavelet bands; comments in Haar recomposition note missing conditionalization for absent bands; no explicit overflow checks in intermediate `int32_t` math.
- **Study notes:** Track callers that set `flags` and block sizes; verify pitch semantics (`ptrdiff_t pitch` as element stride, not bytes) across all call sites.

## `sources/multimedia/ffmpeg/libavcodec/ivi_dsp.h`
- **Purpose:** Public internal header declaring all Indeo DSP entry points.
- **Important symbols/config:** Function families grouped by transform type (Haar/slant), dimensionality (2D/row/col/DC-only), and MC mode (`_delta`, `_no_delta`, `_avg_*`).
- **Dependencies:** Includes `ivi.h` for plane description type; standard integer/size headers.
- **Integration role:** Contract between Indeo decode logic and DSP implementation (`ivi_dsp.c`).
- **Risks:** Declares `ff_ivi_inverse_haar_8x1` and `ff_ivi_inverse_haar_1x8`, but these implementations are not present in provided `ivi_dsp.c` snippet; requires confirming other translation units.
- **Study notes:** Cross-check all prototypes against actual definitions and codec dispatch tables.

## `sources/multimedia/ffmpeg/libavcodec/j2kenc.c`
- **Purpose:** Full JPEG 2000 encoder implementation (JP2 wrapper + raw codestream), including tier-1 coding, tier-2 packetization, rate control, marker writing, and codec registration.
- **Important symbols/config:** `Jpeg2000EncoderContext`; coding/quant styles (`codsty`, `qntsty`); LUT init (`init_luts`); progression modes (`LRCP/RLCP/RPCL/PCRL/CPRL`); layer-rate option parsing; encoder AVOptions (`tile_*`, `pred`, `sop`, `eph`, `prog`, `layer_rates`).
- **Dependencies:** FFmpeg core (`avcodec`, `encode`, threading, opts), byte I/O (`bytestream`), JPEG2000 shared structures/utilities (`jpeg2000.h`), MQ coder and DWT through shared JPEG2000 routines.
- **Integration role:** Produces `AV_CODEC_ID_JPEG2000` output via `ff_jpeg2000_encoder`; relies on shared JPEG2000 component/tile init and cleanup in `jpeg2000.c`.
- **Risks:** Large, stateful pipeline with manual buffer-space checks (`s->buf_end - s->buf`); many integer shifts/scales in quantization and rate-distortion logic; some paths return generic `-1`; precision/overflow sensitivity in lambda and slope comparisons.
- **Study notes:** For debugging quality/size issues, focus on `makelayers` binary search, `truncpasses`, and `encode_packet` header-length coding.

## `sources/multimedia/ffmpeg/libavcodec/jacosub.h`
- **Purpose:** Small shared utility header for JACOsub parsing.
- **Important symbols/config:** `JSS_MAX_LINESIZE` and inline whitespace helpers (`jss_whitespace`, `jss_skip_whitespace`).
- **Dependencies:** `libavutil/common.h` for inline/utility macros.
- **Integration role:** Used by JACOsub decoder to tokenize subtitle lines.
- **Risks:** `JSS_MAX_LINESIZE` is fixed; oversized converted lines may truncate when used with fixed `AVBPrint` limits.
- **Study notes:** Safe and minimal; main behavior impact is through decoder usage.

## `sources/multimedia/ffmpeg/libavcodec/jacosubdec.c`
- **Purpose:** Converts JACOsub subtitle packets to ASS subtitle rectangles.
- **Important symbols/config:** Escape/directive mapping table `ass_codes_map`; alignment flags (`ALIGN_*`); formatter helpers (`insert_datetime`, etc.); parser core `jacosub_to_ass`; decoder callback `jacosub_decode_frame`.
- **Dependencies:** ASS helper API (`ass.h`), `AVBPrint`, string/time utilities, `jacosub.h`.
- **Integration role:** Registered as `ff_jacosub_decoder`, feeding ASS-renderable subtitle text into FFmpeg subtitle pipeline.
- **Risks:** Partial feature support (`\C`, `\F` intentionally ignored); directive parsing uses simple `strstr` and may be permissive; datetime expansion depends on localtime.
- **Study notes:** Extendability point is `ass_codes_map` and directive parser; behavior for malformed timer prefixes is “skip line”.

## `sources/multimedia/ffmpeg/libavcodec/jfdctfst.c`
- **Purpose:** Fast approximate integer forward DCT (AA&N style) for 8x8 blocks.
- **Important symbols/config:** `ff_fdct_ifast`, `ff_fdct_ifast248`; reduced-precision constants (`CONST_BITS=8`); optional inaccurate rounding path (`USE_ACCURATE_ROUNDING` guard).
- **Dependencies:** `fdctdsp.h`; standard integer headers; libavutil attributes.
- **Integration role:** Performance-oriented FDCT backend for JPEG/MJPEG-style encode paths where speed is favored over precision.
- **Risks:** Explicit quality tradeoff from low precision and early descaling; algorithm accuracy degrades at high quality (small quantization steps).
- **Study notes:** Compare against `jfdctint_template.c` path when investigating quality differences.

## `sources/multimedia/ffmpeg/libavcodec/jfdctint.c`
- **Purpose:** Instantiates the slow/accurate integer FDCT template for multiple sample bit depths.
- **Important symbols/config:** Includes `jfdctint_template.c` twice with `BIT_DEPTH` set to 8 and 10.
- **Dependencies:** Template file and its dependent headers/macros.
- **Integration role:** Provides bit-depth-specific accurate DCT symbols compiled from one source template.
- **Risks:** Template-based duplication can hide bit-depth-specific regressions if only one variant is tested.
- **Study notes:** Symbol names are generated by template macros from `bit_depth_template.c`.

## `sources/multimedia/ffmpeg/libavcodec/jfdctint_template.c`
- **Purpose:** Accurate fixed-point integer FDCT implementation (Loeffler-based), plus 2-4-8 variant.
- **Important symbols/config:** `FUNC(row_fdct)`, `FUNC(ff_jpeg_fdct_islow)`, `FUNC(ff_fdct248_islow)`; scaling parameters `CONST_BITS`, `PASS1_BITS`, `OUT_SHIFT` vary by `BIT_DEPTH`.
- **Dependencies:** `fdctdsp.h`, `bit_depth_template.c`, `libavutil/common.h`.
- **Integration role:** Core quality-focused FDCT backend used through generated per-bit-depth functions.
- **Risks:** Heavy reliance on fixed-point scaling correctness; overflow bounds depend on chosen constants and bit depth; macro indirection complicates debugging.
- **Study notes:** Validate bit-depth-specific scaling branches before changing constants.

## `sources/multimedia/ffmpeg/libavcodec/jni.c`
- **Purpose:** Public FFmpeg JNI bridge for setting/getting Java VM and Android app context.
- **Important symbols/config:** Global state `java_vm`, `android_app_ctx`; mutex-protected setters/getters; compile-time gating by `CONFIG_JNI` and `__ANDROID__`.
- **Dependencies:** `jni.h` (system JNI only when enabled), pthread mutex, FFmpeg logging/error helpers, `ffjni.h` for env retrieval.
- **Integration role:** Enables Java/Android-aware FFmpeg components to access JNI state without direct app-side plumbing in every module.
- **Risks:** Process-global mutable pointers; only one VM allowed; correctness depends on caller passing global JNI refs for Android context.
- **Study notes:** Error behavior differs by build config (`ENOSYS` when JNI disabled).

## `sources/multimedia/ffmpeg/libavcodec/jni.h`
- **Purpose:** Declares public JNI API in libavcodec.
- **Important symbols/config:** `av_jni_set_java_vm`, `av_jni_get_java_vm`, Android-specific app-context setters/getters.
- **Dependencies:** None beyond C headers included by consumers.
- **Integration role:** External-facing contract for applications integrating FFmpeg with JVM/Android.
- **Risks:** API is pointer-typed (`void *`) for ABI simplicity; type-safety is caller responsibility.
- **Study notes:** Header docs define one-time VM binding semantics clearly; Android functions are platform-limited.

## `sources/multimedia/ffmpeg/libavcodec/jpeg2000.c`
- **Purpose:** Shared JPEG2000 encoder/decoder infrastructure: tag-tree management, tier-1 context LUTs, significance propagation, component/resolution/band/precinct/codeblock initialization, reinit, and cleanup.
- **Important symbols/config:** `ff_jpeg2000_init_component`, `ff_jpeg2000_reinit`, `ff_jpeg2000_cleanup`; LUT globals (`ff_jpeg2000_sigctxno_lut`, `ff_jpeg2000_sgnctxno_lut`, `ff_jpeg2000_xorbit_lut`); quant step init (`init_band_stepsize`).
- **Dependencies:** `jpeg2000.h`, DWT helpers, thread-once init, avutil alloc/assert/image helpers.
- **Integration role:** Central allocator/layout engine used by both JPEG2000 encode and decode implementations.
- **Risks:** Deep allocation tree with many failure points; high-dimensional coordinate math is overflow-sensitive; some TODOs/partial quantization handling remain (`QSTY_SI` path).
- **Study notes:** Memory lifecycle debugging should follow `init_component` ↔ `cleanup` symmetry and per-cblk allocations.

## `sources/multimedia/ffmpeg/libavcodec/jpeg2000.h`
- **Purpose:** Core JPEG2000 types, constants, markers, flags, and inline helpers shared across codec modules.
- **Important symbols/config:** Marker enums (`SOC/SIZ/COD/...`), coding flags (`JPEG2000_T1_*`, `JPEG2000_CBLK_*`, progression orders), key structs (`Jpeg2000Component`, `ResLevel`, `Band`, `Prec`, `Cblk`, etc.), inline context lookup helpers.
- **Dependencies:** `avcodec.h`, `mqc.h`, `jpeg2000dwt.h`.
- **Integration role:** Schema/header contract for all JPEG2000 parser/decoder/encoder code.
- **Risks:** Packed, interdependent structures; misuse of fields like `coord`, `lblock`, `npasses` can break bitstream conformance.
- **Study notes:** `needs_termination()` is a key policy helper for tier-1 pass termination style behavior.

## `sources/multimedia/ffmpeg/libavcodec/jpeg2000_parser.c`
- **Purpose:** Packet parser that finds JPEG2000 frame boundaries for both raw codestream and JP2 file wrapping.
- **Important symbols/config:** `JPEG2000ParserContext`; frame-type state machine (`jp2_file` vs `j2k_cstream`); `find_frame_end`; marker classification LUT via `info_marker`.
- **Dependencies:** Generic parser framework (`parser.h`, `parser_internal.h`).
- **Integration role:** Supplies complete frame chunks to decoder when input is streaming/fragmented.
- **Risks:** Complex state/skip-byte logic around marker lengths and tile-part skips; malformed bitstreams could stress edge conditions; relies on incremental parser state correctness across calls.
- **Study notes:** Boundary bugs likely in `skip_bytes`/`read_tp` transitions and JP2 signature detection reset logic.

