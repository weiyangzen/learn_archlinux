# Research: sources/multimedia/ffmpeg/libavcodec/s302menc.c

Source group: `group-023377-9cfaab9f33cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/rv60vlcs.h`
- **Purpose**: Header-only data bank for RealVideo 6.0 (RV60) entropy decoding; it defines VLC code-length tables used by the RV60 decoder.
- **Important symbols/configuration**:
  - `rv60_cbp8_lens[7][4][64]`: code-length sets for coded-block-pattern style symbols (8x context family).
  - `rv60_cbp16_lens[7][3][4][64]`: larger/context-split code-length sets (16x context family).
  - `CoeffLens` struct with `l0`, `l12`, `l3`, `esc`: packed coefficient-code length tables grouped by context class.
  - `rv60_intra_lens[5]`, `rv60_inter_lens[7]`: intra/inter coefficient VLC length presets.
- **Dependencies**: Only `<stdint.h>`; intended to be consumed by RV60 decoder source that builds VLC tables at runtime or init.
- **Integration role**: Pure constant-table provider; no logic. Decoder code must index these arrays with exact context mapping defined elsewhere.
- **Risks**:
  - Very high coupling to external index conventions; a single off-by-one in caller code can silently corrupt decoding.
  - Large static footprint and difficult manual review due to massive literal tables.
  - Duplicate-looking blocks raise maintenance risk if future edits are partial/inconsistent.
- **Study notes**:
  - Trace where `CoeffLens` is consumed to understand context selection (`intra` vs `inter`, l0/l12/l3 usage, escape handling).
  - Verify how table dimensions map to macroblock/subblock modes in RV60 bitstream parsing.

---

### `sources/multimedia/ffmpeg/libavcodec/s302m.c`
- **Purpose**: SMPTE 302M decoder (AES3-in-MPEG style payload) to PCM output or passthrough/drop behavior for detected non-PCM payloads.
- **Important symbols/configuration**:
  - `S302Context { non_pcm_mode }` with AVOptions:
    - `copy(0)`, `drop(1)`, `decode_copy(2)`, `decode_drop(3 default)`.
  - `s302m_parse_frame_header()`: validates 4-byte AES3 header, derives `frame_size`, `channels`, `bits_per_raw_sample`, sample format, and channel layout.
  - `s302m_decode_frame()`: unpacking paths for 24/20/16-bit using `ff_reverse` bit-reversal LUT; sets `sample_rate=48000`.
  - Non-PCM probe via SMPTE preamble patterns in decoded words for stereo streams.
- **Dependencies**: `channel_layout`, `intreadwrite`, `opt/log`, `reverse`, core codec/decode APIs.
- **Integration role**: Registered as `ff_s302m_decoder`; dynamic channel config (`AV_CODEC_CAP_CHANNEL_CONF`) and DR1 buffer usage.
- **Risks**:
  - Non-PCM detection is heuristic/preamble-based and only checked for 2-channel; multichannel non-PCM handling may be limited.
  - Strict header size checks reject malformed/variant streams early (good for safety, can reduce tolerance).
  - Bitrate computation depends on derived `nb_samples`; unusual packetization may affect metadata quality.
- **Study notes**:
  - Compare preamble constants across 16/20/24-bit branches to confirm endian/packing assumptions.
  - Review behavior differences among `non_pcm_mode` values in demux+decode pipelines.

---

### `sources/multimedia/ffmpeg/libavcodec/s302menc.c`
- **Purpose**: SMPTE 302M encoder producing AES3-framed payload from PCM (`S16`/`S32`) at 48 kHz.
- **Important symbols/configuration**:
  - `S302MEncContext { framing_index }`: tracks 192-sample framing cadence, injects VUCF marker bits.
  - `s302m_encode_init()`:
    - Enforces even channel counts and max 8 channels (2/4/6/8).
    - Maps input sample formats to 16/20/24-bit raw sample depth.
    - Sets constant nominal bitrate formula.
  - `s302m_encode2_frame()`:
    - Writes 4-byte AES3 header via `PutBitContext`.
    - Packs samples in 24/20/16-bit wire formats using `ff_reverse`.
- **Dependencies**: `channel_layout`, `reverse`, `put_bits`, `mathops`, encode core APIs.
- **Integration role**: `ff_s302m_encoder` with experimental flag, variable frame size, reordered opaque support, and fixed 48 kHz samplerate.
- **Risks**:
  - Sample format assumptions (`frame->data[0]` cast to `uint32_t`/`uint16_t`) require matching upstream frame layout.
  - `bits_per_raw_sample` coercion rules may surprise callers expecting exact preservation from `S32`.
  - Oversized frame rejection only at packet size stage; caller must keep frame sizes sensible.
- **Study notes**:
  - Verify roundtrip compatibility against `s302m.c` for all 16/20/24-bit modes and channel counts.
  - Inspect VUCF bit placement and `framing_index` behavior around frame boundaries.

---

### `sources/multimedia/ffmpeg/libavcodec/samidec.c`
- **Purpose**: SAMI subtitle decoder converting SAMI paragraph markup into ASS subtitle events.
- **Important symbols/configuration**:
  - `SAMIContext`: multiple `AVBPrint` buffers (`source`, `content`, encoded variants, `full`) plus `readorder`.
  - `sami_paragraph_to_ass()`:
    - Finds `<P ...>` blocks.
    - Treats `ID=Source` paragraphs as speaker/source line (rendered italicized).
    - Handles `<BR>` as `\N`, collapses whitespace, skips `&nbsp;`-only events.
    - Uses `ff_htmlmarkup_to_ass()` for escaping/ASS conversion.
  - `sami_decode_frame()`: appends ASS rect with incremental `readorder`.
  - `sami_flush()`: resets readorder unless `AV_CODEC_FLAG2_RO_FLUSH_NOOP`.
- **Dependencies**: ASS helpers, HTML subtitle conversion, AVBPrint/string/memory utilities, codec internals.
- **Integration role**: `ff_sami_decoder` subtitle codec with standard ASS header initialization.
- **Risks**:
  - Parser is intentionally loose/string-based, not full HTML; malformed SAMI may parse unpredictably.
  - Paragraph/tag handling is selective; tags beyond `<P>`/`<BR>` mostly pass through to HTML-to-ASS stage.
  - `&nbsp;` shortcut can drop events that intentionally contain only spacing.
- **Study notes**:
  - Follow interaction with `htmlsubtitles` conversion rules to understand final style/escaping outcomes.
  - Check multi-paragraph timing behavior in demuxer path, since decoder only transforms packet payload text.

