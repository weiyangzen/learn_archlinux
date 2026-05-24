# Research: sources/multimedia/ffmpeg/libavcodec/smpte_436m_internal.h

Source group: `group-023380-03808739a21c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/sipr.c`
- **Purpose:** Main SIPR/ACELP.NET decoder implementation for non-16k modes, plus top-level codec entrypoints and mode selection.
- **Key symbols/config:** `SiprModeParam modes[]` drives bit allocation per mode; `decode_parameters()` parses mode-specific fields; `decode_frame()` runs ACELP pipeline (LSF decode, pitch lag, fixed/adaptive codebook gains, synthesis, highpass); `sipr_decoder_init()` picks mode from `block_align`/`bit_rate`.
- **Dependencies:** Heavy use of FFmpeg CELP/ACELP helpers (`acelp_*`, `celp_filters`, `lsp`), `get_bits`, `float_dsp`, and tables from `siprdata.h`; 16k path delegated via `ff_sipr_decode_frame_16k`.
- **Integration role:** Registers `ff_sipr_decoder`; emits mono float PCM (`AV_SAMPLE_FMT_FLT`); consumes packet-sized SIPR frames based on mode bits-per-frame.
- **Risks:** Mode guessing on invalid `block_align` can decode wrong; many table-indexed fields depend on trusted bitstream structure; floating-point stability and historical codec corner cases (postfilter paths, pitch/gain history) can produce artifacts.
- **Study notes:** Follow per-subframe state evolution (`excitation`, `past_pitch_gain`, `energy_history`) and compare mode-specific branches (`MODE_5k0` postfilter vs others).

## `sources/multimedia/ffmpeg/libavcodec/sipr.h`
- **Purpose:** Shared SIPR decoder types, constants, and function declarations.
- **Key symbols/config:** `SiprMode`, `SiprParameters`, `SiprContext`; frame/subframe constants (`SUBFR_SIZE`, `L_SUBFR_16k`, `PITCH_MIN/MAX`); common buffer/layout sizing.
- **Dependencies:** Includes `acelp_pitch_delay.h` for `PITCH_DELAY_MAX`; alignment macro from `mem_internal.h`.
- **Integration role:** Contract between `sipr.c` and `sipr16k.c`, including function pointer `decode_frame`.
- **Risks:** Large fixed arrays sized to worst-case modes; any constant mismatch with bitstream tables can break decode.
- **Study notes:** Map each `SiprContext` field to mode-specific usage (notably 5k0 and 16k-only state blocks).

## `sources/multimedia/ffmpeg/libavcodec/sipr16k.c`
- **Purpose:** Specialized decoder path for SIPR 16k mode.
- **Key symbols/config:** `lsf_decode_fp_16k`, `dec_delay3_1st/2nd` pitch-delay decoding, `acelp_lp_decodef`, `acelp_decode_gain_codef`, `postfilter`, and exported `ff_sipr_decode_frame_16k`.
- **Dependencies:** Uses 16k tables from `sipr16kdata.h` and generic ACELP/CELP helpers.
- **Integration role:** Selected at init for `MODE_16k`; writes synthesized output and maintains independent 16k predictor/filter memories.
- **Risks:** Pitch delay math and interpolation are sensitive; multiple state memories (`filt_mem`, `iir_mem`, `mem_preemph`) can drift if reset/flush behavior changes.
- **Study notes:** Track 2-subframe flow and how `pitch_lag_prev` constrains second-subframe search.

## `sources/multimedia/ffmpeg/libavcodec/sipr16kdata.h`
- **Purpose:** Static decode tables/constants for SIPR 16k.
- **Key symbols/config:** Gain codebooks (`gain_cb_16k`, `gain_pitch_cb_16k`), LSF means/predictors (`mean_lsf_16k`, `pred_16k`, `qu`), sinc window, and large staged LSF VQ codebooks.
- **Dependencies:** Consumed directly by `sipr16k.c`.
- **Integration role:** Defines codec-specific quantization behavior and spectral reconstruction space.
- **Risks:** Table corruption or index bugs cause immediate audible/decoder failure; very large constant footprint.
- **Study notes:** Understand staged VQ layout (3+3+3+3+4 dimensions) used by `dequant()`.

## `sources/multimedia/ffmpeg/libavcodec/sipr_parser.c`
- **Purpose:** Packet parser/splitter for SIPR framing boundaries.
- **Key symbols/config:** `sipr_split()` selects frame size from `block_align` or bitrate heuristic; `sipr_parse()` uses `ff_combine_frame`.
- **Dependencies:** FFmpeg parser framework (`parser.h`, `parser_internal.h`).
- **Integration role:** Ensures decoder gets complete SIPR frame chunks in stream contexts.
- **Risks:** Same heuristic ambiguity as decoder mode guessing; wrong split size can desynchronize parsing.
- **Study notes:** Keep parser and decoder heuristics aligned to avoid mismatch under malformed headers.

