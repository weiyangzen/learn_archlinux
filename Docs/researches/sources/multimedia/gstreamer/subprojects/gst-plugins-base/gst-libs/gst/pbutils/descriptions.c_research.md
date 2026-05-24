# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/pbutils/descriptions.c

Source group: `group-024765-55c2ccc12e5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/pbutils/codec-utils.c`

**Purpose**
- Central codec helper implementation for pbutils: parses codec headers/extradata, derives profile/level/tier strings, mutates `GstCaps`, and converts between caps and RFC6381-like mime codec strings.

**Important symbols / configuration**
- AAC: `gst_codec_utils_aac_*` functions parse `AudioSpecificConfig`, map sample-rate indices, derive AAC profile/level, and set caps fields.
- H.264/H.265/H.266: `*_get_profile`, `*_get_level`, `*_get_tier`, `*_get_level_idc`, and `*_caps_set_*`; includes AVCC/HEVC parsing helpers.
- H.264 limits: `GstH264LevelLimits` table `_h264_levels` and `gst_codec_utils_h264_get_level_limits()` compute minimum compliant level from resolution/fps/bitrate/DPB constraints.
- VP9/VPX: VP9 level table, level estimation from caps, VPX caps normalization, and `vpcC` record creation.
- AV1: AV1 level conversions, AV1C↔caps conversion, AV1 codec string parsing/building.
- Opus: parse/create caps, parse/create OpusHead, and streamheader assembly.
- Generic mime codec conversion: `gst_codec_utils_caps_get_mime_codec()` and `gst_codec_utils_caps_from_mime_codec()`.

**Dependencies**
- GStreamer core/base types (`GstCaps`, `GstStructure`, `GstBuffer`, tag/caps APIs), bit/byte readers-writers, video colorimetry helpers.
- GLib utilities (`GString`, lists, `g_return_val_if_fail`, string conversion, memory management).
- Static profile/level lookup tables embedded in file.

**Integration role**
- Shared low-level utility layer used by parsers, muxers/demuxers, typefinders, and app-facing helpers to keep codec signaling consistent across pipeline negotiation, metadata, and HTTP/container codec string generation.

**Risks / edge cases**
- Many functions intentionally return `NULL`/`0` on unknown or underspecified data; callers must handle missing profile/level gracefully.
- Some mappings are heuristic or partial (`FIXME`s around AV1 level/tier handling, VP9 hardcoded level in one mime path, limited HEVC mime reverse parsing).
- Cap assumptions (`fixed`, `simple`, required fields present) are strict; malformed caps cause early failure.
- Bitstream profile inference for H.265 extension profiles is complex and sensitive to constraints flag interpretation.

**Study notes**
- Trace round-trip paths: caps → mime codec → caps for H264/H265/AV1/VP9.
- Pay attention to caps field names (`profile`, `base-profile`, `level`, `tier`, `codec_data`, `stream-format`), as they are contract points across plugins.
- Distinguish normative parsing vs fallback inference (especially VP9 level estimation and AV1 defaults).

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/pbutils/codec-utils.h`

**Purpose**
- Public API surface for codec-utils helpers implemented in `codec-utils.c`.

**Important symbols / configuration**
- Exposes codec families: AAC, H.264, H.265, H.266, VP9/VPX, AV1, MPEG-4 Part 2, Opus, and generic mime codec conversion.
- Defines `GstH264LevelLimits` struct and `gst_codec_utils_h264_get_level_limits()` API.
- Uses `GST_PBUTILS_API` for symbol export and ABI visibility.

**Dependencies**
- `gst/gst.h` and `gst/pbutils/pbutils-prelude.h` for core types/export macros.

**Integration role**
- Stable header consumed by other GStreamer modules/applications for codec metadata normalization and codec-string interoperability.

**Risks / edge cases**
- API returns many nullable/0 sentinel values; misuse can silently degrade metadata quality.
- Header promises broad behavior; implementation-specific `FIXME` limitations in `.c` should be considered by consumers expecting strict round-trip fidelity.

**Study notes**
- Treat this header as the contract; verify behavior per function family against implementation before relying on strict inverses.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/pbutils/descriptions.c`

**Purpose**
- Produces human-readable, localized descriptions for caps/formats/elements/protocol sources/sinks; maps caps to tags/extensions/flags for UI and missing-plugin messaging.

**Important symbols / configuration**
- `FormatFlags` + `FormatInfo` and large `formats[]` registry drive static/dynamic description behavior.
- `format_info_get_desc()` handles dynamic per-caps descriptions (raw audio/video, MPEG variants, H26x profiles, vendor codec versions, RTP naming, etc.).
- Public helpers:
  - `gst_pb_utils_get_codec_description()`
  - `gst_pb_utils_get_decoder_description()` / `_encoder_description()`
  - `gst_pb_utils_get_source_description()` / `_sink_description()`
  - `gst_pb_utils_add_codec_description_to_tag_list()`
  - `gst_pb_utils_get_caps_description_flags()`
  - `gst_pb_utils_get_file_extension_from_caps()`
- Internal helpers for profile nick→display name mapping and RTP special casing.

**Dependencies**
- GStreamer caps/tag APIs, audio/video format introspection, localization (`glib/gi18n-lib.h`), and pbutils private cleanup helpers (e.g., `copy_and_clean_caps`).

**Integration role**
- UX-facing translation layer between negotiated caps and user-visible strings (dialogs, missing-plugin messages, metadata tags, extension hints).

**Risks / edge cases**
- Static registry can drift from emerging codecs/profiles; unknown media types fall back to raw caps strings.
- Some strings are intentionally generic and some dynamic branches warn on unexpected fields.
- Correctness depends on cleaned/fixed caps; ambiguous caps reduce description quality.
- Profile display names rely on nick mappings that may not cover every profile emitted by newer components.

**Study notes**
- For debugging user-visible “missing decoder/encoder” text, start with `find_format_info()` and `format_info_get_desc()`.
- Extension inference is conservative; only a few types (notably `audio/mpeg`) get deeper per-field resolution.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/pbutils/descriptions.h`

**Purpose**
- Public declarations for description/tagging helpers and caps classification flags.

**Important symbols / configuration**
- `GstPbUtilsCapsDescriptionFlags` enum: container/audio/video/image/subtitle/tag/generic/metadata classification.
- Exposes public APIs for codec descriptions, element/protocol descriptions, tag insertion, flag extraction, and extension lookup.

**Dependencies**
- `gst/gstcaps.h`, `gst/gsttaglist.h`, and pbutils prelude export macros.

**Integration role**
- External contract used by apps/plugins that need user-facing format descriptions or caps category classification.

**Risks / edge cases**
- Flag semantics depend on `descriptions.c` lookup coverage; unknown caps produce no flags.
- Consumers should not assume every valid caps type maps to a rich description or extension.

**Study notes**
- Use flags + codec description together for robust UI decisions (icon/category + text), with fallback handling for unknown caps.

