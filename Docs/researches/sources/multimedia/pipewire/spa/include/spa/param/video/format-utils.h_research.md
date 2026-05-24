# Research: sources/multimedia/pipewire/spa/include/spa/param/video/format-utils.h

Source group: `group-025559-fbb075a1cc5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/spa/include/spa/param/video/chroma.h`
- Purpose: Defines chroma siting enums for raw video sampling geometry.
- Important symbols/config: `enum spa_video_chroma_site` plus convenience aliases (`JPEG`, `MPEG2`, `DV`, `COSITED`).
- Dependencies: None beyond C/C++ linkage guards.
- Integration role: Used by raw video format descriptors (`spa_video_info_raw.chroma_site`) and POD serialization keys elsewhere.
- Risks: Bitflag-style values mixed with semantic aliases; callers must treat it as flags, not strict ordinal enum.
- Study notes: `UNKNOWN=0`; `NONE` is a real value (`1<<0`), distinct from unknown.

### `sources/multimedia/pipewire/spa/include/spa/param/video/color-types.h`
- Purpose: Maps color-related enums to SPA type-info tables (string ↔ numeric metadata layer).
- Important symbols/config: `spa_type_video_color_range`, `spa_type_video_color_matrix`, `spa_type_video_transfer_function`, `spa_type_video_color_primaries`.
- Dependencies: `<spa/utils/type.h>`, `<spa/param/video/color.h>`.
- Integration role: Supports reflection/introspection and parsing of symbolic names in SPA type systems.
- Risks: Must stay synchronized with `color.h`; desync causes wrong names or missing enum values.
- Study notes: Tables are `static const` with `{0,0,NULL,NULL}` sentinel termination.

### `sources/multimedia/pipewire/spa/include/spa/param/video/color.h`
- Purpose: Canonical colorimetry model for video buffers/formats.
- Important symbols/config: enums for `range`, `matrix`, `transfer_function`, `primaries`; struct `spa_video_colorimetry`.
- Dependencies: None external in this file.
- Integration role: Embedded in raw format definitions and used during negotiation/conversion pipelines.
- Risks: Similar transfer functions (`BT709`, `BT601`, `BT2020_10`) are documented as functionally equivalent; misuse can still affect signaling/compliance.
- Study notes: `UNKNOWN=0` across enums simplifies optional/unspecified handling.

### `sources/multimedia/pipewire/spa/include/spa/param/video/dsp-utils.h`
- Purpose: Parse/build SPA POD `Format` objects for video `dsp` subtype.
- Important symbols/config: `spa_format_video_dsp_parse`, `spa_format_video_dsp_build`; modifier handling via `SPA_VIDEO_FLAG_MODIFIER`.
- Dependencies: POD parser/builder headers and `dsp.h`.
- Integration role: Used by top-level video format helpers to negotiate DSP-oriented video formats.
- Risks: Parse detects `DONT_FIXATE` (`SPA_VIDEO_FLAG_MODIFIER_FIXATION_REQUIRED`) but build path does not emit equivalent property flag.
- Study notes: Builder always sets media type/subtype, then conditionally emits `format` and `modifier`.

### `sources/multimedia/pipewire/spa/include/spa/param/video/dsp.h`
- Purpose: Data model for DSP video format info.
- Important symbols/config: `struct spa_video_info_dsp { format, flags, modifier }`, `SPA_VIDEO_INFO_DSP_INIT`.
- Dependencies: `<spa/param/video/raw.h>` for `enum spa_video_format` and shared flags concepts.
- Integration role: Union member in generic `spa_video_info`.
- Risks: Relies on shared flag semantics from raw video; future divergence could cause ambiguity.
- Study notes: Minimal struct, primarily for format + DRM/DMA-BUF modifier signaling.

### `sources/multimedia/pipewire/spa/include/spa/param/video/encoded.h`
- Purpose: Aggregator header for encoded video subtype definitions.
- Important symbols/config: Includes `h264.h` and `mjpg.h`.
- Dependencies: Those codec-specific headers.
- Integration role: Pulled by generic `format.h` for encoded union members.
- Risks: Does not include `h265.h` despite separate H.265 headers existing, so this aggregator is incomplete relative to available code.
- Study notes: Pure include shim, no symbols of its own.

