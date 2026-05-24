# Research: sources/multimedia/ffmpeg/libavcodec/cbs_apv_syntax_template.c

Source group: `group-023312-9d916d113e14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/cavs.c`
- **Purpose:** Core AVS1-P2 macroblock processing utilities: in-loop deblocking, intra prediction sample prep/modes, motion compensation helpers, MV prediction, MB/picture state init/advance, and codec init/teardown glue.
- **Important symbols/config:** `ff_cavs_filter`, `ff_cavs_inter`, `ff_cavs_mv`, `ff_cavs_init_mb`, `ff_cavs_next_mb`, `ff_cavs_init_pic`, `ff_cavs_init_top_lines`, static filter tables (`alpha_tab`, `beta_tab`, `tc_tab`), neighbor-availability modifiers.
- **Dependencies:** `cavs.h` state model (`AVSContext`), DSP vtables (`CAVSDSPContext`, `H264ChromaContext`, `VideoDSPContext`), Golomb reader, FFmpeg frame/memory APIs.
- **Integration role:** Mid-layer engine called by `cavsdec.c` MB decode loops; provides predictable per-MB state transitions used by both P/B and I paths.
- **Risks:** Edge emulation and MV bounds are delicate (`FIXME` comments in MC path); incorrect availability flags or border caches can corrupt prediction/deblocking.
- **Study notes:** Track lifecycle of `h->mv[]`, `top_mv`, `top_border_*`, and `flags` across `init_mb -> decode -> filter -> next_mb`.

### `sources/multimedia/ffmpeg/libavcodec/cavs.h`
- **Purpose:** Public internal header for AVS decoder: constants, enums, vector/frame/context structs, and function contracts.
- **Important symbols/config:** start codes (`PIC_I_START_CODE`, etc.), availability flags (`A_AVAIL...`), `cavs_mb`/`cavs_mv_loc` enums, `AVSContext`, `set_mvs()`.
- **Dependencies:** FFmpeg codec/core headers, DSP context headers (`cavsdsp.h`, `h264chroma.h`, `videodsp.h`).
- **Integration role:** Shared ABI between `cavsdec.c`, `cavs.c`, `cavsdata.c`, parser, and DSP modules.
- **Risks:** Enum/index coupling (`mv` cache layout) is brittle; wrong index use silently breaks MV prediction.

### `sources/multimedia/ffmpeg/libavcodec/cavs_parser.c`
- **Purpose:** Bitstream parser for frame boundary detection and lightweight header/picture-type extraction.
- **Important symbols/config:** `cavs_find_frame_end`, `parse_seq_header`, `cavs_parse_frame`, `ff_cavsvideo_parser`.
- **Dependencies:** parser framework (`parser.h`, `parser_internal.h`), startcode scanner, MPEG-12 frame-rate table.
- **Integration role:** Upstream packet parsing stage; sets dimensions/framerate/keyframe/pict_type before decode.
- **Risks:** Start-code scanning state machine must preserve `ParseContext` correctly across chunked input.

### `sources/multimedia/ffmpeg/libavcodec/cavsdata.c`
- **Purpose:** Static AVS lookup/config data.
- **Important symbols/config:** `ff_cavs_partition_flags`, `ff_cavs_chroma_qp`, sentinel vectors `ff_cavs_dir_mv`, `ff_cavs_intra_mv`.
- **Dependencies:** `cavs.h` enums/flags.
- **Integration role:** Central tables used by both bitstream logic and motion/deblocking paths.
- **Risks:** Table/index mismatch with enum values would cause systemic decode errors.

### `sources/multimedia/ffmpeg/libavcodec/cavsdec.c`
- **Purpose:** Main AVS decoder implementation: sequence/picture/slice parsing, MB decode (I/P/B), residual VLC decode, reference management, and frame output.
- **Important symbols/config:** `decode_pic`, `decode_seq_header`, `decode_mb_i/p/b`, `decode_residual_block`, `ff_cavs_decoder`.
- **Dependencies:** `cavs.c` helper APIs, `cavsdata.c` tables, Golomb/bitreader, FFmpeg buffer/ref APIs, MPEG frame-rate table.
- **Integration role:** Top-level decode callback (`cavs_decode_frame`) driving all lower layers and DPB behavior.
- **Risks:** Heavy bitstream-driven branching; malformed streams can stress bounds/state logic. The provided snippet shows a suspicious initializer token in `intra_dec` (`-1 -1`) that should be verified in source.
- **Study notes:** Follow control flow by picture type and skip mode; DPB swap/output timing is key for non-low-delay streams.

