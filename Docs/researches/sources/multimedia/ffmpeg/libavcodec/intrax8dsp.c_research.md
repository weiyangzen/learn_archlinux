# Research: sources/multimedia/ffmpeg/libavcodec/intrax8dsp.c

Source group: `group-023344-0bbb86ac44b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/intrax8.c`
- **Purpose:** Implements IntraX8 (J-frame) decoding used by WMV2/VC-1 intra blocks: VLC selection/decoding, spatial prediction, inverse transform path, and optional loop filtering.
- **Important symbols/config:** `ff_intrax8_common_init/end`, `ff_intrax8_decode_picture`; static VLC banks (`j_ac_vlc`, `j_dc_vlc`, `j_orient_vlc`); quant split at `quant < 13`; `prediction_table`; orientation/scantable LUT bit-packing constants.
- **Dependencies:** `get_bits`, VLC helpers, `wmv2dsp` IDCT permutation, `intrax8dsp` spatial compensation/filter callbacks, `blockdsp`, WMV scantables.
- **Integration role:** Shared helper called by parent WMV2/VC-1 decoders for full-picture IntraX8 decode; writes into `MPVPicture` frame planes and qscale table.
- **Risks:** Very brittle bitstream logic (many magic LUTs/constants); error path returns `0` while exposing failure via `mb_x/mb_y` progress, which is easy to misuse; comments note IDCT +/-1 sensitivity; heavy reliance on correct edge/orientation state.
- **Study notes:** Trace `x8_decode_intra_mb()` end-to-end with one block, then `x8_get_prediction()`/`x8_setup_spatial_predictor()` interaction; verify how callers interpret partial decode via updated MB coordinates.

### `sources/multimedia/ffmpeg/libavcodec/intrax8.h`
- **Purpose:** Declares `IntraX8Context` and public lifecycle/decode APIs for shared IntraX8 usage.
- **Important symbols/config:** Context stores VLC table pointers, prediction buffers, DSP contexts, quant state, per-block state (`orient`, `est_run`, `flat_dc`, etc.).
- **Dependencies:** `blockdsp`, `idctdsp`, `intrax8dsp`, `wmv2dsp`, `mpegpicture`, `GetBitContext`.
- **Integration role:** Contract between codec frontends and `intrax8.c`; caller owns context + block memory and feeds frame/bitstream state.
- **Risks:** API docs mention `(quant, halfpq)` while implementation uses `(dquant, quant_offset)` naming/semantics; this can confuse maintainers if not cross-checked with call sites.
- **Study notes:** Map each context field to its write phase (init/frame/block) to avoid lifetime mistakes during refactors.

### `sources/multimedia/ffmpeg/libavcodec/intrax8dsp.c`
- **Purpose:** Pixel-domain helpers for IntraX8: edge sampling, 12 spatial prediction modes, and in-loop filtering.
- **Important symbols/config:** `x8_setup_spatial_compensation`, `spatial_compensation_0..11`, `x8_loop_filter`, `ff_intrax8dsp_init`.
- **Dependencies:** `libavutil` math/macros, unaligned copy helpers (`AV_COPY64U`).
- **Integration role:** Function table backend used by `intrax8.c` for predictor construction and post-block filtering.
- **Risks:** Border handling uses compact edge flags and packed scratch layout; easy to break with off-by-one changes; filter thresholds tied to quant and handcrafted heuristics.
- **Study notes:** Keep the area diagram nearby when reading; validate each prediction mode against source edge regions before optimizing.

### `sources/multimedia/ffmpeg/libavcodec/intrax8dsp.h`
- **Purpose:** Declares `IntraX8DSPContext` callback interface and initializer.
- **Important symbols/config:** Horizontal/vertical loop-filter callbacks, `spatial_compensation[12]`, `setup_spatial_compensation`.
- **Dependencies:** standard integer/ptrdiff headers.
- **Integration role:** Decouples core bitstream decode from pixel operations; allows arch-specific replacement if needed.
- **Risks:** Function signature mismatches would fail subtly at runtime; no versioning guard in struct layout.
- **Study notes:** Compare this interface with call sites in `intrax8.c` to understand required invariants (`scratchpad` format, edge flags).

### `sources/multimedia/ffmpeg/libavcodec/intrax8huf.h`
- **Purpose:** Static Huffman code-length/code tables for IntraX8 orientation/DC/AC coding.
- **Important symbols/config:** `x8_orient_*_table`, `x8_dc_quant_table`, `x8_ac_quant_table`, `MAX_*_VLC_BITS`.
- **Dependencies:** Consumed by `intrax8.c` via `ff_vlc_init_tables_from_lengths`.
- **Integration role:** Data source for runtime VLC construction (`x8_vlc_init`), split by quant regime and mode groups.
- **Risks:** Massive hand-maintained constants; accidental edits can silently corrupt decoding; high compile-time footprint.
- **Study notes:** Treat as spec data; verify table dimensions/indexing assumptions first (`[quant<13][group][select]`) before changing any decode logic.

