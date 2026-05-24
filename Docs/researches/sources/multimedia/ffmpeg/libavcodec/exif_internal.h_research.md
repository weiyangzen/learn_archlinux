# Research: sources/multimedia/ffmpeg/libavcodec/exif_internal.h

Source group: `group-023330-e729a30717cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/exif.c`
- **Purpose:** Full EXIF/TIFF parser+writer for `AVExifMetadata`, including nested IFDs, MakerNote heuristics, dict export, cloning/editing utilities, and frame-side-data sanitization.
- **Important symbols/config:** `tag_list`, `exif_sizes`, `av_exif_parse_buffer`, `av_exif_write`, `exif_parse_ifd_list`, `exif_decode_tag`, `av_exif_set/get/remove_entry`, `ff_exif_sanitize_ifd`, `ff_exif_get_buffer`, `AV_EXIF_*` header modes, recursion cap `depth > 3`, extra IFD tags `0xFFFC..0xFFED`.
- **Dependencies:** `bytestream2`, `tiff_common` helpers (`ff_tget_*`, `ff_tdecode_header`, `ff_tis_ifd`), `libavutil` alloc/log/display matrix/dict/bprint, `AVFrame` side data APIs.
- **Integration role:** Core EXIF plumbing used by codecs/mux paths needing parse-modify-rewrite EXIF and orientation/size consistency with frame metadata.
- **Risks:** Complex ownership (nested alloc/free), MakerNote false-positive IFD guessing fallback, integer/offset misuse in malformed metadata, subtle type width mismatches (`SHORT` vs `LONG`) when setting tags.
- **Study notes:** Trace lifecycle: parse → mutate (`ff_exif_sanitize_ifd`) → write; inspect “extra IFD chaining” logic and MakerNote offset heuristics for interoperability behavior.

## `sources/multimedia/ffmpeg/libavcodec/exif.h`
- **Purpose:** Public EXIF API and data model definitions.
- **Important symbols/config:** `enum AVTiffDataType`, `enum AVExifHeaderMode`, `AVExifMetadata`, `AVExifEntry`, CRUD APIs (`av_exif_set/get/remove_entry`), parse/write/free/clone, matrix-orientation converters.
- **Dependencies:** `AVBufferRef`, `AVDictionary`, `AVRational`, version gating via `version_major.h`.
- **Integration role:** Contract for callers to manage EXIF in codec-facing code without touching parser internals.
- **Risks:** Caller must obey ownership contracts (`av_exif_free`, `*buffer == NULL` preconditions) and pass valid type/count/value combinations.
- **Study notes:** Read comments on positive return semantics for get/remove offsets; they matter for in-place array updates.

## `sources/multimedia/ffmpeg/libavcodec/exif_internal.h`
- **Purpose:** Internal-only EXIF helpers used inside libavcodec.
- **Important symbols/config:** `ff_exif_sanitize_ifd`, `ff_exif_get_buffer`, legacy `avpriv_exif_decode_ifd` under `LIBAVCODEC_VERSION_MAJOR < 63`.
- **Dependencies:** `AVFrame` side data types and public `exif.h`.
- **Integration role:** Bridge between raw frame side data and normalized EXIF output for encoders.
- **Risks:** Internal API stability tied to libavcodec versioning; legacy path can diverge.
- **Study notes:** Compare behavior vs public parse/write to understand sanitizer rewrite triggers.

## `sources/multimedia/ffmpeg/libavcodec/exr.c`
- **Purpose:** OpenEXR decoder supporting scanline/tile, multipart selection, many compression modes (RAW/RLE/ZIP/PIZ/PXR24/B44/B44A/DWAA/DWAB), and multiple pixel formats.
- **Important symbols/config:** `EXRContext`, `EXRThreadData`, `decode_header`, `decode_block`, decompressors (`zip_uncompress`, `piz_uncompress`, `dwa_uncompress`, etc.), `ff_exr_decoder` options (`layer`, `part`, deprecated gamma/TRC).
- **Dependencies:** zlib, VLC/get_bits/bytestream, `exrdsp`, half/float conversion tables, threaded `execute2`, optional endian swap DSP.
- **Integration role:** Primary EXR ingest path mapping EXR channels/window/tile data into FFmpeg frame planes/pixel formats.
- **Risks:** Very large attack surface for malformed files (offset tables, chunk sizes, Huffman tables, DWA internals), many bounds checks but complexity remains high; deprecated gamma/TRC path adds branching risk.
- **Study notes:** Best entry path: `decode_frame` → `decode_header` → per-block decode; map each compression mode’s expected buffer layout.