### `sources/multimedia/ffmpeg/libavcodec/cavsdsp.c`
- **Purpose:** C reference DSP kernels for AVS: deblocking filters, 8x8 IDCT+add, and qpel MC generators.
- **Important symbols/config:** filter funcs (`cavs_filter_*_c`), `cavs_idct8_add_c`, macro-generated MC funcs (`CAVS_SUBPIX*`, `CAVS_MC`), `ff_cavsdsp_init`.
- **Dependencies:** `ff_crop_tab`, `idctdsp` pixel helpers, optional x86 override init.
- **Integration role:** Function-pointer backend consumed by `AVSContext.cdsp` from decode hot paths.
- **Risks:** Macro-expanded interpolation code is performance-critical and hard to audit; rounding/clipping consistency matters for bit-exactness.

### `sources/multimedia/ffmpeg/libavcodec/cavsdsp.h`
- **Purpose:** DSP interface contract for AVS codec operations.
- **Important symbols/config:** `CAVSDSPContext` with qpel put/avg tables, filter callbacks, IDCT callback, `idct_perm`.
- **Dependencies:** `qpeldsp.h`.
- **Integration role:** Decouples architecture-optimized backends from generic decode logic.
- **Risks:** Any table slot miswiring breaks specific subpel positions.

### `sources/multimedia/ffmpeg/libavcodec/cbrt_data.c`
- **Purpose:** Selects cube-root LUT source for float AAC path (hardcoded vs generated).
- **Important symbols/config:** compile-time `CONFIG_HARDCODED_TABLES`, includes `cbrt_tables.h` or `cbrt_tablegen.h`.
- **Dependencies:** `config.h`, `cbrt_data.h`, libm wrapper.
- **Integration role:** Build-time bridge; no runtime logic beyond symbol provision.
- **Risks:** Build config mismatch can cause duplicate/missing table symbols.

### `sources/multimedia/ffmpeg/libavcodec/cbrt_data.h`
- **Purpose:** Shared declarations for AAC cube-root LUTs and generation API.
- **Important symbols/config:** `LUT_SIZE`, `BUILD_TABLES`, `ff_cbrt_tab`, `ff_cbrt_tab_fixed`, `ff_cbrt_dbl_tableinit`.
- **Dependencies:** `config.h` logic and tablegen mode.
- **Integration role:** Unifies runtime and generator builds via conditional API shape.
- **Risks:** Macro-driven dual-mode interface is easy to misuse across host/target builds.

### `sources/multimedia/ffmpeg/libavcodec/cbrt_data_fixed.c`
- **Purpose:** Fixed-point variant table source selector (hardcoded vs generated).
- **Important symbols/config:** `USE_FIXED 1` path to template generation.
- **Dependencies:** same cbrt tablegen stack as float variant.
- **Integration role:** Supplies fixed cube-root LUT symbols for AAC fixed-point code paths.
- **Risks:** Same symbol/config consistency concerns as `cbrt_data.c`.

### `sources/multimedia/ffmpeg/libavcodec/cbrt_fixed_tablegen.c`
- **Purpose:** Host tool entry unit for generating fixed cube-root table headers.
- **Important symbols/config:** `USE_FIXED 1`, includes `cbrt_tablegen_template.c`.
- **Dependencies:** tablegen template/common.
- **Integration role:** Build tooling, not decoder runtime.
- **Risks:** None at runtime; generator correctness affects baked tables.

### `sources/multimedia/ffmpeg/libavcodec/cbrt_tablegen.c`
- **Purpose:** Host tool entry unit for generating float cube-root table headers.
- **Important symbols/config:** `USE_FIXED 0`, includes template.
- **Dependencies:** tablegen template/common.
- **Integration role:** Build tooling for float LUT.
- **Risks:** Same as above.

### `sources/multimedia/ffmpeg/libavcodec/cbrt_tablegen.h`
- **Purpose:** Core LUT construction algorithm shared by table generators and dynamic-init paths.
- **Important symbols/config:** `CBRT(x)` macro (fixed/float), `AAC_RENAME(ff_cbrt_tableinit)`, in-place conversion from temp double LUT to final uint32 LUT.
- **Dependencies:** AAC rename macros, `cbrt_data.h`, `ff_cbrt_dbl_tableinit`.
- **Integration role:** Implements the actual table fill strategy.
- **Risks:** In-place overwrite logic depends on strict size/order assumptions (`static_assert`, reverse iteration).