## `sources/multimedia/ffmpeg/libavcodec/siprdata.h`
- **Purpose:** Static decode tables/constants for non-16k SIPR modes.
- **Key symbols/config:** Mean LSF vector, multi-stage LSF codebooks (`lsf_cb1..5`), gain table `gain_cb`, predictor `pred`.
- **Dependencies:** Used by `sipr.c`.
- **Integration role:** Supplies quantizer reconstruction data for LSF and gains.
- **Risks:** High dependence on exact table values; bounds depend on bitstream-derived indices.
- **Study notes:** Pair `modes[].vq_indexes_bits` and `gc_index_bits` with corresponding table dimensions.

## `sources/multimedia/ffmpeg/libavcodec/siren.c`
- **Purpose:** Decoder for Siren and MSN Siren transform audio codecs.
- **Key symbols/config:** Large entropy trees (`decoder_tree*`, `differential_decoder_tree`), category logic (`categorize_regions`), envelope decode, vector decode, MDCT overlap-add pipeline.
- **Dependencies:** `GetBitContext`, `AVTX` (MDCT), `AVFloatDSP`, static quant/noise/category tables.
- **Integration role:** Registers `ff_siren_decoder` and `ff_msnsiren_decoder`; mono float output; includes error concealment via `backup_frame`.
- **Risks:** Complex entropy parsing with many table bounds; checksum/bit-budget handling differs for MSN mode; fallback concealment may mask corruption but degrade quality.
- **Study notes:** Examine category assignment (`expected_bits_table` + rate control) and how noise fill is synthesized with `get_dw()` PRNG.

## `sources/multimedia/ffmpeg/libavcodec/smacker.c`
- **Purpose:** Implements both Smacker video (`smackvid`) and Smacker audio (`smackaud`) decoders.
- **Key symbols/config:** Recursive Huffman tree reconstruction (`smacker_decode_tree`, `smacker_decode_bigtree`), block run decoding for video, adaptive-history code retrieval (`smk_get_code`), differential audio decode with per-stream VLCs.
- **Dependencies:** FFmpeg bitstream/VLC/decode framework; palette video output; audio uses signed wraparound predictors.
- **Integration role:** Uses extradata trees for video frame decode; separate audio init sets channels/sample format.
- **Risks:** Deep recursion and crafted-tree safety are critical; many malformed-stream checks present but high parser complexity; unchecked-bitreader optimization gated by padding assumptions.
- **Study notes:** Separate mental models for video tree-driven 4x4 block modes vs audio tree-per-byteplane differential coding.

## `sources/multimedia/ffmpeg/libavcodec/smc.c`
- **Purpose:** QuickTime SMC (Graphics) video decoder producing PAL8 frames.
- **Key symbols/config:** Opcode-driven 4x4 block interpreter; color cache tables (pair/quad/octet); block run macros `GET_BLOCK_COUNT` and `ADVANCE_BLOCK`.
- **Dependencies:** `bytestream2`, frame buffer APIs, palette side data handling.
- **Integration role:** Parses SMC chunk stream, updates frame pixels/palette, outputs via `ff_smc_decoder`.
- **Risks:** Many pointer/block-counter edge cases; malformed opcode streams can underflow counters or run out of input.
- **Study notes:** Decode logic is easiest by opcode families (`0x0x` skip, `0x2x/0x3x` repeat, `0x8x..0xFx` increasing color richness).

## `sources/multimedia/ffmpeg/libavcodec/smcenc.c`
- **Purpose:** QuickTime SMC encoder counterpart for PAL8 input.
- **Key symbols/config:** Block classifier choosing skip/repeat/1/2/4/8/16-color modes; rolling color caches; GOP-driven keyframe decision using `prev_frame`.
- **Dependencies:** `bytestream2` writer, packet allocation/side-data APIs.
- **Integration role:** Produces SMC packets and palette side data for `AV_CODEC_ID_SMC`.
- **Risks:** Heuristic mode selection may trade compression vs quality/perf unpredictably; assumes PAL8 and exact 4x4 block semantics.
- **Study notes:** Compare with decoder opcodes to verify symmetry, especially packed 8-color flag mangling.

