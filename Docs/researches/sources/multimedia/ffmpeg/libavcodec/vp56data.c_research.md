# Research: sources/multimedia/ffmpeg/libavcodec/vp56data.c

Source group: `group-023396-9aa21f87e9c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/vp4data.h`
- Purpose: Static VP4 decoder data tables (quant/dequant, loop-filter thresholds, block-pattern VLCs, motion-vector VLCs, and large bias tables).
- Important symbols/configuration: `vp4_generic_dequant`, `vp4_y_dc_scale_factor`, `vp4_uv_dc_scale_factor`, `vp4_ac_scale_factor`, `vp4_filter_limit_values`, `vp4_block_pattern_vlc`, `vp4_mv_vlc`, `vp4_bias`.
- Dependencies: `<stdint.h>` only; consumed by VP4 decode logic elsewhere.
- Integration role: Provides all entropy/dequant constants so VP4 bitstream parsing and coefficient reconstruction stay table-driven.
- Risks: Any table corruption/misalignment with bitstream spec causes silent decode drift; large hardcoded tables are hard to audit; no local validation here.
- Study notes: Map each table to the exact parser stage (header, MV, coeff, in-loop filter) before modifying anything; treat as spec constants.

### `sources/multimedia/ffmpeg/libavcodec/vp5.c`
- Purpose: VP5-specific decoder layer built on common VP56 core.
- Important symbols/configuration: `vp5_parse_header`, `vp5_parse_vector_adjustment`, `vp5_parse_vector_models`, `vp5_parse_coeff_models`, `vp5_parse_coeff`, `vp5_default_models_init`, `vp5_decode_init`, `ff_vp5_decoder`.
- Dependencies: `vp56.h`/`vp56data.h` common framework, `vp5data.h` VP5 tables, `vpx_rac.h` range coder, FFmpeg codec APIs.
- Integration role: Registers VP5 callback set into `VP56Context` so generic `ff_vp56_decode_frame` can drive VP5 decoding.
- Risks: Header parsing is strict on dimensions/render sizes; malformed streams can fail early; coeff parser depends heavily on context state (`coeff_ctx`, `above_blocks`) correctness.
- Study notes: Trace callback wiring in `vp5_decode_init` first, then follow header -> model updates -> macroblock coeff parse.

### `sources/multimedia/ffmpeg/libavcodec/vp56.c`
- Purpose: Shared VP5/VP6 decode engine (frame orchestration, MB decode/render, MC, dequant, concealment, resize/realloc).
- Important symbols/configuration: `ff_vp56_init_dequant`, MB type/model parsing, `vp56_mc`, `vp56_render_mb`, `ff_vp56_decode_frame`, `ff_vp56_decode_mbs`, `ff_vp56_init_context`, `ff_vp56_free_context`.
- Dependencies: FFmpeg frame/buffer APIs, `vpx_rac`, `vp56data`, multiple DSP modules (`vp3dsp`, `hpeldsp`, `videodsp`, `h264chroma`, vp5/vp6 DSP).
- Integration role: Central runtime; codec-specific files (vp5/vp6) only provide parsers/models/filters via function pointers.
- Risks: Complex stateful pipeline (stride flipping, interlace path, alpha parallel path, concealment) is regression-prone; realloc path in `vp56_size_changed` is critical; decode damage handling may discard full frame.
- Study notes: Best reading order is `ff_vp56_decode_frame` -> `ff_vp56_decode_mbs` -> `vp56_decode_mb` -> `vp56_render_mb` -> `vp56_mc`.

### `sources/multimedia/ffmpeg/libavcodec/vp56.h`
- Purpose: Shared VP56 interface/types/context definition for VP5/VP6 decoders.
- Important symbols/configuration: enums `VP56Frame`, `VP56mb`; structs `VP56Context`, `VP56Model`, `VP56mv`; callback typedefs; inline RAC helpers `vp56_rac_gets`, `vp56_rac_gets_nn`, `vp56_rac_get_tree`.
- Dependencies: FFmpeg codec/DSP headers, `vpx_rac.h`, `get_bits.h`.
- Integration role: Contract between common engine (`vp56.c`) and codec-specific implementations (`vp5.c`, `vp6.c`).
- Risks: `VP56Context` is dense and multiplexes VP5/VP6/alpha/Huffman state; wrong field usage across codecs can cause subtle corruption.
- Study notes: Treat callback fields and model fields as the extension seam; separate “VP5-only” and “VP6-only” members when reasoning.

### `sources/multimedia/ffmpeg/libavcodec/vp56data.c`
- Purpose: Common VP56 constant data and decoding trees.
- Important symbols/configuration: block/plane maps (`ff_vp56_b2p`, `ff_vp56_b6to4`), coeff parse tables, MB type stats and trees, dequant tables, filter thresholds, predictor offsets.
- Dependencies: `vp56data.h`.
- Integration role: Supplies canonical constants used by both `vp5.c` and `vp6.c` via `vp56.c`.
- Risks: Tree/table value changes can break entropy parsing or MB type decisions globally.
- Study notes: Cross-reference each table with callsites in `vp56.c`, `vp5.c`, `vp6.c` before altering.