### `sources/multimedia/pipewire/spa/include/spa/param/video/format-utils.h`
- Purpose: Top-level dispatcher for parsing/building any SPA video format subtype.
- Important symbols/config: `spa_format_video_parse`, `spa_format_video_build`; subtype switch on `SPA_MEDIA_SUBTYPE_*`.
- Dependencies: Generic format utils + raw/dsp/h264/h265/mjpg utils.
- Integration role: Main entry point for negotiation serialization/deserialization across video subtypes.
- Risks: Includes `h265-utils.h` but switch does not handle `SPA_MEDIA_SUBTYPE_h265`; H.265 path is currently unreachable here.
- Study notes: Returns `-EINVAL` for non-video media type and `-ENOTSUP`/`errno=ENOTSUP` for unsupported subtype.

### `sources/multimedia/pipewire/spa/include/spa/param/video/format.h`
- Purpose: Unified container for negotiated video format info.
- Important symbols/config: `struct spa_video_info` with `media_type`, `media_subtype`, and union of `raw/dsp/h264/mjpg`.
- Dependencies: generic format + raw/dsp/encoded headers.
- Integration role: Common structure used by parse/build APIs and callers.
- Risks: Union currently lacks H.265 member even though H.265-specific headers exist.
- Study notes: Media type/subtype must be checked before reading the union member.

### `sources/multimedia/pipewire/spa/include/spa/param/video/h264-utils.h`
- Purpose: POD parse/build helpers for H.264 video subtype.
- Important symbols/config: `spa_format_video_h264_parse`, `spa_format_video_h264_build`; fields `size`, `framerate`, `max_framerate`, `stream_format`, `alignment`.
- Dependencies: POD parser/builder + `h264.h`.
- Integration role: Called by generic format dispatcher for H.264 caps negotiation.
- Risks: Optional-field emission based on zero checks means zero-valued enums/fractions represent “unspecified”; callers must initialize predictably.
- Study notes: Builder emits media subtype `SPA_MEDIA_SUBTYPE_h264`.

### `sources/multimedia/pipewire/spa/include/spa/param/video/h264.h`
- Purpose: H.264 signaling schema for SPA format negotiation.
- Important symbols/config: `enum spa_h264_stream_format`, `enum spa_h264_alignment`, `struct spa_video_info_h264`.
- Dependencies: `<spa/param/format.h>` for rectangle/fraction types.
- Integration role: Data contract consumed by H.264 utilities and `spa_video_info` union.
- Risks: Unknown values are valid defaults; downstream must validate before encoder/decoder configuration.
- Study notes: Supports AVC/AVC3/bytestream transport distinctions.

### `sources/multimedia/pipewire/spa/include/spa/param/video/h265-utils.h`
- Purpose: POD parse/build helpers for H.265 subtype, parallel to H.264 helpers.
- Important symbols/config: `spa_format_video_h265_parse`, `spa_format_video_h265_build`.
- Dependencies: POD parser/builder + `h265.h`.
- Integration role: Intended for H.265 negotiation.
- Risks: Not wired into top-level `spa_format_video_parse/build` in provided `format-utils.h`, so integration appears partial.
- Study notes: Emits `SPA_MEDIA_SUBTYPE_h265` and codec-specific stream/alignment keys.

### `sources/multimedia/pipewire/spa/include/spa/param/video/h265.h`
- Purpose: H.265 signaling schema for format negotiation.
- Important symbols/config: `enum spa_h265_stream_format` (`HVC1`, `HEV1`, `BYTESTREAM`), `enum spa_h265_alignment`, `struct spa_video_info_h265`.
- Dependencies: `<spa/param/format.h>`.
- Integration role: Codec-specific type used by H.265 helper functions.
- Risks: If top-level unions/dispatchers omit H.265, this schema can exist but stay unused by generic paths.
- Study notes: Structure mirrors H.264 design for consistency.

### `sources/multimedia/pipewire/spa/include/spa/param/video/mjpg-utils.h`
- Purpose: POD parse/build helpers for Motion JPEG video subtype.
- Important symbols/config: `spa_format_video_mjpg_parse`, `spa_format_video_mjpg_build`.
- Dependencies: POD parser/builder + `mjpg.h`.
- Integration role: Generic dispatcher endpoint for MJPG caps.
- Risks: Only size/framerate/max_framerate are represented; no extra JPEG-specific negotiation knobs here.
- Study notes: Minimal encoded-video schema; straightforward optional-field behavior.