## `sources/multimedia/ffmpeg/libavcodec/exrdsp.c`
- **Purpose:** EXR byte-level predictor/reorder primitives with arch-specific overrides.
- **Important symbols/config:** `reorder_pixels_scalar`, `predictor_scalar`, `ff_exrdsp_init` with RISCV/X86 hooks.
- **Dependencies:** `exrdsp.h`, build config macros.
- **Integration role:** Shared hot-path transform used by EXR ZIP/RLE/PIZ/DWA decode stages.
- **Risks:** Predictor logic is compact/bitwise; regressions easily break multiple compression modes.
- **Study notes:** Validate against encoder-side inverse ops (`exrenc.c` predictor/reorder).

## `sources/multimedia/ffmpeg/libavcodec/exrdsp.h`
- **Purpose:** DSP interface for EXR predictor/reorder operations.
- **Important symbols/config:** `ExrDSPContext` function pointers, init prototypes for generic and arch backends.
- **Dependencies:** basic stdint/stddef only.
- **Integration role:** Abstraction boundary enabling SIMD acceleration without touching codec logic.
- **Risks:** ABI/function pointer mismatch if backend signatures drift.
- **Study notes:** Keep in sync with `exrdsp.c` and arch init units.

## `sources/multimedia/ffmpeg/libavcodec/exrenc.c`
- **Purpose:** OpenEXR encoder (subset) for float input formats, writing scanline-based EXR with RAW/RLE/ZIP1/ZIP16 compression.
- **Important symbols/config:** `EXRContext`, `EXRScanlineData`, `encode_init`, `encode_scanline_rle`, `encode_scanline_zip`, `encode_frame`, options `compression`, `format` (`half`/`float`), `gamma`.
- **Dependencies:** zlib, `float2half`, bytestream writer, AVCodec encode APIs.
- **Integration role:** Produces EXR bitstreams from planar float frames (`GRAYF32`, `GBRPF32`, `GBRAPF32`).
- **Risks:** Header fields are mostly fixed/minimal; compression fallback logic may hide inefficiency; gamma is metadata-like here, not full color management.
- **Study notes:** Compare transform pair with decoder (`reorder_pixels`/`predictor`) to verify round-trip assumptions.

## `sources/multimedia/ffmpeg/libavcodec/faandct.c`
- **Purpose:** Floating-point AAN forward DCT implementations (`8x8` and reduced `248`) used in selected codec paths.
- **Important symbols/config:** constants `A1/A2/A4/A5`, `postscale[64]`, `row_fdct`, `ff_faandct`, `ff_faandct248`.
- **Dependencies:** `lrintf`, libm, `emms_c` cleanup.
- **Integration role:** Optional DCT algorithm backend selected by FDCT DSP init when `FF_DCT_FAAN`.
- **Risks:** Floating-point rounding differences across platforms/toolchains; precision/bit-exact expectations need care.
- **Study notes:** Useful to compare with integer FDCT backends for performance/accuracy tradeoffs.

## `sources/multimedia/ffmpeg/libavcodec/faandct.h`
- **Purpose:** Public prototypes for FAAN FDCT functions.
- **Important symbols/config:** `ff_faandct`, `ff_faandct248`.
- **Dependencies:** `stdint.h`.
- **Integration role:** Included by FDCT dispatch logic.
- **Risks:** Minimal; mostly interface stability.
- **Study notes:** Track where `CONFIG_FAANDCT` gates these calls.

## `sources/multimedia/ffmpeg/libavcodec/faanidct.c`
- **Purpose:** Floating-point AAN inverse DCT, including in-place block, add-to-destination, and put-to-destination variants.
- **Important symbols/config:** `prescale[64]`, `p8idct`, `ff_faanidct`, `ff_faanidct_add`, `ff_faanidct_put`.
- **Dependencies:** `av_clip_uint8`, `lrintf`, `emms_c`.
- **Integration role:** IDCT backend for codecs needing FAAN-style inverse transform.
- **Risks:** Numerical drift/rounding behavior and saturation handling can impact visual consistency.
- **Study notes:** `type` argument in `p8idct` multiplexes modes (temp/data/add/put), worth stepping through once.

