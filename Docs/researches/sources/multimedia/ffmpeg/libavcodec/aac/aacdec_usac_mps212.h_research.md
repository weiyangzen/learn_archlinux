# Research: sources/multimedia/ffmpeg/libavcodec/aac/aacdec_usac_mps212.h

Source group: `group-023409-3edebc9c3afc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/libavcodec/aac/aacdec_tab.c`
- **Purpose:** Central AAC decoder table unit shared by fixed/floating AAC paths; defines channel-layout maps, VLC/Huffman trees (AAC, SBR, MPS), and one-time table initialization.
- **Important symbols/config:**
  - `ff_tags_per_config`, `ff_aac_channel_layout_map`, `ff_aac_channel_map`, `ff_aac_ch_layout` drive channel element parsing/output mapping.
  - Runtime VLC tables: `ff_vlc_scalefactors`, `ff_vlc_spectral[11]`, `ff_aac_sbr_vlc[10]`.
  - Large MPS212 Huffman trees: `ff_aac_hcod_*` for CLD/ICC/IPD, LAV index/reshape tables.
  - Init path: `init_base_tables()`, `init_sbr_tables()`, `aacdec_common_init()`, `ff_aacdec_common_init_once()`.
- **Dependencies:** `aac.h`, `aacps.h`, `aactab.h`, `vlc.h`, libavutil threading/attributes. Uses `ff_vlc_init_tables_*`, `VLC_INIT_STATIC_TABLE`, `ff_thread_once`, `ff_ps_init_common`.
- **Integration role:** Global table provider consumed by classic AAC decode and newer USAC/MPS helpers; must be initialized before any decode path that uses VLC/Huffman decoding.
- **Risks:**
  - Very large hardcoded tables are high-maintenance and easy to silently corrupt.
  - Static VLC buffer sizing in init functions is manual; future table-size changes can break initialization if not updated.
  - Sparse comments on many MPS tables make verification against spec difficult.
- **Study notes:** Read this together with `aactab.*` and `aacdec_usac_mps212.c` to map each Huffman table to its decode routine.

### FILE: `sources/multimedia/ffmpeg/libavcodec/aac/aacdec_tab.h`
- **Purpose:** Public/internal declaration surface for AAC decoder tables and one-time init entrypoint.
- **Important symbols/config:** Exposes all shared VLC pointers and MPS Huffman arrays; declares `ff_aacdec_common_init_once()`.
- **Dependencies:** `vlc.h`, `attributes_internal.h`, `channel_layout.h`.
- **Integration role:** Contract between table-definition TU (`aacdec_tab.c`) and AAC/USAC decoder units.
- **Risks:** Declaration drift risk (dimensions/order/comments like `DT_/DF_`) can cause subtle misuse; no compile-time semantic guards beyond type shape.
- **Study notes:** Use as index of which table families exist and where they are consumed.

### FILE: `sources/multimedia/ffmpeg/libavcodec/aac/aacdec_usac.c`
- **Purpose:** Main USAC decode pipeline: config parsing, per-frame element decode, stereo tools, SBR/MPS handling, preroll extension parsing, and PCM output signaling.
- **Important symbols/config:**
  - Config/decode entrypoints: `ff_aac_usac_config_decode`, `ff_aac_usac_reset_state`, `ff_aac_usac_decode_frame`.
  - Bit parsing helpers: `get_escaped_value`, `decode_loudness_*`, `decode_usac_extension`, `parse_ext_ele`, `parse_audio_preroll`.
  - Core audio decode: `decode_usac_core_coder`, `decode_spectrum_ac`, `decode_usac_scale_factors`, `spectrum_decode`.
  - Stereo/MPS tools: `decode_usac_stereo_info`, `decode_usac_stereo_cplx`, complex stereo downmix/interpolation/apply, `parse_mps212`.
  - Noise fill path: `noise_random_sign`, `apply_noise_fill`, `spectrum_scale`.
