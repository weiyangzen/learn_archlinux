# Research: sources/multimedia/ffmpeg/libavcodec/vorbis_parser_internal.h

Source group: `group-023394-6736e30d81d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/vorbis_data.c`
- **Purpose:** Central static Vorbis decode data tables shared by decoder logic.
- **Important symbols/config:**
  - `ff_vorbis_channel_layout_offsets[8][8]`: remap order for Vorbis channel packing.
  - `ff_vorbis_ch_layouts[9]`: canonical `AVChannelLayout` presets for 1..8 channels (+ terminator).
  - `vwin64..vwin8192`: precomputed Vorbis window curves (aligned, read-only).
  - `ff_vorbis_floor1_inverse_db_table[256]`: inverse dB lookup for floor1 rendering.
  - `ff_vorbis_vwin[8]`: indexed table of window pointers (blocksize exponent 6..13).
- **Dependencies:** `libavutil/channel_layout.h`, alignment macros from `mem_internal.h`, exported via `vorbis_data.h`.
- **Integration role:** Used by `vorbisdec.c` for channel mapping, block windows, and floor amplitude reconstruction.
- **Risks:** Table/index coupling is strict; any mismatch with blocksize/channel assumptions can silently produce wrong audio.
- **Study notes:** Verify index conventions (`bl0/bl1 - 6`, channel count minus one) when tracing decode output issues.

### `sources/multimedia/ffmpeg/libavcodec/vorbis_data.h`
- **Purpose:** Internal declarations for shared Vorbis static data.
- **Important symbols/config:** externs for `ff_vorbis_floor1_inverse_db_table`, `ff_vorbis_vwin`, `ff_vorbis_channel_layout_offsets`, `ff_vorbis_ch_layouts`; `FF_VISIBILITY_PUSH_HIDDEN`.
- **Dependencies:** `attributes_internal.h`, `channel_layout.h`, stdint.
- **Integration role:** Contract between data definition (`vorbis_data.c`) and decoder users.
- **Risks:** ABI/internal visibility breakage if declarations diverge from definitions.
- **Study notes:** Keep declaration order/types in sync during refactors.

### `sources/multimedia/ffmpeg/libavcodec/vorbis_enc_data.h`
- **Purpose:** Static Vorbis encoder-side setup data (codebook lengths, quant tables, floor class templates).
- **Important symbols/config:**
  - `codebooks[]`: packed codebook length data for many books.
  - `quant_tables[]`: quantization lookup permutations.
  - `cvectors[]`: per-codebook metadata (`dim`, logical/real lengths, lookup params, min/delta).
  - `floor_classes[]`: floor1 class templates and book mappings.
- **Dependencies:** only stdint in this header; consumed by encoder code paths.
- **Integration role:** Provides deterministic built-in codebook/floor configuration for Vorbis encoding.
- **Risks:** Dense constant data is easy to desync (length comments vs true counts, `real_len` interpretation, `-1` sentinel handling).
- **Study notes:** When debugging encoder output quality/compatibility, validate this header against Vorbis spec tables first.

### `sources/multimedia/ffmpeg/libavcodec/vorbis_parser.c`
- **Purpose:** Packet-level Vorbis parser for frame duration estimation and special-packet identification.
- **Important symbols/config:**
  - `parse_id_header()`: extracts block sizes from identification header.
  - `parse_setup_header()`: reverse-bit parsing heuristic to recover mode count/block flags.
  - `av_vorbis_parse_frame_flags()`: computes per-packet duration and optional special flags (`HEADER/COMMENT/SETUP`).
  - `ff_vorbis_parser`: FFmpeg parser wrapper (`CONFIG_VORBIS_PARSER`).
- **Dependencies:** xiph header splitter (`avpriv_split_xiph_headers`), bitreader, parser framework, logging.
- **Integration role:** Used by parser API and demux/decode pipeline to set `duration` without full decode.
- **Risks:** Setup parsing is heuristic (explicitly admits possible false positives); malformed packets can still pass partial checks.
- **Study notes:** For timestamp drift/debugging, inspect `mode_mask`, `prev_mask`, and `previous_blocksize` transitions.