### `sources/multimedia/pipewire/spa/include/spa/param/video/mjpg.h`
- Purpose: MJPG info struct definition.
- Important symbols/config: `struct spa_video_info_mjpg { size, framerate, max_framerate }`.
- Dependencies: `<spa/param/format.h>`.
- Integration role: Union member for MJPG in generic video info.
- Risks: Sparse schema may force out-of-band handling for advanced MJPEG attributes.
- Study notes: Mirrors common timing/geometry fields used by other encoded subtypes.

### `sources/multimedia/pipewire/spa/include/spa/param/video/multiview.h`
- Purpose: Defines stereoscopic/multiview transport modes and related flags.
- Important symbols/config: `enum spa_video_multiview_mode`, `enum spa_video_multiview_flags`.
- Dependencies: None external in this file.
- Integration role: Referenced by raw video info for 3D/multiview interpretation.
- Risks: `SPA_VIDEO_MULTIVIEW_MODE_NONE = -1` is special and documented as “not carried on caps”; careless serialization can produce invalid caps signaling.
- Study notes: Contains both frame-packing modes and metadata-driven separated/frame-by-frame modes.

### `sources/multimedia/pipewire/spa/include/spa/param/video/raw-types.h`
- Purpose: Type-info/reflection tables for raw video formats, flags, and interlace modes.
- Important symbols/config: `spa_type_video_format[]`, `spa_type_video_flags[]`, `spa_type_video_interlace_mode[]`, helpers `spa_type_video_format_from_short_name` / `to_short_name`.
- Dependencies: `<spa/utils/type.h>`, `<spa/param/video/raw.h>`.
- Integration role: Bridges enum IDs to symbolic names for config/introspection/parsing.
- Risks: Large enum table must track `raw.h` exactly; omissions break name conversion.
- Study notes: Includes modern high-bit-depth and float RGB formats; helper defaults to `UNKNOWN`.

### `sources/multimedia/pipewire/spa/include/spa/param/video/raw-utils.h`
- Purpose: Core POD parse/build for raw video subtype plus RGB-format classifier helper.
- Important symbols/config: `spa_format_video_raw_parse`, `spa_format_video_raw_build`, `spa_format_video_is_rgb`.
- Dependencies: POD iter/parser/builder + `raw.h`.
- Integration role: Most feature-rich path in video negotiation (geometry, timing, interlace, multiview, chroma, colorimetry, modifier).
- Risks: Same modifier-fixation asymmetry as DSP utils (`DONT_FIXATE` read but not re-emitted); `multiview_mode` special `-1` can be emitted due to `!=0` check.
- Study notes: Builder suppresses fields when zero/unknown, so struct initialization discipline is important.

### `sources/multimedia/pipewire/spa/include/spa/param/video/raw.h`
- Purpose: Canonical raw video schema: pixel formats, flags, interlace modes, and full `spa_video_info_raw`.
- Important symbols/config: massive `enum spa_video_format`, `enum spa_video_flags`, `enum spa_video_interlace_mode`, `SPA_VIDEO_MAX_PLANES`, `SPA_VIDEO_MAX_COMPONENTS`, `SPA_VIDEO_INFO_RAW_INIT`.
- Dependencies: format base + chroma/color/multiview headers.
- Integration role: Central definition used by parsers/builders, type-info tables, and negotiated caps handling.
- Risks: Enum growth impacts ABI expectations and lookup tables; alias `SPA_VIDEO_FORMAT_DSP_F32 = SPA_VIDEO_FORMAT_RGBA_F32` can blur semantic intent.
- Study notes: Documentation notes GStreamer format alignment, helping cross-framework mapping.

### `sources/multimedia/pipewire/spa/include/spa/param/video/type-info.h`
- Purpose: Aggregator for video type-info headers.
- Important symbols/config: Includes `color-types.h` and `raw-types.h`.
- Dependencies: Those two type-info modules.
- Integration role: Single include for consumers needing video enum reflection metadata.
- Risks: Inherits any desync risk from underlying tables; no own logic.
- Study notes: Minimal umbrella header for convenient type registration/import.

