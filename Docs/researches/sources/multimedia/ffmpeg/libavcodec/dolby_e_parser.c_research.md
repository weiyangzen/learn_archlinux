# Research: sources/multimedia/ffmpeg/libavcodec/dolby_e_parser.c

Source group: `group-023325-12cca803afe9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/dolby_e.c`
- **Purpose:** Full Dolby E audio decoder: parses per-channel coded data, reconstructs spectral coefficients, IMDCTs, windows/overlap-adds, applies gain, and outputs `FLTP`.
- **Key symbols/config:** `DBEDecodeContext`, `DBEChannel`, `DBEGroup`; large static psychoacoustic/bit-allocation/window tables; option `channel_order` (`default` vs `coded`); `FRAME_SAMPLES=1792` via header.
- **Dependencies:** Uses `dolby_e.h` parse/convert helpers, FFmpeg bitreader, `AVTX` MDCT/IMDCT, `AVFloatDSP` vector ops, channel-layout API.
- **Integration role:** Registers `ff_dolby_e_decoder`; lifecycle via `dolby_e_init/decode_frame/flush/close`; updates runtime channel layout/sample rate from stream metadata.
- **Risks/limitations:** Explicit `AVERROR_PATCHWELCOME` for unsupported encoder revisions and delta bit allocation; many tightly coupled table-driven offsets/lengths; malformed bitstream can trigger partial channel drop unless explode mode.
- **Study notes:** Follow flow `parse_header -> parse_audio(seg0/seg1) -> transform -> apply_gain`; table init (`init_tables`) is critical for mantissa/exponent/gain/window correctness.

## `sources/multimedia/ffmpeg/libavcodec/dolby_e.h`
- **Purpose:** Shared Dolby E parser/decoder interface and core structs.
- **Key symbols/config:** `DolbyEHeaderInfo` (coded + derived fields), `DBEContext` (word size, keying, bitreader buffer), limits (`MAX_CHANNELS`, `MAX_PROG_CONF`), `FRAME_SAMPLES`.
- **Dependencies:** `get_bits.h`, standard integer types.
- **Integration role:** Contract between `dolby_e_parse.c`, `dolby_e.c`, and parser module.
- **Risks:** Fixed internal buffer size (`1024*3+padding`) requires caller to respect per-call bounds; assumptions on max channels/config baked in.
- **Study notes:** Header comments clearly define responsibilities of `ff_dolby_e_parse_header` vs `ff_dolby_e_convert_input`.

## `sources/multimedia/ffmpeg/libavcodec/dolby_e_parse.c`
- **Purpose:** Low-level Dolby E frame-header parsing and per-word de-keying/bitstream normalization.
- **Key symbols/config:** `ff_dolby_e_parse_header`, `ff_dolby_e_convert_input`; `word_bits` autodetect (16/20/24), `key_present`, `sample_rate_tab`, program/channel tables.
- **Dependencies:** `get_bits`, `put_bits`, `dolby_e.h`, endian helpers.
- **Integration role:** Feeds both decoder and parser with validated metadata and initialized `DBEContext`.
- **Risks/limitations:** Strict header/frame-rate/program-config validation; errors on short packets/read-overruns; only word widths 16/20/24 supported.
- **Study notes:** Important to understand input pointer progression (`skip_input`) because decode path repeatedly reuses this state.

## `sources/multimedia/ffmpeg/libavcodec/dolby_e_parser.c`
- **Purpose:** Lightweight packet parser for Dolby E; no splitting/combining, just metadata extraction.
- **Key symbols/config:** `DBEParseContext`; `dolby_e_parse` always returns full packet.
- **Dependencies:** `ff_dolby_e_parse_header`, channel layout API, parser internals.
- **Integration role:** Sets parser duration (`FRAME_SAMPLES`) and updates codec context fields early (layout, sample rate, sample fmt).
- **Risks:** If header parse fails, parser still returns full packet; downstream decoder must handle actual decode failures.
- **Study notes:** This parser is analysis-only; framing responsibility remains external.