- **Dependencies:** AAC core (`aacdec.h` via includes), tables from `aacdec_tab.h`, LPD/arithmetic/SBR subsystems (`aacdec_lpd.h`, `aacdec_ac.h`, `aacsbr.h`), MPS212 helper (`aacdec_usac_mps212.h`), bit/unary utils, refstruct/memory APIs.
- **Integration role:** Bridges USAC bitstream syntax to existing AAC decode infrastructure (CHE/SCE/CPE state, TNS, IMDCT, SBR postprocess, channel config/output config).
- **Risks:**
  - Several features intentionally unsupported (`eSBR`, time-warping, loudness v1 EQ) return `AVERROR_PATCHWELCOME`; stream compatibility gaps.
  - Complex state transitions across frame/window history (alpha coeffs, previous coeffs, preroll reconfig) are fragile.
  - Suspicious logic in `ff_aac_usac_reset_state`: `if (!ch)` branch is unreachable with current assignments; seed init for channel noise may be unintended.
  - `sbr_ratio` conversion logic has dead-looking branch (`==4`) in multiple places, indicating possible stale mapping semantics.
  - Extension payload fragmentation/reassembly uses dynamic buffers and bit accounting; malformed streams can stress this path.
- **Study notes:** Start from `ff_aac_usac_decode_frame` call graph, then track per-element flow (`decode_usac_core_coder`), then stereo/MPS and extension handling.

### FILE: `sources/multimedia/ffmpeg/libavcodec/aac/aacdec_usac.h`
- **Purpose:** Minimal public interface for USAC config/state/frame decode hooks used by AAC decoder core.
- **Important symbols/config:** Declares the 3 USAC entrypoints only.
- **Dependencies:** `aacdec.h`, `get_bits.h`.
- **Integration role:** Keeps USAC implementation isolated behind a narrow API.
- **Risks:** Thin header means most invariants are implicit in `AACDecContext` internals, not encoded in type-level contracts.
- **Study notes:** Read with `aacdec_usac.c` and callers in the main AAC decoder dispatch path.

### FILE: `sources/multimedia/ffmpeg/libavcodec/aac/aacdec_usac_mps212.c`
- **Purpose:** Decodes USAC MPS 2-1-2 entropy-coded parameter streams (CLD/ICC/IPD), including Huffman/PCM paths, differential decoding, frequency remapping, interpolation, and index dequant mapping.
- **Important symbols/config:**
  - Low-level Huffman decode: `huff_dec_1D`, `huff_dec_2D`, `huff_data_1d`, `huff_data_2d`, `huff_decode`.
  - Pair decode core: `ec_pair_dec` (mode parsing, diff freq/time, optional LSB attachment).
  - Public APIs: `ff_aac_ec_data_dec`, `ff_aac_map_index_data`, `ff_aac_huff_dec_reshape`.
  - Mapping helpers: `get_freq_strides`, `create_mapping`, `map_freq`, `coarse_to_fine`, `fine_to_coarse`, `deq_idx`.
- **Dependencies:** Huffman tables from `aacdec_tab.h`; `GetBitContext`; FFmpeg macros/assert helpers.
- **Integration role:** Parameter decode backend invoked by `parse_mps212()` in `aacdec_usac.c`; produces band-wise indices/timelines for stereo rendering.
- **Risks:**
  - Algorithmic complexity and many coding modes increase corner-case risk with malformed bitstreams.
  - Table-driven behavior heavily depends on exact alignment between spec, table constants, and decode branching.
  - Multiple fixed-size stack buffers indexed by runtime values require careful bounds assumptions (guarded, but worth fuzz focus).
- **Study notes:** Validate understanding by tracing one data type (e.g., CLD) through `ff_aac_ec_data_dec` then `ff_aac_map_index_data`.

### FILE: `sources/multimedia/ffmpeg/libavcodec/aac/aacdec_usac_mps212.h`
- **Purpose:** Type/enum/API declarations for MPS212 entropy/mapping decoder.
- **Important symbols/config:**
  - `enum AACMPSDataType` (`MPS_CLD`, `MPS_ICC`, `MPS_IPD`).
  - `AACMPSLosslessData` state container (`data`, `last_data`, `data_mode`, coarse/freq metadata).
  - Public functions: `ff_aac_ec_data_dec`, `ff_aac_map_index_data`, `ff_aac_huff_dec_reshape`.
- **Dependencies:** `get_bits.h`, `aac.h` (for `MPS_MAX_PARAM_*` constants), `<stdbool.h>`.
- **Integration role:** Shared contract between USAC frame parser and MPS entropy module.
- **Risks:** Structure layout tightly coupled to fixed `MPS_MAX_*` limits; upstream constant changes require synchronized updates.
- **Study notes:** Treat this as the state model reference for all CLD/ICC/IPD decode stages.