## `sources/multimedia/ffmpeg/libavcodec/faanidct.h`
- **Purpose:** API declarations for FAAN IDCT routines.
- **Important symbols/config:** three entry points for block/add/put.
- **Dependencies:** stddef/stdint.
- **Integration role:** Shared header for decoders using this transform.
- **Risks:** None beyond signature drift.
- **Study notes:** Pair with call sites to see whether add vs put semantics are expected.

## `sources/multimedia/ffmpeg/libavcodec/fastaudio.c`
- **Purpose:** Decoder for MobiClip MOFLEX FastAudio.
- **Important symbols/config:** `FastAudioContext.table` lookup construction, custom bitreader `read_bits`, per-channel state `ChannelItems`, `fastaudio_decode`.
- **Dependencies:** bytestream, float/int conversion, AVFrame buffer API.
- **Integration role:** Niche audio codec decoder outputting `AV_SAMPLE_FMT_FLTP`.
- **Risks:** Assumes packet framing (`40 * channels` per subframe); malformed packets can desync custom bit parsing.
- **Study notes:** Algorithm combines table-driven excitation decode + IIR-like recursive filtering (`ch->f`, `last`).

## `sources/multimedia/ffmpeg/libavcodec/faxcompr.c`
- **Purpose:** CCITT Fax Group3/Group4 decompression helper used by TIFF-related decode paths.
- **Important symbols/config:** VLC tables (`ccitt_*`), init `ff_ccitt_unpack_init`, line decoders (`decode_group3_1d_line`, `decode_group3_2d_line`, `decode_uncompressed`), output bit writer `put_line`.
- **Dependencies:** get_bits/put_bits VLC infra, thread-once init, TIFF compression enum.
- **Integration role:** Shared low-level unpacker called by image decoders handling CCITT-compressed bitmaps.
- **Risks:** Bitstream edge cases (EOL/sync markers/uncompressed escapes) are fragile; recovery path depends on `err_recognition`.
- **Study notes:** Distinguish reference-run based 2D mode vs pure 1D mode; run buffer bounds logic is central.

## `sources/multimedia/ffmpeg/libavcodec/faxcompr.h`
- **Purpose:** Public interface for CCITT unpacker utility.
- **Important symbols/config:** `ff_ccitt_unpack_init`, `ff_ccitt_unpack`.
- **Dependencies:** `avcodec.h`, `tiff.h`.
- **Integration role:** Header used by TIFF-like decoders needing CCITT expand.
- **Risks:** Caller must provide valid `width/height/stride/compr/opts`.
- **Study notes:** Init function should be called before decode use in non-lazy setups.

## `sources/multimedia/ffmpeg/libavcodec/fdctdsp.c`
- **Purpose:** FDCT dispatch initializer choosing algorithm/backend based on codec context and architecture.
- **Important symbols/config:** `ff_fdctdsp_init`, choices by `bits_per_raw_sample`, `dct_algo`, optional `CONFIG_FAANDCT`, arch inits (AArch64/PPC/X86).
- **Dependencies:** `faandct.h`, platform-specific FDCT implementations.
- **Integration role:** Central selector for encoder transform performance/quality behavior.
- **Risks:** Mis-selection can break bit depth correctness (notably 9/10-bit paths).
- **Study notes:** `high_bit_depth` influences arch init overrides beyond initial scalar choice.

## `sources/multimedia/ffmpeg/libavcodec/fdctdsp.h`
- **Purpose:** FDCT DSP interface and backend prototype declarations.
- **Important symbols/config:** `FDCTDSPContext` (`fdct`, `fdct248`), init prototypes, concrete backend function declarations.
- **Dependencies:** AV visibility macros and forward `AVCodecContext`.
- **Integration role:** Shared contract across codec modules and arch-specific implementations.
- **Risks:** Hidden visibility symbols require consistent linkage configuration.
- **Study notes:** Helps map which implementations exist for each algorithm flavor.

## `sources/multimedia/ffmpeg/libavcodec/ffjni.c`
- **Purpose:** JNI utility layer for FFmpeg components on Android/Java environments.
- **Important symbols/config:** global `JavaVM*`, thread-local `JNIEnv*` via `pthread_key`, `ff_jni_get_env`, string conversions, exception summarization/checking, reflective field/method init/reset (`ff_jni_init_jfields`).
- **Dependencies:** JNI API, pthread, libavutil logging/bprint/memory, `av_jni_get_java_vm`.
- **Integration role:** Common bridge for hardware/media integrations needing robust JNI attachment and reflection caching.
- **Risks:** Global VM/thread attach lifecycle bugs can leak or crash; mandatory-vs-optional jfield mapping handling must stay correct.
- **Study notes:** `ff_jni_init_jfields` failure path calls reset to prevent leaked local/global refs; important for repeated init attempts.

