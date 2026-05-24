# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audioparsers/gstaudioparserselements.h

Source group: `group-024969-2570d0d9a26f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audioparsers/gstaacparse.c`

- **Purpose**: Implements `aacparse` (`GstBaseParse` subclass) for AAC in `ADTS`, `ADIF`, `LOAS/LATM`, and `raw` forms, including optional conversion `ADTS <-> raw`.
- **Important symbols/config**
  - Pad caps define accepted/output MPEG audio and `stream-format` set `{raw, adts, adif, loas}`.
  - Core vfuncs: `start`, `stop`, `set_sink_caps`, `get_sink_caps`, `handle_frame`, `pre_push_frame`, `src_event`.
  - Header/frame constants: `ADIF_MAX_SIZE`, `ADTS_MAX_SIZE`, `LOAS_MAX_SIZE`, `ADTS_HEADERS_LENGTH`.
  - Stateful fields used heavily: `header_type`, `output_header_type`, `sample_rate`, `channels`, `mpegversion`, `object_type`, `frame_samples`.
- **Dependencies**
  - `gst/base/gstbitreader.h` for bit-level parsing.
  - `gst/pbutils/pbutils.h` + `gst_codec_utils_aac_*` helpers for profile/level and codec-data handling.
  - `GstBaseParse` APIs for sync recovery, min-frame sizing, rate/timestamping, passthrough.
- **Integration role**
  - Negotiates downstream caps and may adapt format to peer capability (e.g., strip ADTS to raw or prepend ADTS to raw).
  - Emits codec tags on first pushed frame (`GST_TAG_AUDIO_CODEC`).
  - Handles flush-stop by clearing cached LOAS config (`last_parsed_*`).
- **Risks / edge cases**
  - LOAS parser explicitly partial (“More data ignored” / “TBD” branches); uncommon LATM layouts may fail.
  - ADIF handling sets `channels=2` with FIXME notes; duration/seek behavior is limited for ADIF.
  - Conversion paths depend on negotiated `profile/rate/channels`; unsupported profile/channel/rate can fail ADTS header generation.
  - Resync logic can skip byte-by-byte on corruption; correctness good, but performance may degrade on noisy streams.
- **Study notes**
  - Trace flow: `set_sink_caps` (codec_data) vs dynamic detection in `handle_frame`.
  - Focus on `gst_aac_parse_set_src_caps()` for conversion and caps intersection behavior.
  - Review `gst_aac_parse_read_audio_specific_config()` and LOAS config parsing for spec compliance gaps.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audioparsers/gstaacparse.h`

- **Purpose**: Declares `GstAacParse` type, header-format enum, and parser state fields.
- **Important symbols/config**
  - `GstAacHeaderType`: `NOT_PARSED`, `UNKNOWN`, `ADIF`, `ADTS`, `LOAS`, `NONE`.
  - `GstAacParse` stores stream params (`object_type`, `bitrate`, `sample_rate`, `channels`, `mpegversion`, `frame_samples`) plus negotiation/output mode fields.
- **Dependencies**: `gst/gst.h`, `gst/base/gstbaseparse.h`.
- **Integration role**: Shared ABI/state contract between parser implementation and plugin registration.
- **Risks**: Most fields are mutable runtime state; incorrect reset/update ordering can create stale caps/timestamp behavior.
- **Study notes**: Map each struct field to where it is set/reset in `start`, `set_sink_caps`, frame parse path, and flush events.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audioparsers/gstac3parse.c`

- **Purpose**: Implements `ac3parse` / `eac3parse` framing, sync recovery, caps/timing extraction, and alignment handling (`frame` vs `iec61937`).
- **Important symbols/config**
  - Static spec tables: `frmsizcod_table`, `fscod_rates`, `acmod_chans`, `numblks`.
  - Frame parsing split: `gst_ac3_parse_frame_header_ac3()`, `_eac3()`, and dispatcher `_frame_header()`.
  - Supports upstream caps variants: `audio/x-ac3`, `audio/x-eac3`, `audio/ac3`, `audio/x-private1-ac3`.
  - Custom upstream event `"ac3parse-set-alignment"` to switch output alignment at runtime.
- **Dependencies**
  - `gst/base/base.h` (`GstBitReader`, `GstByteReader`).
  - `gst/pbutils/pbutils.h` for codec tag description.
  - `GstBaseParse` sync/min-frame APIs and chain function override.
- **Integration role**
  - Chooses chain path for `audio/x-private1-ac3` to strip 2-byte MPEG-PS private header before normal parsing.
  - Negotiates output caps with `alignment` and AC3/EAC3 media type.
  - For IEC61937 mode, aggregates enough E-AC3 blocks/substreams before output.