### `sources/multimedia/ffmpeg/libavcodec/ipu_parser.c`
- **Purpose:** Lightweight frame parser for IPU streams, identifying frame boundaries via start code `0x1b0`.
- **Important symbols/config:** `IPUParseContext` wrapping `ParseContext`; `ipu_parse`; `ff_ipu_parser`.
- **Dependencies:** generic parser framework (`parser.h`, `parser_internal.h`), `ff_combine_frame`.
- **Integration role:** Feeds complete access units to decoder when input packets are not pre-framed.
- **Risks:** Single-marker framing assumption; malformed streams may force repeated combine buffering.
- **Study notes:** Confirm expected IPU framing in demuxers; parser is intentionally minimal and does not inspect picture headers.

### `sources/multimedia/ffmpeg/libavcodec/ituh263dec.c`
- **Purpose:** Core H.263/H.263+/related variants decoder logic: headers, resync/GOB parsing, MV decoding, macroblock/block reconstruction.
- **Important symbols/config:** VLC init (`ff_h263_decode_init_vlc`), `ff_h263_decode_picture_header`, `ff_h263_decode_mb`, `h263_decode_block`; feature flags (`umvplus`, `h263_aic`, `alt_inter_vlc`, `modified_quant`, `pb_frame`, `obmc`).
- **Dependencies:** `mpegvideo` framework, H.263/MPEG-4/RV10 helpers, VLC/RL tables, bitreader macros (with `UNCHECKED_BITSTREAM_READER`).
- **Integration role:** Main decode path used by H.263-family codecs inside FFmpeg’s MPEG-video infrastructure.
- **Risks:** Very complex conditional syntax paths; fallback hacks (e.g., alternate VLC retry); unchecked-reader mode increases need for strict boundary checks; many legacy corner-case code paths.
- **Study notes:** Start with `ff_h263_decode_picture_header()` then `ff_h263_decode_mb()` control flow by picture type; track which flags are latched at header vs per-MB.

### `sources/multimedia/ffmpeg/libavcodec/ituh263enc.c`
- **Purpose:** H.263/H.263+ encoder-side bitstream generation: headers, MB syntax, coefficient VLC/escape coding, MV coding, encoder registration/options.
- **Important symbols/config:** `ff_h263_get_mv_penalty`, `ff_h263_encode_motion`, `h263_encode_picture_header`, `h263_encode_mb`, `ff_h263_encode_init`; options (`umv`, `aiv`, `obmc`, `structured_slices`, `mb_info`).
- **Dependencies:** `mpegvideoenc`, H.263 tables/DSP, putbits API, static once-init for penalty/VLC helper tables.
- **Integration role:** Codec-specific layer plugged into generic MPV encoder core (`ff_mpv_encode_*` callbacks).
- **Risks:** Tight coupling to decoder syntax quirks; many mode-specific branches (H.263 vs H.263P vs FLV1); escape path correctness critical for interoperability.
- **Study notes:** Compare encoder header fields with decoder parsing logic to validate symmetry; inspect how `dquant` and AIC impact CBP and block coding.

### `sources/multimedia/ffmpeg/libavcodec/itut35.h`
- **Purpose:** Central constants for ITU-T T.35 country/provider codes used in metadata/SEI style payload identification.
- **Important symbols/config:** country codes (`CN/UK/US`) and provider IDs (HDR Vivid, Dolby, ATSC, AOM, SMPTE, etc.).
- **Dependencies:** none beyond preprocessor usage.
- **Integration role:** Shared identifier registry for codec modules that parse or emit T.35 payloads.
- **Risks:** Staleness or wrong numeric assignments would mislabel vendor payloads.
- **Study notes:** Keep aligned with standards/authority lists when adding providers.

### `sources/multimedia/ffmpeg/libavcodec/ivi.c`
- **Purpose:** Shared decode engine for Indeo Interactive (Indeo4/Indeo5): static/dynamic Huffman setup, plane/tile/band buffer management, block decode, MC, frame output.
- **Important symbols/config:** `ff_ivi_init_static_vlc`, `ff_ivi_dec_huff_desc`, `ff_ivi_init_planes`, `ff_ivi_init_tiles`, `ff_ivi_decode_frame`, `ff_ivi_decode_close`; static Huffman descriptors and RV maps.
- **Dependencies:** bitreader, VLC framework, `ivi_dsp` MC/transform routines, AVFrame allocation, image size checks.
- **Integration role:** Common backend called by Indeo4/5 specific frontends via function pointers in `IVI45DecContext`.
- **Risks:** High complexity around tile emptiness, inherited MVs/qdelta, and buffer switching; many bounds checks prevent OOB but paths are intricate; custom Huffman tables from bitstream are attack surface.
- **Study notes:** Follow decode order: pic header -> per-band header -> per-tile MB info -> per-block coeff decode; pay attention to restoration of corrected RV maps and buffer validity flags.

### `sources/multimedia/ffmpeg/libavcodec/ivi.h`
- **Purpose:** Shared type/constant contract for Indeo4/5 decoders.
- **Important symbols/config:** `IVI45DecContext`, `IVIBandDesc`, `IVITile`, `IVIMbInfo`, `IVIHuff*`, `RVMapDesc`; macros for tile/MB counts and signed-value conversion.
- **Dependencies:** AVCodec core types, `GetBitContext`, VLC type usage.
- **Integration role:** Defines state machine and callback interfaces used by `ivi.c` and codec-specific modules.
- **Risks:** Dense struct with many interdependent flags/callbacks; incorrect field initialization can break decode in non-obvious ways.
- **Study notes:** Build a field ownership map (who initializes/updates each member) before any refactor; especially `buf` indices, `planes[*].bands[*]`, and callback pointers.