## `sources/multimedia/ffmpeg/libavcodec/ffjni.h`
- **Purpose:** Header exposing JNI helper APIs and field mapping schema.
- **Important symbols/config:** `FFJniFieldType`, `FFJniField`, env/string/exception helpers, init/reset mapping functions.
- **Dependencies:** JNI types.
- **Integration role:** Declarative mapping mechanism for Java class/field/method lookup in codec-adjacent modules.
- **Risks:** Wrong `offset/signature/type` entries fail at runtime, often only on specific devices/SDK levels.
- **Study notes:** Mandatory flag behavior is key when supporting optional Java APIs.

## `sources/multimedia/ffmpeg/libavcodec/fflcms2.c`
- **Purpose:** ICC profile utilities backed by LittleCMS for generation, sanitization, attachment, and metadata inference.
- **Important symbols/config:** `FFIccContext` lifecycle (`ff_icc_context_init/uninit`), TRC curve cache `get_curve`, `ff_icc_profile_generate/attach/sanitize/read_primaries/detect_transfer`.
- **Dependencies:** `lcms2`, FFmpeg color-space descriptors (`av_csp_*`), frame side data buffer APIs.
- **Integration role:** Color-management helper used where ICC side data must be produced/consumed consistently with FFmpeg color metadata.
- **Risks:** Unsupported TRCs return `AVERROR_PATCHWELCOME`; ICC profile quirks (bad white point, CMYK transforms) can fail external library calls.
- **Study notes:** Sanitizer specifically patches invalid ICCv4 D50 colorimetric white points, a practical interoperability fix.

## `sources/multimedia/ffmpeg/libavcodec/fflcms2.h`
- **Purpose:** API for ICC context and profile operations.
- **Important symbols/config:** `FFIccContext`, init/uninit, generate/attach/sanitize/read/detect function declarations.
- **Dependencies:** `lcms2`, frame and color headers.
- **Integration role:** Stable interface for modules integrating ICC side data handling.
- **Risks:** Caller must manage `cmsHPROFILE` lifetime outside helper wrappers.
- **Study notes:** Curve cache in context implies reuse is expected, not per-frame init.

## `sources/multimedia/ffmpeg/libavcodec/ffv1.c`
- **Purpose:** Shared FFV1 codec core utilities: context init, slice context allocation/init, state reset, per-plane bit computations, teardown.
- **Important symbols/config:** `ff_ffv1_common_init`, `ff_ffv1_init_slice_contexts`, `ff_ffv1_init_slice_state`, `ff_ffv1_clear_slice_state`, `ff_ffv1_compute_bits_per_plane`, `ff_slice_coord`, `ff_ffv1_close`.
- **Dependencies:** `FFV1Context`/`FFV1SliceContext` data model, range/Golomb modes, `av_refstruct` for plane arrays.
- **Integration role:** Infrastructure used by FFV1 encoder/decoder implementations; handles memory/state topology for multisl ice processing.
- **Risks:** High memory complexity (per-slice/per-plane buffers, refstruct lifetimes); version-dependent slice coordinate math can cause compatibility issues if altered.
- **Study notes:** Pay attention to `combined_version` behavior in `ff_slice_coord` and initialization differences for range coder vs Golomb-Rice.

## `sources/multimedia/ffmpeg/libavcodec/ffv1.h`
- **Purpose:** Core FFV1 type definitions, constants, inline primitives, and function declarations.
- **Important symbols/config:** `FFV1Context`, `FFV1SliceContext`, `PlaneContext`, `VlcState`, constants (`MAX_*`, `AC_*`), inline `fold`, `update_vlc_state`, `get_symbol_inline`.
- **Dependencies:** range coder/get_bits/put_bits/progress frame/math helpers.
- **Integration role:** Central contract for all FFV1 codec units (parser, encoder, decoder, slice workers).
- **Risks:** Many fields are shared between threading modes and encode/decode unions; misuse can create subtle races/state corruption.
- **Study notes:** Inline symbol decode (`get_symbol_inline`) and adaptive VLC update are core entropy mechanisms worth understanding before touching FFV1 behavior.

