# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videoparsers/gstvideoparserselements.h

Source group: `group-024509-9f69b5db67ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `gstjpeg2000parse.c`
- **Purpose:** `GstBaseParse` element for JPEG2000 streams (`image/jp2`, `image/x-j2c`, `image/x-jpc`, striped variant), framing by codestream markers and normalizing caps.
- **Important symbols/config:**
  - Min frame constants (`GST_JPEG2000_PARSE_MIN_FRAME_SIZE`, J2C/J2K magic/box IDs).
  - Profile helpers: broadcast/IMF/part2 checks on `rsiz/capabilities`.
  - Core vfuncs: `handle_frame`, `set_sink_caps`, `pre_push_frame`, `sink_event`.
  - Negotiation path: `gst_jpeg2000_parse_negotiate()` decides output codec format from downstream allowed caps.
- **Dependencies:** `gst/base` (`GstBaseParse`, `GstByteReader`), `gstjpeg2000sampling` conversion helpers.
- **Integration role:** Turns potentially messy input (prefix bytes, J2C box, stripes, varying sampling/caps) into parsed frame-aligned buffers + fully described src caps (size/colorspace/sampling/profile/levels).
- **Risks:**
  - Caps-driven inference is complex; mismatched sink sampling triggers fallback heuristics that may hide bad upstream metadata.
  - Strict profile/level validation can reject unusual but decodable streams.
  - Heavy reliance on marker scanning and offsets; malformed streams can cause repeated “need more data” loops.
- **Study notes:** Follow state transitions of `parsed_j2c_box`, `frame_size`, `src_codec_format`; this file’s correctness is mostly about sync finding + caps consistency.

### `gstjpeg2000parse.h`
- **Purpose:** Public/internal type/state declaration and JPEG2000 profile constants used by parser.
- **Important symbols/config:**
  - `GstJPEG2000Parse` state: dimensions, sampling/colorspace, sink/src codec format, frame sizing flags.
  - Extensive profile bitmask constants (cinema, broadcast, IMF, part2).
  - `GST_JPEG2000_PARSE_MAX_SUPPORTED_COMPONENTS` = 4.
- **Dependencies:** GStreamer base classes + `gstjpeg2000sampling.h`.
- **Integration role:** Shared contract between parser implementation and plugin/type system.
- **Risks:** Profile bitmask semantics are subtle; misuse can misclassify stream capabilities.
- **Study notes:** Keep profile field comments close; they explain bit packing of main/sub-levels used in `.c`.

---

### `gstmpeg4videoparse.c`
- **Purpose:** MPEG-4 Part 2 elementary stream parser/framer (`video/mpeg mpegversion=4`, DivX variants), with config extraction/insertion and key-unit event handling.
- **Important symbols/config:**
  - Properties: `drop` (default true), `config-interval` (periodic codec_data insertion).
  - Frame detection via startcode scan (`gst_mpeg4_parse`, `gst_mpeg4vparse_process_sc`).
  - Config handling: VOL/VO parsing, `codec_data` caching, caps updates.
  - Force-key-unit queue/translation (`sink_event` + `src_event` + pre-push logic).
- **Dependencies:** `gst/codecparsers/gstmpeg4parser`, `gst/video` force-key-unit event APIs, `pbutils` codec tags.
- **Integration role:** Normalizes elementary stream into parsed frames with stable caps and optional in-band config for muxers/packetizers.
- **Risks:**
  - Stateful scanning (`last_sc`, `vol_offset`, etc.) is sensitive to discontinuities and partial buffers.
  - Config insertion duplicates/ordering logic can affect downstream mux compliance.
- **Study notes:** Read `handle_frame -> parse_frame -> pre_push_frame` together; that chain defines framing, keyframe marking, and config injection timing.

### `gstmpeg4videoparse.h`
- **Purpose:** Type/state definition for MPEG-4 parser.
- **Important symbols/config:** Parsing offsets/state flags, cached `config`, parsed `vol`, properties, pending force-key-unit event fields.
- **Dependencies:** `gstbaseparse`, `gstmpeg4parser`.
- **Integration role:** Shared state container for all parser vfuncs.
- **Risks:**
  - `vol_offset` is declared `gboolean` here but used like integer offset in `.c` (`-1`, byte positions). That is semantically inconsistent and fragile.
- **Study notes:** Verify header/implementation field type alignment before refactors.

---

### `gstmpegvideoparse.c`
- **Purpose:** MPEG-1/2 video parser/framer with sequence/picture parsing, caps derivation, metadata attachment, and optional GOP split.
- **Important symbols/config:**
  - Properties: `drop`, `gop-split`.
  - Start-code scanning and state machine (`gst_mpegv_parse_process_sc`).
  - Config parser for sequence + extensions; derives MPEG version/profile/level/interlace/framerate/PAR.
  - Optional `GstMpegVideoMeta` emission when downstream supports allocation meta.
  - User data parsing/pushing via `gstvideoparseutils`.
- **Dependencies:** `gstmpegvideoparser`, `gstmpegvideometa`, `pbutils`, `gstvideoparseutils`.
- **Integration role:** Provides robust elementary framing and richer metadata for downstream decoders/analytics.
- **Risks:**
  - Frame-boundary logic must handle interlaced field-pairs correctly (TSN checks); edge streams can stress this.
  - Many state flags reset per frame; missed reset could leak stale parse results.
- **Study notes:** Focus on `process_sc` and config-ext parsing loop; they drive most caps and framing behavior.

### `gstmpegvideoparse.h`
- **Purpose:** State/flags definitions for MPEG-1/2 parser.
- **Important symbols/config:** `FLAG_MPEG2`, sequence-extension flags, parse offsets, parsed header structs, per-frame update flags, user-data storage, properties.
- **Dependencies:** `gstmpegvideoparser`, local `gstvideoparseutils.h`.
- **Integration role:** Internal ABI for parser implementation.
- **Risks:** High state density; easy to break with partial refactors.
- **Study notes:** Distinguish long-lived stream config vs per-frame transient fields.

---

### `gstpngparse.c`
- **Purpose:** Simple PNG parser that syncs on PNG signature, parses chunk structure, and outputs full image frames ending at `IEND`.
- **Important symbols/config:**
  - `PNG_SIGNATURE`, min-frame sizing logic (initial + dynamic after seeing `IDAT` length).
  - Extracts width/height from `IHDR`, pushes updated caps.
  - Sends codec tag once in `pre_push_frame`.
- **Dependencies:** `GstByteReader`, `GstBaseParse`, `pbutils`.
- **Integration role:** Converts byte stream to complete PNG-frame buffers with parsed caps.
- **Risks:**
  - CRC/chunk semantic validation is minimal; parser trusts chunk boundaries more than full PNG correctness.
  - Signature resync scans may skip aggressively on heavily corrupted streams.
- **Study notes:** Good reference for minimal parser pattern: signature sync + chunk walk + `finish_frame` at terminal chunk.

### `gstpngparse.h`
- **Purpose:** Type/state declaration for PNG parser.
- **Important symbols/config:** cached `width`, `height`, `sent_codec_tag`.
- **Dependencies:** base GStreamer includes.
- **Integration role:** Small state carrier for parser lifecycle.
- **Risks:** Minimal; mostly straightforward.
- **Study notes:** No complicated state machine in header, all logic in `.c`.

---

### `gstvc1parse.c`
- **Purpose:** VC-1 parser/converter across multiple header/stream formats (`bdu`, `asf`, `sequence-layer-*`, `frame-layer`) with downstream negotiation and format conversion.
- **Important symbols/config:**
  - Enumerated format maps (`header_formats`, `stream_formats`, parse format map).
  - Stream-format detection heuristics in `detect`.
  - Negotiation + validation: `gst_vc1_parse_renegotiate`, `gst_vc1_parse_is_format_allowed`.
  - Core parsing: sequence header/layer/entrypoint handlers; BDU iteration; frame handling per input format.
  - Pre-push conversion helpers: ASF->BDU, frame-layer construction, sequence-layer push.
- **Dependencies:** `gstvc1parser`, `GstBaseParse`, `pbutils`, byte writer/reader utilities.
- **Integration role:** Central compatibility parser for VC-1 variants, aligning upstream quirks with downstream caps/format expectations.
- **Risks:**
  - Very high complexity from many format combinations; unsupported conversion branches return not-negotiated.
  - `set_caps` profile parsing uses `strcmp` conditions in a suspicious way (`strcmp(...)` used as truthy check); likely wrong profile assignment behavior.
  - Potential width/height interpretation confusion in sequence-layer handler (`vert_size` vs `horiz_size` assignment).
- **Study notes:** Best read in layers: (1) caps/detection, (2) frame parsing per input format, (3) pre-push conversions.

### `gstvc1parse.h`
- **Purpose:** Type enums and parser state for VC-1 format negotiation/parsing.
- **Important symbols/config:** input/output header+stream format enums, parsed header/layer buffers, renegotiation flags, timing/PAR fields, conversion state flags.
- **Dependencies:** `gstvc1parser`.
- **Integration role:** Shared state contract across parse, detect, renegotiate, conversion paths.
- **Risks:** Many interdependent flags (`renegotiate`, `update_caps`, `seq_layer_sent`, etc.); easy regression point.
- **Study notes:** Map each boolean to lifecycle phases (set_caps/start/frame/pre-push) to avoid confusion.

---

### `gstvideoparserselement.c`
- **Purpose:** One-time initialization for shared debug category (`videoparseutils_debug`) used by parser utilities.
- **Important symbols/config:** `videoparsers_element_init()` with `g_once_init_enter/leave`.
- **Dependencies:** GStreamer debug system.
- **Integration role:** Called from element registration macros in parser files.
- **Risks:** Low; only init plumbing.
- **Study notes:** Utility bootstrap, not parsing logic.

### `gstvideoparserselements.h`
- **Purpose:** Shared declarations for videoparser plugin registration and init helper.
- **Important symbols/config:** `GST_ELEMENT_REGISTER_DECLARE(...)` for all parser elements, `videoparsers_element_init`.
- **Dependencies:** GStreamer core.
- **Integration role:** Common registration header across parser units.
- **Risks:** Low; mainly declaration hygiene.
- **Study notes:** Useful inventory of parser elements in this submodule.

---

### `gstvideoparseutils.c`
- **Purpose:** Shared helpers to parse and attach video user-data metadata (CEA-708 CC, AFD, bar data, LCEVC payloads, HDR10+, unregistered SEI).
- **Important symbols/config:**
  - `gst_video_parse_user_data()` parses provider-specific ITU-T T.35 payloads.
  - `gst_video_push_user_data()` attaches metas to buffer if absent.
  - Static validators/parsers for bar/AFD semantics.
  - Unregistered SEI path with message array management.
- **Dependencies:** `gst/video` metas and SEI APIs, bit/byte readers, `gstlcevcmeta`.
- **Integration role:** Reused by parsers (e.g., MPEG video) to centralize metadata extraction/attachment logic.
- **Risks:**
  - Provider-specific branching is strict; unknown variants are ignored (safe but may drop useful metadata).
  - Metadata deduplication relies on “meta already exists” checks; upstream duplicates can still cause ambiguity in source of truth.
- **Study notes:** This file is effectively parser middleware for side-channel metadata, separate from frame boundary parsing.

### `gstvideoparseutils.h`
- **Purpose:** Public utility API and data structures/constants for parse-utils metadata workflow.
- **Important symbols/config:** IDs/type codes/provider codes, `GstVideoParseUserData`, unregistered-message structs, push/clear function prototypes.
- **Dependencies:** GStreamer base/video headers and ancillary/video metadata types.
- **Integration role:** Contract used by parser implementations to store interim user data and emit metas.
- **Risks:** Constant correctness is critical; wrong provider/type IDs silently break metadata extraction.
- **Study notes:** Keep this as reference for expected payload IDs and field semantics when adding new provider support.