### `sources/multimedia/ffmpeg/libavcodec/vorbis_parser.h`
- **Purpose:** Public API for lightweight Vorbis packet duration parsing.
- **Important symbols/config:** `AVVorbisParseContext` opaque type, init/free/reset, frame parse functions, `VORBIS_FLAG_*`.
- **Dependencies:** stdint only (public-facing header discipline).
- **Integration role:** External callers can classify special packets and compute sample durations without full codec decode.
- **Risks:** Caller must pass valid extradata-derived context; `flags == NULL` treats special packets as invalid by design.
- **Study notes:** Prefer `av_vorbis_parse_frame_flags()` when handling raw stream headers intermixed with audio packets.

### `sources/multimedia/ffmpeg/libavcodec/vorbis_parser_internal.h`
- **Purpose:** Internal struct definition for parser state.
- **Important symbols/config:** `AVVorbisParseContext` fields for block sizes, mode mapping, masks, and parse validity flags.
- **Dependencies:** `avcodec.h`, public parser header.
- **Integration role:** Shared internal state between parse init/reset/frame functions.
- **Risks:** Hard-coded array limits (`mode_blocksize[64]`) rely on parser-enforced mode-count constraints.
- **Study notes:** `mode_mask`/`prev_mask` derivation is central to fast duration logic.

### `sources/multimedia/ffmpeg/libavcodec/vorbisdec.c`
- **Purpose:** Full Vorbis I decoder implementation (header parsing, floor/residue decode, inverse coupling, IMDCT, overlap-add).
- **Important symbols/config:**
  - Core structs: `vorbis_context`, `vorbis_codebook`, `vorbis_floor`, `vorbis_residue`, `vorbis_mapping`, `vorbis_mode`.
  - Header parsers: `vorbis_parse_id_hdr()`, `vorbis_parse_setup_hdr_*()`.
  - Packet decode path: `vorbis_parse_audio_packet()` + `vorbis_decode_frame()`.
  - Macros/limits: `V_NB_BITS`, `V_NB_BITS2`, `V_MAX_VLCS`, `V_MAX_PARTITIONS`.
  - Uses shared tables from `vorbis_data.*` and DSP hooks from `vorbisdsp.*`.
- **Dependencies:** FFmpeg bitreader/VLC, AVTX MDCT, float DSP, channel layout utils, xiph header splitter.
- **Integration role:** Registered as `ff_vorbis_decoder`; handles extradata init and in-stream header packets.
- **Risks:**
  - Very complex bitstream parsing with many bounds checks; malformed streams still a high-risk area.
  - Large dynamic allocations and many coupled indices (books/floors/residues/modes).
  - Heavily spec-sensitive math paths (floor0/1, residue type variants, overlap windows).
- **Study notes:** Best reading order: id/setup parse -> mode/mapping selection -> floor decode -> residue decode -> inverse coupling -> MDCT/windowing.

### `sources/multimedia/ffmpeg/libavcodec/vorbisdsp.c`
- **Purpose:** DSP dispatch for Vorbis-specific primitive(s).
- **Important symbols/config:**
  - `vorbis_inverse_coupling_c()`: scalar fallback inverse channel coupling.
  - `ff_vorbisdsp_init()`: runtime assignment with arch-specific overrides.
- **Dependencies:** `config.h` arch macros, `vorbisdsp.h`, optional asm init functions.
- **Integration role:** Decoder calls function pointer through `VorbisDSPContext` for hot-path coupling step.
- **Risks:** SIMD override correctness/perf parity across architectures.
- **Study notes:** Good entry point for architecture-specific optimization audits.

### `sources/multimedia/ffmpeg/libavcodec/vorbisdsp.h`
- **Purpose:** Internal Vorbis DSP interface definition.
- **Important symbols/config:** `VorbisDSPContext` with `vorbis_inverse_coupling` callback; per-arch init declarations.
- **Dependencies:** `stddef.h`.
- **Integration role:** Decouples core decoder from platform-tuned implementations.
- **Risks:** Signature/assumption mismatch (alignment/length expectations) between C and asm implementations.
- **Study notes:** Cross-check comment assumptions (“len multiple of 4”, alignment) against all callers and asm paths.