## `sources/multimedia/ffmpeg/libavcodec/dovi_rpu.c`
- **Purpose:** Core Dolby Vision RPU context/state utilities (reset/flush/replace), profile guess helper, and default color metadata constant.
- **Key symbols/config:** `ff_dovi_ctx_unref`, `ff_dovi_ctx_flush`, `ff_dovi_ctx_replace`, `ff_dovi_guess_profile_hevc`, `ff_dovi_color_default`.
- **Dependencies:** `refstruct`, `mem`, `dovi_rpu.h`.
- **Integration role:** Shared state-management layer used by both decoder and encoder sides.
- **Risks:** Correct refstruct ownership is crucial; context replacement copies pointers by ref-replace semantics.
- **Study notes:** Flush preserves config + temp RPU buffer; unref resets nearly everything.

## `sources/multimedia/ffmpeg/libavcodec/dovi_rpu.h`
- **Purpose:** Public/internal API for Dolby Vision RPU parse/generate/configure and context representation.
- **Key symbols/config:** `DOVIContext`, `DOVIExt`, `DOVI_MAX_DM_ID`, `FF_DOVI_AUTOMATIC`, wrap/compression flags, parse/generate/configure function declarations.
- **Dependencies:** `libavutil/dovi_meta.h`, `frame.h`, codec headers.
- **Integration role:** Shared contract across `dovi_rpudec.c`, `dovi_rpuenc.c`, and callers attaching DV side-data.
- **Risks:** Struct size ABI warning on `cfg`; consumers must not pass raw struct addresses across library boundaries.
- **Study notes:** Inline helper `ff_dovi_rpu_extension_is_static` is used heavily in ext block handling/compression logic.

## `sources/multimedia/ffmpeg/libavcodec/dovi_rpudec.c`
- **Purpose:** Dolby Vision RPU bitstream parser and metadata materialization (`AVDOVIMetadata` + frame side-data).
- **Key symbols/config:** `ff_dovi_rpu_parse`, `ff_dovi_get_metadata`, `ff_dovi_attach_side_data`; validation macro `VALIDATE`; ext block parsers for DM v1/v2.
- **Dependencies:** CRC, Golomb/bitreader, refstruct, `dovi_rpu.h`.
- **Integration role:** Decodes RPU payload into `DOVIContext` state and exposes FFmpeg side-data object for downstream render/encode.
- **Risks/limitations:** Numerous `PATCHWELCOME` paths (unsupported formats/features); strict compliance checks gated by `err_recognition`; complex state reuse (`use_prev_vdr_rpu`) can fail if missing history.
- **Study notes:** Two container paths (AV1 EMDF-like vs HEVC NAL-wrapped) are central; CRC check is optional (`AV_EF_CRCCHECK`).

## `sources/multimedia/ffmpeg/libavcodec/dovi_rpuenc.c`
- **Purpose:** Dolby Vision configuration record synthesis and RPU generation (raw/NAL/T.35-wrapped).
- **Key symbols/config:** `ff_dovi_configure[_from_codedpar]`, `ff_dovi_rpu_generate`; `dv_levels` table; DM compression modes and ext block serializers.
- **Dependencies:** `put_bits`, `put_golomb`, CRC, ITU-T.35 helpers, `dovi_rpu.h`.
- **Integration role:** Encoding-side counterpart to decoder; writes DV config side-data and per-frame RPU payloads.
- **Risks/limitations:** Profile restrictions and compression compatibility enforcement; unsupported enhancement-layer coding; stateful compression reuse can misbehave if context lifecycle is wrong.
- **Study notes:** `cmp_dm_level0` + `try_reuse_ext` drive metadata compression decisions; final wrapping mode controlled by flags.

## `sources/multimedia/ffmpeg/libavcodec/dpcm.c`
- **Purpose:** Multi-codec DPCM audio decoder implementation (RoQ, Interplay, Xan, SOL, SDX2, CBD2, Gremlin, DERF, WADY).
- **Key symbols/config:** `DPCMContext`; per-codec tables (`interplay_delta_table`, `derf_steps`, etc.); `dpcm_decode_init` + `dpcm_decode_frame`.
- **Dependencies:** bytestream helpers, clip/math utils, FF codec framework.
- **Integration role:** Single shared decoder source registering multiple `FFCodec` entries via macro.
- **Risks:** Many format-specific assumptions on packet layout; stereo handling toggles via `ch ^= stereo`; some decoders persist predictor state across packets.
- **Study notes:** Output sample format changes for SOL subtype (`U8` vs `S16`); out-size derivation per codec is key to correctness.