- **Risks / edge cases**
  - Alignment decision path has odd condition (`g_str_equal(str,"frame")==0`) that appears logically inverted and worth re-checking.
  - Dependent E-AC3 substreams (`sid != 0`) are marked `NO_FRAME`; timestamp adjustments are subtle and easy to regress.
  - Resync behavior relies on syncword checks and skip heuristics; malformed streams can increase scan churn.
- **Study notes**
  - Validate alignment state transitions (`set_alignment`, custom event, caps negotiation).
  - Follow `handle_frame` branching for IEC61937 vs frame mode; this is the main complexity hotspot.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audioparsers/gstac3parse.h`

- **Purpose**: Declares `GstAc3Parse` state and alignment enum.
- **Important symbols/config**
  - Alignment enum: `NONE`, `FRAME`, `IEC61937`.
  - Runtime state: `sample_rate`, `channels`, `blocks`, `eac`, `align`, `sent_codec_tag`, cached base chainfunc.
- **Dependencies**: `GstBaseParse` and standard GObject type macros.
- **Integration role**: Holds per-stream parse/timing state used by `gstac3parse.c`.
- **Risks**: `align` is accessed via atomics; consistency depends on event/caps/parse path coordination.
- **Study notes**: Correlate fields with reset points (`gst_ac3_parse_reset`) and places where caps or frame rate are updated.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audioparsers/gstamrparse.c`

- **Purpose**: Implements AMR narrowband/wideband parser (`amrparse`) with MIME-header detection and fixed-rate frame extraction.
- **Important symbols/config**
  - Mode-size tables: `block_size_nb`, `block_size_wb`.
  - Constants: `AMR_FRAMES_PER_SECOND=50`, `AMR_MIME_HEADER_SIZE=9`.
  - Detects file headers `#!AMR\n` and `#!AMR-WB\n`; sets output caps `audio/AMR` or `audio/AMR-WB`.
  - Uses `handle_frame` to validate frame header bits and compute frame size from mode.
- **Dependencies**
  - `gst/pbutils/pbutils.h` for first-frame codec tag.
  - `GstBaseParse` for min-frame, sync-loss handling, and frame-rate setup.
- **Integration role**
  - Converts sink caps naming (`audio/x-amr-*-sh`) to src media types and fixed rate/channel metadata.
  - `get_sink_caps` renames downstream expectations to accepted sink forms.
- **Risks / edge cases**
  - If header missing/invalid and `need_header` remains true, parser may repeatedly warn without progressing.
  - Minimal sync check (`(byte & 0x83)==0`) can produce false positives in random data; mitigated by next-frame check when out of sync.
- **Study notes**
  - Track `need_header` lifecycle (`start/stop`, setcaps path, parsed header path).
  - Verify behavior for headerless AMR transport variants (this implementation expects MIME-style header unless caps already identify stream type).

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audioparsers/gstamrparse.h`

- **Purpose**: Declares `GstAmrParse` object and state.
- **Important symbols/config**
  - Fields: `block_size` lookup pointer, `need_header`, `sent_codec_tag`, `header` length, `wide` mode flag.
- **Dependencies**: `gst/base/gstbaseparse.h`.
- **Integration role**: Lightweight state carrier for AMR parser’s header detection and frame sizing.
- **Risks**: `block_size` must be initialized correctly before frame parsing to avoid invalid indexing.
- **Study notes**: Ensure all paths set `block_size` (`setcaps` or parsed MIME header) before main parsing loop.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audioparsers/gstaudioparserselements.h`

- **Purpose**: Central declaration header for registering audio parser elements in this submodule.
- **Important symbols/config**
  - `GST_ELEMENT_REGISTER_DECLARE(...)` for `aacparse`, `amrparse`, `ac3parse`, `dcaparse`, `flacparse`, `mpegaudioparse`, `sbcparse`, `wavpackparse`.