### `sources/multimedia/ffmpeg/libavcodec/vp56data.h`
- Purpose: Declarations for shared VP56 constants/trees.
- Important symbols/configuration: `extern` declarations for all tables used in VP56 pipeline.
- Dependencies: `<stdint.h>`, `vp56.h`.
- Integration role: Stable include boundary so multiple translation units share one data definition (`vp56data.c`).
- Risks: Signature/shape mismatches vs `vp56data.c` would be compile-time or, if type-compatible but wrong rank, logic bugs.
- Study notes: Keep declaration dimensions exact; this header is the schema for VP56 tables.

### `sources/multimedia/ffmpeg/libavcodec/vp56dsp.h`
- Purpose: VP5/VP6 DSP interface declarations.
- Important symbols/configuration: `VP5DSPContext` edge-filter function pointers, `VP6DSPContext` diagonal filter pointer, init APIs (`ff_vp5dsp_init`, `ff_vp6dsp_init`, `ff_vp6dsp_init_x86`).
- Dependencies: stdint/stddef only.
- Integration role: Abstracts architecture-specific DSP from decode logic; `vp56.c`/`vp6.c` call through these pointers.
- Risks: Incorrect function pointer setup impacts visual quality/correctness; ABI mismatch across C/asm implementations would be severe.
- Study notes: Verify init coverage per architecture when debugging filter differences.

### `sources/multimedia/ffmpeg/libavcodec/vp5data.h`
- Purpose: VP5-specific static modeling and probability tables.
- Important symbols/configuration: `vp5_coeff_groups`, `vp5_vmc_pct`, `vp5_dccv_pct`, `vp5_ract_pct`, linear-combination tables `vp5_dccv_lc`/`vp5_ract_lc`, `vp5_coord_div`.
- Dependencies: `<stdint.h>`.
- Integration role: Drives VP5 vector/coeff model adaptation and context-mapped probabilities in `vp5.c`.
- Risks: Dense numeric tables are difficult to validate manually; subtle numeric edits can degrade decode determinism.
- Study notes: Focus on how `vp5_parse_coeff_models` consumes LC tables to derive `coeff_dcct`/`coeff_acct`.

### `sources/multimedia/ffmpeg/libavcodec/vp5dsp.c`
- Purpose: C implementation of VP5 deblocking edge filters and DSP init.
- Important symbols/configuration: macro-generated `vp5_edge_filter_hor/ver`, core shaping function `vp5_adjust`, `ff_vp5dsp_init`.
- Dependencies: `vp56dsp.h`, `libavutil/common.h`, clipping helpers.
- Integration role: Provides VP5-specific loop-filter functions used by `vp56_deblock_filter` in VP56 common path.
- Risks: Arithmetic/clip behavior directly affects artifact suppression; macro-generated code can obscure mistakes.
- Study notes: Validate against reference clips when changing `vp5_adjust`; tiny math changes are visible.

### `sources/multimedia/ffmpeg/libavcodec/vp6.c`
- Purpose: VP6/VP6F/VP6A-specific decoder logic layered on VP56 core, including optional Huffman coeff path and VP6 interpolation filters.
- Important symbols/configuration: `vp6_parse_header`, `vp6_parse_coeff(_huffman)`, `vp6_parse_coeff_models`, `vp6_parse_vector_adjustment`, `vp6_filter`, init/free paths, codec registrations `ff_vp6_decoder`, `ff_vp6f_decoder`, `ff_vp6a_decoder`.
- Dependencies: VP56 core/data, VP6 tables (`vp6data.h`), Huffman/VLC utilities, bitreader, DSP contexts.
- Integration role: Supplies VP6 callbacks/models/filter to shared `ff_vp56_decode_frame`; handles codec variants and alpha mode.
- Risks: Dual entropy paths (range coder vs Huffman) increase complexity; header parsing controls many branches (size change, coeff stream separation, filter mode); alpha/context coupling can fail on reconfiguration.
- Study notes: Start with header parse branching, then study coeff model updates, then compare Huffman and non-Huffman coeff decode flows.

### `sources/multimedia/ffmpeg/libavcodec/vp6data.h`
- Purpose: VP6-specific constants for vector models, coeff reorder/run/AC/DC probabilities, filter kernels, trees, and coord scaling.
- Important symbols/configuration: `vp6_def_*` model tables, `vp6_coeff_reorder_pct`, `vp6_runv_pct`, `vp6_ract_pct`, `vp6_block_copy_filter`, `vp6_pcr_tree`, `vp6_huff_*_map`, `vp6_coord_div`.
- Dependencies: `<stdint.h>`, `vp56.h`.
- Integration role: Static specification backing VP6 parsing, filtering, and Huffman tree generation in `vp6.c`.
- Risks: Filter/kernel table mistakes manifest as quality artifacts; Huffman map/table mismatch breaks coeff decoding.
- Study notes: Pair each table with exact consumer function (`vp6_filter`, `vp6_build_huff_tree`, coeff parsers) to keep mental model manageable.

### `sources/multimedia/ffmpeg/libavcodec/vp6dsp.c`
- Purpose: Baseline C implementation of VP6 diagonal 4-tap filtering plus DSP init/arch override hook.
- Important symbols/configuration: `vp6_filter_diag4_c`, `ff_vp6dsp_init` with optional `ff_vp6dsp_init_x86`.
- Dependencies: `vp56dsp.h`, `libavutil/common.h`.
- Integration role: Implements the `VP6DSPContext::vp6_filter_diag4` callback used by VP6 motion compensation filter path.
- Risks: Filtering arithmetic correctness is critical for interpolation fidelity; architecture override must stay behavior-compatible with C reference.
- Study notes: Use this C path as the correctness baseline when validating optimized SIMD implementations.