## `sources/multimedia/ffmpeg/libavcodec/dpx.c`
- **Purpose:** DPX image decoder with broad pixel-depth/packing support and optional hardware-accelerated decode path.
- **Key symbols/config:** `decode_frame`, `unpack_frame`, bit-unpack helpers (`read10in32`, `read12in32`), descriptor/depth-to-pixfmt mapping, alignment heuristics.
- **Dependencies:** `dpx.h`, image utils, timecode side-data, hwaccel hooks, thread context update.
- **Integration role:** Parses DPX headers, sets colorspace/TRC/primaries/SAR/framerate metadata, allocates frame, unpacks payload.
- **Risks/limitations:** Many format branches; invalid/quirky files trigger alignment fallbacks; unsupported descriptors/encodings return patchwelcome/errors.
- **Study notes:** Special vendor handling for unpadded 10-bit (`Scanity`, `Lasergraphics`) is important for real-world compatibility.

## `sources/multimedia/ffmpeg/libavcodec/dpx.h`
- **Purpose:** DPX decoder shared definitions.
- **Key symbols/config:** DPX TRC/color-spec enums; `DPXDecContext` fields (`packing`, `stride`, `endian`, `components`, alignment flags, hwaccel private ptr).
- **Dependencies:** frame/pixfmt headers.
- **Integration role:** Shared state contract for decode implementation and thread context copy.
- **Risks:** Enum-to-FFmpeg mapping is partial; unknown values are expected in wild files.
- **Study notes:** `need_align`/`unpadded_10bit` flags explain decode path behavior in `dpx.c`.

## `sources/multimedia/ffmpeg/libavcodec/dpx_parser.c`
- **Purpose:** DPX parser for frame boundary detection and full-frame assembly.
- **Key symbols/config:** `DPXParseContext` with `ParseContext`, `fsize`, `remaining_size`, endianness.
- **Dependencies:** parser internals, byte-swap helpers.
- **Integration role:** Finds `SDPX` magic, derives file size at byte index 17, uses `ff_combine_frame`.
- **Risks:** Heuristic/state-machine parsing; malformed `fsize` or nested magic sequences can force resync behavior.
- **Study notes:** Parser outputs keyframe type and defers actual header validation to decoder.

## `sources/multimedia/ffmpeg/libavcodec/dpxenc.c`
- **Purpose:** DPX image encoder for selected RGB/gray planar/interleaved formats.
- **Key symbols/config:** `DPXContext`; format-specific writers (`encode_rgb48_10bit`, `encode_gbrp10`, `encode_gbrp12`); fixed DPX header size `1664`.
- **Dependencies:** `dpx.h`, image utils, codec/version helpers.
- **Integration role:** Builds DPX header metadata and serializes pixel payload with per-bit-depth packing/alignment.
- **Risks/limitations:** Limited pixfmt support list; warnings for unsupported color metadata mappings; some paths depend on precise endian/pixfmt interpretation.
- **Study notes:** For 10/12-bit, packing logic is custom and tightly tied to DPX conventions.

## `sources/multimedia/ffmpeg/libavcodec/dsd.c`
- **Purpose:** Core DSD-to-PCM conversion engine (table-initialized FIR + per-byte lookup acceleration).
- **Key symbols/config:** `ff_init_dsd_data`, `ff_dsd2pcm_translate`; static FIR half-taps `htaps`; lookup tables `ctables_lsbf/msbf`.
- **Dependencies:** reverse-bit table, threading once init, `dsd.h`.
- **Integration role:** Reusable DSP primitive used by DSD and DST decoders.
- **Risks:** Precision/performance sensitive; table generation and bit-order handling must remain consistent.
- **Study notes:** FIFO+symmetry trick halves runtime MAC cost by table pre-aggregation.

## `sources/multimedia/ffmpeg/libavcodec/dsd.h`
- **Purpose:** DSD conversion constants, per-channel state, and API declarations.
- **Key symbols/config:** `HTAPS`, `FIFOSIZE`, compile-time size guard, `DSDContext`.
- **Dependencies:** stdint/stddef.
- **Integration role:** Shared include for `dsd.c`, `dsddec.c`, `dstdec.c`.
- **Risks:** FIFO/tap constants are coupled to algorithm assumptions.
- **Study notes:** Context is minimal (`buf` + `pos`) and meant per channel.