- **Dependencies**: Core `gst/gst.h`.
- **Integration role**: Shared registration interface consumed by plugin init code (not shown here).
- **Risks**: Registration list drift vs actual implementation files causes build/runtime registration issues.
- **Study notes**: Cross-check declarations against plugin entrypoint implementation in the same subproject.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audioparsers/gstdcaparse.c`

- **Purpose**: Implements DTS/DCA parser (`dcaparse`) handling multiple sync encodings (16-bit/14-bit, LE/BE), frame extraction, and metadata/timestamp setup.
- **Important symbols/config**
  - Sync detection supports markers: `0x7FFE8001`, `0xFE7F0180`, `0x1FFFE800`, `0xFF1F00E8`.
  - Core parser funcs: `gst_dca_parse_parse_header`, `gst_dca_parse_find_sync`, `handle_frame`.
  - Supports `audio/x-private1-dts` via custom chain to strip 2-byte private header.
  - Emits detailed src caps including `depth`, `endianness`, `block-size`, `frame-size`.
- **Dependencies**
  - `gst/base/base.h` readers, `gst/pbutils/pbutils.h`, `GstBaseParse`.
  - DTS-specific constants from header (`DCA_MIN_FRAMESIZE`).
- **Integration role**
  - Converts raw/private DTS transport into framed `audio/x-dts` for decoders/muxers.
  - Detects optional DTS-HD extension substream and extends output frame size when present.
- **Risks / edge cases**
  - Deliberately avoids second-sync verification (bug workaround); can be more permissive on corrupted streams.
  - 14-bit frame-size conversion uses integer scaling with FIXME about rounding.
  - Parser state `last_sync` optimizes scanning but can bias recovery path if stream form changes mid-flow.
- **Study notes**
  - Examine `parse_header` bit-unpacking for 14-bit modes; this is correctness-critical.
  - Review DTS-HD extension detection logic after core frame for boundary safety.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audioparsers/gstdcaparse.h`

- **Purpose**: Declares `GstDcaParse` state and DTS frame-size constants.
- **Important symbols/config**
  - Constants: `DCA_MIN_FRAMESIZE 96`, `DCA_MAX_FRAMESIZE 18725`.
  - State: `rate`, `channels`, `depth`, `endianness`, `block_size`, `frame_size`, `last_sync`, `sent_codec_tag`, saved base chainfunc.
- **Dependencies**: `GstBaseParse`.
- **Integration role**: Defines runtime metadata contract for `gstdcaparse.c`.
- **Risks**: Large range and multiple sync modes increase chance of subtle state inconsistency if reset logic regresses.
- **Study notes**: Validate that every stream restart/flush path reinitializes `last_sync` and negotiated fields.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audioparsers/gstflacparse.c`

- **Purpose**: Full FLAC parser (`flacparse`) for metadata blocks + audio frames, with streamheader construction, timestamp/offset generation, optional checksum validation, TOC/tags propagation, and seek index support.
- **Important symbols/config**
  - Property: `check-frame-checksums` (default `FALSE`) controls per-frame CRC16 verification rigor.
  - State machine: `INIT -> HEADERS -> (optional GENERATE_HEADERS) -> DATA`.
  - CRC tables/utilities: `crc8_table`, `crc16_table` used for header/frame integrity checks.
  - Key routines: frame-header parser/validator, metadata block handlers (`STREAMINFO`, `VORBIS_COMMENT`, `SEEKTABLE`, `CUESHEET`, `PICTURE`), header generation for headerless streams.
- **Dependencies**
  - `gst/tag/tag.h`, `gst/audio/audio.h`, `gst/base/base.h`, `gst/pbutils/pbutils.h`.
  - `GstBitReader`/`GstByteReader` and `GstBaseParse` convert/src_event/index APIs.
- **Integration role**
  - Produces framed `audio/x-flac` with `streamheader` caps needed by muxers (especially Ogg workflows).
  - Pushes parsed tags and TOC downstream; handles `TOC_SELECT` upstream by translating into seek events.
  - Builds index entries from FLAC seektable when byte offset base becomes known.
- **Risks / edge cases**
  - Complex frame-validation heuristics (including suspect-start/end + optional CRC) can trade false positives vs latency.
  - Headerless stream handling can generate synthetic headers but warns for variable block-size streams.
  - Strategy mismatch workaround (`force_variable_block_size`) indicates real-world nonconformant files; timestamp math depends on this decision.
  - Caps-change handling drains and resets parser; midstream format transitions remain sensitive.
- **Study notes**
  - Start with state transitions and when headers are pushed/dropped manually.
  - Inspect timestamp/offset derivation in `DATA` state, especially fixed vs variable blocking strategy.
  - Review metadata parsing paths for side effects (`tags`, `toc`, `seektable`, `streamheader` assembly).

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audioparsers/gstflacparse.h`

- **Purpose**: Declares `GstFlacParse` object, states, and parsing metadata cache.
- **Important symbols/config**
  - `GstFlacParseState` enum (`INIT`, `HEADERS`, `GENERATE_HEADERS`, `DATA`).
  - Stores STREAMINFO fields, current-frame derived fields, tag/TOC/header/seektable objects, and behavior flags (`check_frame_checksums`, `force_variable_block_size`, `strategy_checked`).
- **Dependencies**: `GstBaseParse`, GStreamer core/tag types.
- **Integration role**: Shared state backbone for FLAC parser’s multi-phase behavior.
- **Risks**: Many interdependent fields; partial resets can leak stale assumptions (e.g., block strategy, first sample number, pending headers).
- **Study notes**: Verify `start/stop/reset/finalize` coverage against all owned allocations and stateful parsing variables.

