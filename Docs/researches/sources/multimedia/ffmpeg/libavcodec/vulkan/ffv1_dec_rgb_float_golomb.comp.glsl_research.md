# Research: sources/multimedia/ffmpeg/libavcodec/vulkan/ffv1_dec_rgb_float_golomb.comp.glsl

Source group: `group-023469-516a3c6b4254`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/Makefile`
- **Purpose:** Registers Vulkan shader SPIR-V object files for APV, FFV1 (enc/dec, RGB/float/golomb variants), ProRes, ProRes RAW, and DPX paths.
- **Important config:** `OBJS-$(CONFIG_...)` gates compilation by codec feature flags; `clean::` removes generated Vulkan objects via `$(CLEANSUFFIXES)`.
- **Dependencies:** Tied to FFmpeg’s configure-time `CONFIG_*` symbols and build system’s shader compilation rules.
- **Integration role:** Build-time switchboard that determines which GPU codec pipelines are available in `libavcodec`.
- **Risks/study notes:** Mis-set `CONFIG_*` silently drops shader variants; check feature matrix against runtime codec registration.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/apv_decode.comp.glsl`
- **Purpose:** Entropy-decodes APV tile bitstreams into 8x8 transform coefficients written into `dst` images.
- **Important symbols/config:** `apv_read_vlc`, `decode_block`, zigzag table, DC/AC adaptive state (`prev_dc`, `prev_k_dc`, `prev_1st_ac_level`), tile metadata buffers.
- **Dependencies:** `common.glsl` bitreader (`GetBitContext`, `get_bits/show_bits/skip_bits`), push constants (`tile_data`, `tile_count`, chroma subsampling).
- **Integration role:** First APV decode pass; produces coefficient planes consumed by `apv_idct`.
- **Risks/study notes:** Error cases early-return per block (partial decode); relies on pre-cleared destination for zero coefficients; tile bounds/bitstream correctness are critical.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/apv_idct.comp.glsl`
- **Purpose:** Applies dequantization and inverse DCT to APV coefficient planes, writing reconstructed pixels in-place.
- **Important symbols/config:** `apv_level_scale`, per-tile QP lookup (`tile_qp`), `bit_depth`, workgroup block packing (`APV_BLOCKS_PER_WG`), `sign_extend`.
- **Dependencies:** `common.glsl` utilities and `dct.glsl` (`idct8`, `idct_scale`, shared `blocks`).
- **Integration role:** Second APV pass after entropy decode; turns coeff buffers into final sample values.
- **Risks/study notes:** Tile search is linear (`while` over `tile_col/tile_row`) per block; tile-boundary behavior is noted as odd in-code; precision/clamp behavior depends on `bit_depth`.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/common.glsl`
- **Purpose:** Core Vulkan GLSL utility layer: type extensions, buffer-reference helpers, endian helpers, bit put/get contexts, alignment helpers.
- **Important symbols/config:** `layout(local_size_*_id=253..255)`, typed buffer refs (`u8buf`, `u16buf`, ...), `PutBitContext`, `GetBitContext`, `LOAD64/RELOAD32` macros, optional `GET_BITS_SMEM`.
- **Dependencies:** Requires many Vulkan GLSL extensions (8/16-bit storage, scalar layout, buffer reference, memory semantics).
- **Integration role:** Foundational include across nearly all codec shaders (entropy coding, bit IO, arithmetic helpers).
- **Risks/study notes:** Low-level macros are performance-sensitive and easy to misuse (alignment, endian, reload conditions); OOB safety depends on callers’ bitstream length discipline.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/dct.glsl`
- **Purpose:** Shared FDCT/IDCT math kernels (8-point) with Chen-factorization-based inverse transform.
- **Important symbols/config:** Spec constants `nb_blocks`, `nb_components`, per-coefficient `idct_scale` as spec constants, shared scratch `blocks`.
- **Dependencies:** Requires `GL_EXT_spec_constant_composites`; consumed by APV/ProRes/ProRes RAW shaders.
- **Integration role:** Reusable transform backend for multiple codec pipelines.
- **Risks/study notes:** Numeric constants and scale factors must stay consistent with codec normalization assumptions; shared-memory layout padding avoids bank conflicts.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/dpx_copy.comp.glsl`
- **Purpose:** Copies DPX pixel components from 8/16/32-bit source buffers into one or multiple output images.
- **Important symbols/config:** Spec constants `big_endian`, `type_bits`; push constants (`bits_per_comp`, `nb_comp`, `nb_images`, `shift`); per-component `fmt_lut` for multi-image mapping.
- **Dependencies:** `common.glsl` (`align`, byte-reverse helpers).
- **Integration role:** DPX decode path for unpacked formats where direct component reads are enough.
- **Risks/study notes:** Push constants `stride/need_align/padded_10bit` are present but not used here; line size and offset math must match host-side packing assumptions.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/dpx_unpack.comp.glsl`
- **Purpose:** Unpacks packed DPX bitfields (notably packed 10-bit) from 32-bit words into output images.
- **Important symbols/config:** Spec constants `big_endian`, `packed_10bit`; parsers `parse_packed10_in_32` and generic `parse_packed_in_32`.
- **Dependencies:** `common.glsl` for endian and bit ops.
- **Integration role:** DPX decode path for packed-word formats before downstream image consumption.
- **Risks/study notes:** Bit/line-size arithmetic is delicate; behavior depends on precise `bits_per_comp/nb_comp/need_align`; incorrect host-side stride metadata causes channel corruption.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/ffv1_common.glsl`
- **Purpose:** Shared FFV1 codec logic for prediction contexts, slice model, quant table lookup, chroma/RGB handling, and linecache.
- **Important symbols/config:** Large set of spec constants (version, colorspace, planes, remap, context model), `SliceContext`, `get_slice_bits`, `get_pred`, `linecache_*`, `quant_table`.
- **Dependencies:** `rangecoder.glsl` always; `ffv1_vlc.glsl` under `GOLOMB`; `common.glsl` primitives.
- **Integration role:** Central behavior layer used by FFV1 setup/reset/encode/decode variants.
- **Risks/study notes:** Heavy compile-time branching (`RGB`, `FLOAT`, `ENCODE`, `DECODE`, `GOLOMB`) creates many behavioral combinations; context/index correctness is key to bitstream compatibility.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/ffv1_dec.comp.glsl`
- **Purpose:** Main FFV1 decode kernel for slice payloads, with arithmetic-coder or golomb path, plus RGB transform/float remap support.
- **Important symbols/config:** `decode_line` variants, `decode_slice`, optional `writeout_rgb`, `slice_status` overread checks, `slice_offsets`, state buffers.
- **Dependencies:** `common.glsl`, `ffv1_common.glsl`; optionally `ffv1_vlc` via `GOLOMB`; range coder state from `rangecoder.glsl`.
- **Integration role:** Core decode execution stage after `ffv1_dec_setup` and `ffv1_dec_reset`.
- **Risks/study notes:** Synchronization/barriers and shared state updates are correctness-critical; RGB/float path complexity raises regression risk; overread handling reports but does not repair bad streams.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/ffv1_dec_golomb.comp.glsl`
- **Purpose:** Builds golomb-coded FFV1 decode variant.
- **Important symbols/config:** Defines `GOLOMB` then includes `ffv1_dec.comp.glsl`.
- **Dependencies:** Inherits all from base decode shader.
- **Integration role:** Selects VLC/golomb entropy path for FFV1 decode.
- **Risks/study notes:** Variant behavior is macro-driven; host must bind golomb-compatible state buffers.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/ffv1_dec_reset.comp.glsl`
- **Purpose:** Initializes per-slice entropy state (range-coder or VLC state structs) for FFV1 decode.
- **Important symbols/config:** `key_frame`, `slice_reset_contexts`, `context_count`, `plane_state_size`, `PS_SHIFT`.
- **Dependencies:** `common.glsl`, `ffv1_common.glsl`; optional `GOLOMB` selects `VlcState` initialization.
- **Integration role:** Required pre-pass before decode on slices that need state reset.
- **Risks/study notes:** Conditional skip on non-key/non-reset slices preserves history; incorrect reset policy can desync decoding across frames.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/ffv1_dec_reset_golomb.comp.glsl`
- **Purpose:** Golomb reset variant wrapper.
- **Important symbols/config:** Defines `GOLOMB` and includes reset shader.
- **Dependencies:** Same as base reset.
- **Integration role:** Initializes `VlcState` buffers for golomb decode mode.
- **Risks/study notes:** Must match decode variant exactly.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/ffv1_dec_rgb.comp.glsl`
- **Purpose:** FFV1 decode variant that emits RGB output images.
- **Important symbols/config:** Binds `dst` at set1/binding5, defines `RGB`, includes base decode shader.
- **Dependencies:** Base decode stack plus formatted image load extension.
- **Integration role:** RGB decode pipeline specialization.
- **Risks/study notes:** Channel swizzle/`fmt_lut` and planar-vs-packed output handling are easy integration failure points.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/ffv1_dec_rgb_float.comp.glsl`
- **Purpose:** RGB + float decode variant with float remap table usage.
- **Important symbols/config:** Defines `FLOAT` and `RGB`, writes to `image2D dst[]`.
- **Dependencies:** Base decode plus float-map buffer path.
- **Integration role:** Handles floating-point FFV1 RGB decode workflows.
- **Risks/study notes:** Float16/float32 reinterpret paths depend on `c_bits`; incorrect remap tables produce invalid pixel values.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/ffv1_dec_rgb_float_golomb.comp.glsl`
- **Purpose:** Combined golomb + RGB + float decode specialization.
- **Important symbols/config:** Defines `GOLOMB`, `FLOAT`, `RGB`, includes base decode.
- **Dependencies:** Inherits all corresponding variant dependencies.
- **Integration role:** Max-feature FFV1 decode variant for specific stream profiles.
- **Risks/study notes:** Highest variant complexity; host-side pipeline selection/bindings must be exact.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/ffv1_dec_rgb_golomb.comp.glsl`
- **Purpose:** RGB decode with golomb entropy.
- **Important symbols/config:** `#define GOLOMB` + include `ffv1_dec_rgb.comp.glsl`.
- **Dependencies:** Same as RGB decode plus golomb state.
- **Integration role:** RGB output path for golomb-coded FFV1.
- **Risks/study notes:** Must use golomb reset/setup sequence.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/ffv1_dec_setup.comp.glsl`
- **Purpose:** Parses FFV1 slice headers, initializes `SliceContext`, optional remap table decode, optional CRC and overread status.
- **Important symbols/config:** `decode_slice_header`, `decode_remap`, `hdr_sym`, `crc_ieee`, `slice_offsets`, `slice_status`, optional `fltmap`.
- **Dependencies:** `common.glsl`, `ffv1_common.glsl`, range coder tables.
- **Integration role:** Mandatory setup stage before decode/reset, feeding per-slice metadata and coder states.
- **Risks/study notes:** Header validation guards many invalid cases; remap decode is complex and can early-abort per plane; CRC cost scales with slice size.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/ffv1_enc.comp.glsl`
- **Purpose:** Main FFV1 encode kernel for arithmetic or golomb modes, including optional RGB transform and float mapping.
- **Important symbols/config:** `encode_line`, `encode_slice`, `finalize_slice`, optional PCM mode, optional `GOLOMB` bit-writer path, CRC append.
- **Dependencies:** `common.glsl`, `ffv1_common.glsl`, `rangecoder.glsl`, optional `ffv1_vlc.glsl`.
- **Integration role:** Core per-slice encoder pass after setup/reset and optional pre-analysis kernels.
- **Risks/study notes:** Entropy state updates across lanes require barriers; bytestream size and `slice_size_max` constraints are critical; variant macro matrix is large.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/ffv1_enc_golomb.comp.glsl`
- **Purpose:** Golomb FFV1 encoder variant.
- **Important symbols/config:** Defines `PB_UNALIGNED` and `GOLOMB`, includes base encoder.
- **Dependencies:** Golomb VLC path and unaligned bit put support from `common.glsl`.
- **Integration role:** Alternative entropy mode for FFV1 encoding.
- **Risks/study notes:** `PB_UNALIGNED` changes write behavior/alignment expectations; must match decoder variant.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/ffv1_enc_rct_search.comp.glsl`
- **Purpose:** Searches per-slice reversible color transform coefficients minimizing local prediction residual distance.
- **Important symbols/config:** `rct_y_coeff` candidate table, `score_mode` atomics, `coeff_search`, `transform_sample`.
- **Dependencies:** `common.glsl`, `ffv1_common.glsl`, source image bindings.
- **Integration role:** Optional pre-pass used when `rct_search` is enabled for RGB encode quality/bitrate tradeoff.
- **Risks/study notes:** Shared-score initialization assumptions are implicit; atomic contention and predictor approximation may affect determinism/perf.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/ffv1_enc_remap.comp.glsl`
- **Purpose:** Builds per-slice float-value presence maps (`fltmap`) for remap/histogram coding in float RGB workflows.
- **Important symbols/config:** `load_fltmap`, atomic marking of float16 bit patterns, slice-coordinate partitioning.
- **Dependencies:** `common.glsl`, `ffv1_common.glsl`, float `image2D src[]`.
- **Integration role:** Precompute stage consumed by encode setup/encode for float remap modes.
- **Risks/study notes:** Clears only first 32768 entries though table is 65536; correctness depends on expected reduced domain or later overwrite behavior.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/ffv1_enc_reset.comp.glsl`
- **Purpose:** Initializes per-slice encoder state buffers (range or golomb VLC states).
- **Important symbols/config:** `context_model`, `context_count`, `plane_state_size`, `PS_SHIFT`.
- **Dependencies:** `common.glsl`, `ffv1_common.glsl`, optional `GOLOMB`.
- **Integration role:** Required before slice encoding begins.
- **Risks/study notes:** Uses encoder-selected context model globally; mismatch with decoder expectation can break stream compatibility.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/ffv1_enc_reset_golomb.comp.glsl`
- **Purpose:** Golomb reset wrapper for FFV1 encoder.
- **Important symbols/config:** Defines `GOLOMB`, includes encoder reset shader.
- **Dependencies:** Same as reset base.
- **Integration role:** Initializes `VlcState` for golomb encoding.
- **Risks/study notes:** Must be paired with golomb encode/decode paths.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/ffv1_enc_rgb.comp.glsl`
- **Purpose:** RGB encoder variant using temporary image plane for transformed components.
- **Important symbols/config:** Binds `tmp` image, defines `RGB`, includes base encoder.
- **Dependencies:** Base encoder stack and formatted image extension.
- **Integration role:** RGB-specialized FFV1 encode pipeline.
- **Risks/study notes:** Temporary image layout/format must match expected per-component access patterns.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/ffv1_enc_rgb_float.comp.glsl`
- **Purpose:** RGB float encoder variant.
- **Important symbols/config:** Defines `FLOAT` + `RGB`; uses same temp image route.
- **Dependencies:** Base encoder and float remap resources.
- **Integration role:** Encodes float RGB inputs into FFV1.
- **Risks/study notes:** Float16 conversion/remap consistency with decode path is essential.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/ffv1_enc_rgb_golomb.comp.glsl`
- **Purpose:** RGB golomb encoder specialization.
- **Important symbols/config:** Defines `PB_UNALIGNED`, `GOLOMB`, includes RGB encoder.
- **Dependencies:** Combines RGB and golomb requirements.
- **Integration role:** FFV1 RGB encoding for golomb streams.
- **Risks/study notes:** Alignment and variant matching risk as in other golomb wrappers.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/ffv1_enc_setup.comp.glsl`
- **Purpose:** Initializes slice contexts and writes FFV1 frame/slice headers for encoding; optional remap histogram header coding.
- **Important symbols/config:** `init_slice`, `write_slice_header`, `encode_histogram_remap`, `write_frame_header`, `NB_CONTEXTS=2`.
- **Dependencies:** `common.glsl`, `ffv1_common.glsl`, range coder routines.
- **Integration role:** First encode-stage kernel; prepares per-slice coder start positions and metadata used by later passes.
- **Risks/study notes:** Header symbol semantics tightly coupled to FFV1 version/micro_version; remap coding depends on prior `fltmap` population.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/ffv1_vlc.glsl`
- **Purpose:** Adaptive Golomb/VLC state machine for FFV1 GOLOMB mode (encode and decode helpers).
- **Important symbols/config:** `VlcState`, `update_vlc_state`, `get_vlc_symbol`, `read_vlc_symbol`, `set_sr/ur_golomb`.
- **Dependencies:** Uses `GetBitContext` and utility macros from `common.glsl`.
- **Integration role:** Entropy backend for GOLOMB FFV1 shader variants.
- **Risks/study notes:** `k` derivation loop and state updates are sensitive to overflow/range assumptions; any mismatch between encoder/decoder state update logic breaks bitstream decode.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/prores_idct.comp.glsl`
- **Purpose:** ProRes decode inverse-quant + IDCT pass, converting coefficient images to final pixel samples.
- **Important symbols/config:** `interlaced` spec constant, `quant_idx`, `qmat`, `depth`, `bottom_field`, `get_px/put_px`.
- **Dependencies:** `common.glsl`, `dct.glsl`.
- **Integration role:** Second stage after `prores_vld` entropy/scanning decode.
- **Risks/study notes:** Interlaced coordinate remap must stay consistent across passes; quant scaling and normalization constants must match spec behavior.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/prores_ks_alpha_data.comp.glsl`
- **Purpose:** Extracts/normalizes alpha plane samples into ProRes-KS slice coefficient storage.
- **Important symbols/config:** `SliceData.coeffs[3]`, `alpha_bits`, `max_mbs_per_slice`, `edge_mps_table`.
- **Dependencies:** Direct image input; no `common.glsl`.
- **Integration role:** Optional alpha pre-pass in ProRes-KS encoder pipeline.
- **Risks/study notes:** Edge-slice macroblock repartition logic is nontrivial; alpha 8/16 conversion rules must match encoder expectations.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/prores_ks_encode_slice.comp.glsl`
- **Purpose:** Final ProRes-KS bitstream emission per slice/plane (DC/AC VLC and optional alpha coding), writes slice headers and seek table entries.
- **Important symbols/config:** `SliceData`, `SliceScore`, `encode_dcs`, `encode_acs`, `encode_alpha_plane`, `PutBitContext`, quant tables.
- **Dependencies:** `common.glsl` bit writer helpers; upstream filled `slices` and `scores`.
- **Integration role:** Terminal encode stage after quant decision and coefficient prep.
- **Risks/study notes:** Bit packing and per-plane offsets must stay exact; slice header/size bookkeeping errors can corrupt entire frame access.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/prores_ks_estimate_slice.comp.glsl`
- **Purpose:** Estimates bits and distortion per slice/plane/quant to support quant selection and bitrate budgeting.
- **Important symbols/config:** `estimate_dcs/acs`, alpha estimator, `sum_of_planes` subgroup reductions, `overquant` search.
- **Dependencies:** `common.glsl`, quant tables, `SliceData`/`SliceScore`.
- **Integration role:** Analysis stage feeding trellis quant selection.
- **Risks/study notes:** Estimator-model mismatch vs real encoder can mis-predict budget; subgroup logic assumes invocation layout aligned with `num_planes`.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/prores_ks_slice_data.comp.glsl`
- **Purpose:** Computes FDCT and scan-order-swizzled coefficients from input planes into per-slice buffers.
- **Important symbols/config:** `fdct8`, progressive/interlaced scan tables, edge slice handling, `pictures_per_frame`, `bits_per_sample`.
- **Dependencies:** `common.glsl`, `dct.glsl`.
- **Integration role:** First major data-generation stage for ProRes-KS encoding.
- **Risks/study notes:** Complex coordinate mapping for edge/interlaced cases; swizzle layout must match later bit-estimation/encoding readers.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/prores_ks_trellis_node.comp.glsl`
- **Purpose:** Runs slice-row trellis optimization to pick quant per slice under bitrate budget and compute output buffer starts/frame size.
- **Important symbols/config:** `TrellisNode`, `find_slice_quant`, `force_quant`, `bits_per_mb`, `scores[].quant/buf_start`.
- **Dependencies:** `SliceScore` output from estimator.
- **Integration role:** Decision-and-layout stage between estimation and final encode.
- **Risks/study notes:** Dynamic programming width fixed to 16 quant slots; assumptions on quant range and subgroup sizing must hold.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/prores_raw_decode.comp.glsl`
- **Purpose:** Entropy-decodes ProRes RAW tile data into coefficient image representation.
- **Important symbols/config:** Tile metadata (`TileData`), codebook tables (`dc_cb/ac_cb/rn_cb/ln_cb`), `get_value`, `read_dc_vals/read_ac_vals`.
- **Dependencies:** `common.glsl` with `GET_BITS_SMEM` bitreader mode.
- **Integration role:** First pass of ProRes RAW decode; output consumed by `prores_raw_idct`.
- **Risks/study notes:** Custom codebook logic and bitreader assumptions are fragile; left-bits checks prevent some overread but malformed streams can still produce partial tiles.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/prores_raw_idct.comp.glsl`
- **Purpose:** Dequantizes, applies IDCT, and linearization curve mapping for ProRes RAW decoded coefficients.
- **Important symbols/config:** Scan map, shared `qmat_buf` and `lin_curve_buf`, bias/clamp to 16-bit domain, per-component block layout.
- **Dependencies:** `common.glsl`, `dct.glsl`, tile metadata from frame buffer.
- **Integration role:** Second ProRes RAW pass converting coefficients to final raw sample output.
- **Risks/study notes:** Curve interpolation and signed-to-unsigned bias must match reference decoder; border-tile checks avoid invalid block writes.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/prores_vld.comp.glsl`
- **Purpose:** ProRes entropy decode + inverse scan into coefficient images; also extracts per-MB quant indices.
- **Important symbols/config:** DC/AC codebooks, progressive/interlaced scan tables, slice header parsing, `decode_comp`, `decode_alpha`.
- **Dependencies:** `common.glsl` bitreader and image helpers; push constants for frame/slice geometry.
- **Integration role:** Primary ProRes decode front-end before `prores_idct`.
- **Risks/study notes:** Slice geometry derivation for variable-width edge slices is complex; alpha/header edge cases (e.g., grayscale extension) are explicitly handled but remain integration-sensitive.

### `sources/multimedia/ffmpeg/libavcodec/vulkan/rangecoder.glsl`
- **Purpose:** FFV1 arithmetic range coder implementation for both encode and decode, including renormalization and termination.
- **Important symbols/config:** `RangeCoder`, shared `rc_state`, `put_rac/get_rac` families, `rac_init(_dec)`, `rac_terminate`, `MAX_OVERREAD`.
- **Dependencies:** `zero_one_state` probability table buffer; `slice_data` pointer provided by including shaders.
- **Integration role:** Core entropy engine for non-golomb FFV1 shaders (setup/enc/dec).
- **Risks/study notes:** Two renorm implementations (`FULL_RENORM` vs fast path) have different edge behavior; byte-outstanding handling is subtle and easy to break when refactoring.