## `sources/multimedia/ffmpeg/libavcodec/dsddec.c`
- **Purpose:** Raw DSD decoder wrappers producing float planar PCM through `ff_dsd2pcm_translate`.
- **Key symbols/config:** `decode_init`, threaded `dsd_channel`, codec variants (`LSBF/MSBF`, planar/interleaved).
- **Dependencies:** `dsd.h`, FF decode buffer/thread execution.
- **Integration role:** Registers four DSD decoders; converts packet bytes to PCM frame samples.
- **Risks:** Assumes packet layout matches codec-id bit order and channel arrangement; `priv_data` overwritten with allocated channel array.
- **Study notes:** Uses “silence pattern” prefill (`0x69` / reversed) to initialize filter history.

## `sources/multimedia/ffmpeg/libavcodec/dsicinaudio.c`
- **Purpose:** Decoder for Delphine CIN audio (delta-based 16-bit mono stream).
- **Key symbols/config:** `CinAudioContext` (`initial_decode_frame`, `delta`), `cinaudio_delta16_table`.
- **Dependencies:** channel layout API, clip/math helpers.
- **Integration role:** Initializes mono 8kHz default and decodes delta steps per byte into `S16`.
- **Risks:** First packet handling is stateful (optional initial seed sample); malformed short packets can desync state.
- **Study notes:** Decoder always mono; container/sample rate metadata may override defaults upstream.

## `sources/multimedia/ffmpeg/libavcodec/dsicinvideo.c`
- **Purpose:** Decoder for Delphine CIN paletted video with multiple compression modes (RLE/Huffman/LZSS + delta).
- **Key symbols/config:** triple bitmap buffers (`CUR/PRE/INT`), palette handling modes, per-frame `bitmap_frame_type` switch.
- **Dependencies:** bytestream/intread, FF frame/buffer APIs.
- **Integration role:** Reconstructs paletted frame, applies vertical flip into output, swaps current/previous frame buffers.
- **Risks:** Several custom decompressors with overread/underfill edge handling; unsupported frame types silently unhandled in switch (no default error).
- **Study notes:** Delta application against previous frame is central for frame types 34/36/39.

## `sources/multimedia/ffmpeg/libavcodec/dss_sp.c`
- **Purpose:** DSS Standard Play speech decoder (codebook + pitch + LPC synthesis pipeline).
- **Key symbols/config:** `DssSpContext`, `DssSpFrame/Subframe`; many static codec tables (filters, gains, combinatorial pulse map, sinc).
- **Dependencies:** bitreader, common math/clip macros, internal memory helpers.
- **Integration role:** `dss_sp_decode_frame` unpacks one fixed 42-byte compressed frame into 264 PCM samples.
- **Risks/limitations:** Highly table/bitstream-structure dependent; multiple custom fixed-point transforms can overflow if altered; warning path for unexpected pitch combinations.
- **Study notes:** Pipeline: unpack coeffs/filter -> generate excitation+fixed pulses -> synthesize subframes -> post-filter/resample-like `sinc` stage.

## `sources/multimedia/ffmpeg/libavcodec/dstdec.c`
- **Purpose:** DST (lossless compressed DSD) decoder producing intermediate DSD bits then converting to float PCM.
- **Key symbols/config:** `DSTContext` (arith coder, mapping tables, filters, DSD channel contexts), arithmetic decoding (`ac_get`), map/table readers, filter builder.
- **Dependencies:** Golomb + bitreader, reverse table, `dsd.h` converter.
- **Integration role:** Handles raw DSD pass-through packets or full DST arithmetic-coded frames; outputs PCM via per-channel DSD translator.
- **Risks/limitations:** Several spec features unsupported (`PATCHWELCOME` for nontrivial segmentation/mapping cases); strict bounds on channels/rates; complex bit-accurate arithmetic path sensitive to corruption.
- **Study notes:** Frame sample count is derived from sample rate (`588 * DSD_FS44`), and decoded bitstream is packed then immediately fed to `ff_dsd2pcm_translate`.