### `sources/multimedia/ffmpeg/libavcodec/cbrt_tablegen_common.c`
- **Purpose:** Computes temporary odd-integer `(2n+1)^(4/3)` LUT used by final cbrt table init.
- **Important symbols/config:** `ff_cbrt_dbl_tableinit`, two-phase factorization loop.
- **Dependencies:** math `cbrt`, `LUT_SIZE/TMP_LUT_SIZE`.
- **Integration role:** Shared math kernel for both fixed and float table generation/init.
- **Risks:** Numerical consistency and host libm behavior can affect generated constants.

### `sources/multimedia/ffmpeg/libavcodec/cbrt_tablegen_template.c`
- **Purpose:** Standalone generator `main()` that writes cbrt table headers.
- **Important symbols/config:** `BUILD_TABLES 1`, `write_fileheader`, `WRITE_ARRAY`.
- **Dependencies:** FFmpeg tablegen utilities and `cbrt_tablegen_common.c`.
- **Integration role:** Produces hardcoded table source files used when `CONFIG_HARDCODED_TABLES`.
- **Risks:** Host-tool only; failures surface as build-time table issues.

### `sources/multimedia/ffmpeg/libavcodec/cbs.c`
- **Purpose:** Generic coded-bitstream framework implementation: context lifecycle, fragment/unit memory model, read/write/decompose/assemble flow, tracing, and utility read/write primitives.
- **Important symbols/config:** `ff_cbs_*` API implementations, `cbs_type_table`, fragment ops, unit cloning/writability, trace callbacks.
- **Dependencies:** codec-specific CBS backends (`cbs_*` types), AVBuffer/RefStruct, bitread/bitwrite infra.
- **Integration role:** Reusable infrastructure for multiple codecs (AV1/H26x/JPEG/MPEG2/VPx/APV/etc.).
- **Risks:** Complex ownership model (`data_ref`, `content_ref`) can leak/UAF if backend contracts are violated.

### `sources/multimedia/ffmpeg/libavcodec/cbs.h`
- **Purpose:** Public internal API for coded-bitstream framework.
- **Important symbols/config:** `CodedBitstreamContext`, `CodedBitstreamFragment`, `CodedBitstreamUnit`, read/write/trace/discard APIs.
- **Dependencies:** codec/packet/bitstream core headers.
- **Integration role:** Contract layer between generic CBS core and callers/backends.
- **Risks:** Users must honor initialization/reset/reference semantics; API is low-level and stateful.

### `sources/multimedia/ffmpeg/libavcodec/cbs_apv.c`
- **Purpose:** CBS backend for APV bitstreams: split access units into PBUs, parse/write PBU payloads, reassemble fragments.
- **Important symbols/config:** `cbs_apv_split_fragment`, `cbs_apv_read_unit`, `cbs_apv_write_unit`, `cbs_apv_assemble_fragment`, `ff_cbs_type_apv`.
- **Dependencies:** CBS core (`cbs.c`), APV syntax template-generated read/write functions, APV constants/types.
- **Integration role:** Codec-specific adapter plugging APV into generic CBS framework.
- **Risks:** Size/accounting validation is critical (PBU length fields, metadata payload sizes, tile references).

### `sources/multimedia/ffmpeg/libavcodec/cbs_apv.h`
- **Purpose:** APV raw syntax structure definitions used by CBS APV parser/writer.
- **Important symbols/config:** `APVRaw*` structs for PBU header, frame/tile info, metadata payload unions, `CodedBitstreamAPVContext`.
- **Dependencies:** `apv.h`, AVBuffer refs.
- **Integration role:** In-memory schema for decomposed APV syntax elements.
- **Risks:** Fixed max array limits (`CBS_APV_MAX_*`, `APV_MAX_TILE_COUNT`) require strict bounds enforcement in parser.

### `sources/multimedia/ffmpeg/libavcodec/cbs_apv_syntax_template.c`
- **Purpose:** Macro-templated APV syntax read/write routines shared between parse and serialize builds.
- **Important symbols/config:** `FUNC(frame/header/tile/metadata...)`, `u/ub/fixed` syntax macros, inferred/default field checks, payload-specific metadata handlers.
- **Dependencies:** Included twice by `cbs_apv.c` under `READ`/`WRITE` macro regimes.
- **Integration role:** Single-source-of-truth for APV bitstream syntax in CBS backend.
- **Risks:** Template macro layer is dense; subtle macro misuse can desync read/write symmetry or range checks.