## `sources/multimedia/ffmpeg/libavcodec/smpte_436m.c`
- **Purpose:** Utility implementation for parsing/encoding SMPTE 436M ANC packet payloads.
- **Key symbols/config:** Validation helpers for wrapping type/sample coding; ANC entry encode/decode; packet append/iteration APIs; 8-bit SMPTE 291M ANC conversion and CTA-708 extraction.
- **Dependencies:** `smpte_436m.h` types, packet grow APIs, bytestream/intreadwrite helpers, logging/assert utilities.
- **Integration role:** Library-style helper module used by codec/muxer/demuxer paths handling `AV_CODEC_ID_SMPTE_436M_ANC`.
- **Risks:** 10-bit ANC payload encode/decode intentionally unimplemented (`AVERROR_PATCHWELCOME`); strict size/alignment constraints must hold.
- **Study notes:** Pay attention to payload sizing rules (4-byte padding for 8-bit, 3x10-bit packing for 10-bit) and iterator fail-fast behavior on corruption.

## `sources/multimedia/ffmpeg/libavcodec/smpte_436m.h`
- **Purpose:** Public API/types for SMPTE 436M ANC manipulation.
- **Key symbols/config:** `AVSmpte436mCodedAnc`, iterators, wrapping/sample-coding enums, payload capacity macros, ANC encode/decode helper declarations, CTA-708 DID/SDID constants.
- **Dependencies:** Intended for external/internal callers; references `AVPacket` forward declaration.
- **Integration role:** Defines ABI-facing contract for ANC packet workflows.
- **Risks:** API supports only 8-bit ANC payload conversion currently; callers must enforce sample-coding compatibility.
- **Study notes:** Capacity macros derive from SMPTE 291M payload max; useful for stack/static buffer sizing.

## `sources/multimedia/ffmpeg/libavcodec/smpte_436m_internal.h`
- **Purpose:** Internal macro helpers for AVOption enum exposure of SMPTE 436M wrapping/sample-coding values.
- **Key symbols/config:** `FF_SMPTE_436M_*_AVOPTIONS` macro groups for VANC/HANC and VBI/ANC coding subsets.
- **Dependencies:** Requires FFmpeg AVOption context where macros are expanded.
- **Integration role:** Reduces duplication across components exposing user-selectable SMPTE 436M options.
- **Risks:** Macro misuse can duplicate/mis-scope option units; maintenance requires enum sync with public header.
- **Study notes:** Distinguishes legal option subsets by data type (VBI-only, ANC-only, shared).

## `sources/multimedia/ffmpeg/libavcodec/snappy.c`
- **Purpose:** Snappy decompression primitives for FFmpeg users.
- **Key symbols/config:** Varint length decode, literal/copy op handlers (`SNAPPY_LITERAL/COPY_1/2/4`), `ff_snappy_peek_uncompressed_length`, `ff_snappy_uncompress`.
- **Dependencies:** `bytestream2` helpers and `snappy.h` API.
- **Integration role:** Reusable decompressor module consumed by codecs/demuxers needing Snappy payload decode.
- **Risks:** Copy offsets and lengths are attacker-controlled; guarded checks exist but correctness depends on strict bounds.
- **Study notes:** `peek_uncompressed_length` restores stream position via `seek` trick; useful for preallocation paths.

## `sources/multimedia/ffmpeg/libavcodec/snappy.h`
- **Purpose:** Public interface for Snappy helper functions.
- **Key symbols/config:** Two APIs: uncompressed-length peek and full decompression.
- **Dependencies:** Includes `bytestream.h` types.
- **Integration role:** Header consumed by modules that need Snappy decode without reimplementing format details.
- **Risks:** Caller must provide sufficient output buffer and handle error codes.
- **Study notes:** `size` is in/out for decompression; output size is authoritative on success.

## `sources/multimedia/ffmpeg/libavcodec/snow.c`
- **Purpose:** Core shared logic for Snow codec (motion compensation, qpel setup, block prediction, buffer/context lifecycle).
- **Key symbols/config:** Custom qpel functions and table patching; `ff_snow_pred_block`, `mc_block`; context/reset/allocation helpers (`ff_snow_common_init`, `ff_snow_common_init_after_header`, `ff_snow_frames_prepare`, `ff_snow_common_end`).
- **Dependencies:** Snow-specific headers/data (`snow.h`, `snow_dwt.h`, `snowdata.h`), videodsp/dwt/h264qpel templates, frame/thread utilities.
- **Integration role:** Foundational implementation used by Snow encode/decode paths for MC and wavelet-band state management.
- **Risks:** Very stateful and performance-tuned; numerous pointer arithmetic paths around borders and subpel interpolation can be fragile.
- **Study notes:** Separate concerns: (1) interpolation kernels/MC, (2) wavelet subband setup, (3) reference-frame rotation and keyframe/reference validity checks.

