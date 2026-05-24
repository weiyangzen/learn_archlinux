# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/riff/riff-prelude.h

Source group: `group-024768-fa401ced5db7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/riff/meson.build`
- **Purpose**: Builds and installs the `gstriff` helper library (`gstreamer-riff-1.0`) plus headers and pkg-config metadata.
- **Important symbols/config**:
  - `riff_sources`, `riff_headers`
  - `gstriff = library('gstriff-@0@'...)`
  - Compile defs: `-DBUILDING_GST_RIFF`, `-DG_LOG_DOMAIN="GStreamer-RIFF"`
  - `riff_deps = [audio_dep, tag_dep]`
  - `meson.override_dependency(pkg_name, riff_dep)`
  - GIR explicitly disabled due to naming convention mismatch.
- **Dependencies**: GStreamer core deps via `gst_dep`; explicit audio/tag libs.
- **Integration role**: Exposes RIFF parsing/caps APIs as a reusable internal/public gst-libs component for other plugins/elements.
- **Risks**:
  - GIR disabled means no introspection/bindings support.
  - ABI/version wiring (`libversion`, `soversion`) must stay aligned with project-wide settings.
- **Study notes**: Track how `override_dependency` lets subprojects consume this target without system pkg lookup.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/riff/riff-ids.h`
- **Purpose**: Central RIFF constant/ABI header: FOURCC tags, list/fcc IDs, codec IDs, and packed RIFF struct layouts.
- **Important symbols/config**:
  - RIFF tags (`GST_RIFF_TAG_*`), list types (`GST_RIFF_LIST_*`), stream types (`GST_RIFF_FCC_*`)
  - Massive audio format ID table (`GST_RIFF_WAVE_FORMAT_*`)
  - Structs: `gst_riff_strh`, `gst_riff_strf_vids`, `gst_riff_strf_auds`, `gst_riff_strf_iavs`, `gst_riff_index_entry`, `gst_riff_dmlh`, `gst_riff_acid`
- **Dependencies**: `gst/gst.h`, `riff-prelude.h`; uses `GST_MAKE_FOURCC`.
- **Integration role**: Shared contract between parsing (`riff-read`) and caps mapping (`riff-media`).
- **Risks**:
  - Duplicated/legacy IDs and comment-marked uncertain values can cause ambiguity.
  - Struct compatibility depends on exact field assumptions and endianness conversion in parsers.
- **Study notes**: Use this as the authoritative map when tracing unknown FOURCC/codec-ID behavior.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/riff/riff-media.c`
- **Purpose**: Converts RIFF codec identifiers + stream headers/extradata into `GstCaps` for video/audio/iavs; also generates template caps.
- **Important symbols/config**:
  - `gst_riff_create_video_caps`, `gst_riff_create_audio_caps`, `gst_riff_create_iavs_caps`
  - Channel layout helpers: `layout_mapping`, `gst_riff_wavext_add_channel_mask`, `gst_riff_wave_add_default_channel_mask`
  - Template constructors: `gst_riff_create_*_template_caps`
  - Handles WAVE_FORMAT_EXTENSIBLE parsing including GUID dispatch and recursive fallback.
- **Dependencies**: `riff-ids.h`, `riff-media.h`, `gst/audio/audio.h`, core caps/buffer APIs.
- **Integration role**: Core type negotiation bridge for demuxers/parsers reading RIFF/AVI/WAV headers.
- **Risks**:
  - Very large switch tables are maintenance-heavy; alias coverage drift is likely.
  - Some paths mutate `strf` fields (repairing invalid headers), which can surprise callers.
  - Partial/legacy mappings (FIXME comments, fallback defaults) may produce imperfect caps.
  - Channel reorder logic depends on correct masks and downstream expectations.
- **Study notes**: When debugging decode failures, verify produced caps fields (`format`, `codec_data`, `channel-mask`, `block_align`) against downstream decoder requirements.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/riff/riff-media.h`
- **Purpose**: Public declarations for RIFF-to-caps creation and template-cap builders.
- **Important symbols/config**:
  - API exports via `GST_RIFF_API`
  - Prototypes for `gst_riff_create_video_caps`, `gst_riff_create_audio_caps`, `gst_riff_create_iavs_caps`
  - `channel_reorder_map[18]` output contract for audio.
- **Dependencies**: `glib.h`, `gst/gst.h`, `riff-ids.h`.
- **Integration role**: Consumer-facing interface for RIFF media typing logic.
- **Risks**:
  - Caller ownership/lifetime expectations (buffers, optional pointers) must match implementation behavior.
  - Header comment typo (“Create caos”) indicates older docs may be imprecise.
- **Study notes**: Treat parameters as nullable per comments, but validate per-call path before relying on outputs like reorder maps.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/riff/riff-prelude.h`
- **Purpose**: Export/import macro prelude for the RIFF library ABI.
- **Important symbols/config**:
  - `GST_RIFF_API` -> `GST_API_EXPORT` when `BUILDING_GST_RIFF`, else `GST_API_IMPORT`.
- **Dependencies**: `gst/gst.h`; compile define set in Meson.
- **Integration role**: Ensures correct symbol visibility for shared library consumers.
- **Risks**: Misconfigured `BUILDING_GST_RIFF` leads to wrong linkage semantics.
- **Study notes**: Keep this pattern consistent with other gst-libs preludes to avoid platform-specific export issues.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/riff/riff-read.c`
- **Purpose**: RIFF binary parsing helpers for chunk IO, file headers, stream headers (`strh/strf`), and INFO metadata tags.
- **Important symbols/config**:
  - Pull-mode chunk reader: `gst_riff_read_chunk` (auto-skips `JUNK/JUNQ`)
  - In-buffer parser: `gst_riff_parse_chunk`
  - Header and structure parsers: `gst_riff_parse_file_header`, `gst_riff_parse_strh`, `gst_riff_parse_strf_vids/auds/iavs`
  - Metadata parser: `gst_riff_parse_info` + internal `parse_tag_value`
  - Endianness fixups under `#if (G_BYTE_ORDER == G_BIG_ENDIAN)`.
- **Dependencies**: `gst/gstutils.h`, `gst/tag/tag.h`, RIFF IDs/structs from headers.
- **Integration role**: Supplies normalized parsed data and taglists that feed `riff-media` cap creation and element metadata.
- **Risks**:
  - Short-read fallback paths may truncate chunks (`parse_chunk` shortcut) and continue.
  - Strict size assumptions can reject malformed-but-playable files.
  - Tag decoding depends on environment-based encoding hints and deserialization success.
- **Study notes**: For parser bugs, trace offset progression (`GST_ROUND_UP_2`) and ownership transfer (`takes ownership of @buf`) first.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/riff/riff-read.h`
- **Purpose**: Public declarations for RIFF reading/parsing utilities and init routine.
- **Important symbols/config**:
  - `gst_riff_read_chunk`, `gst_riff_parse_*`, `gst_riff_parse_info`, `gst_riff_init`
  - API export macro `GST_RIFF_API`.
- **Dependencies**: `glib.h`, `gst/gst.h`, `riff-ids.h`.
- **Integration role**: Contract layer used by RIFF-aware demuxers/parsers to avoid duplicating binary parsing logic.
- **Risks**: API consumers must follow ownership and expected buffer layout conventions or encounter subtle parse failures.
- **Study notes**: Pair each prototype with its `.c` comment block; ownership semantics are documented there, not in type signatures.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/riff/riff.c`
- **Purpose**: Library init and debug category setup.
- **Important symbols/config**:
  - `GST_DEBUG_CATEGORY (riff_debug);`
  - `gst_riff_init()` initializes `"riff"` debug category.
- **Dependencies**: `gst/gst.h`, `riff-read.h`.
- **Integration role**: Enables consistent RIFF debug logging across helper functions.
- **Risks**: If init is skipped by callers, debug category behavior may be reduced/inconsistent.
- **Study notes**: Minimal but foundational; useful anchor when searching RIFF debug output paths.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/riff/riff.h`
- **Purpose**: Umbrella include for the RIFF helper library.
- **Important symbols/config**:
  - Re-exports `riff-prelude.h`, `riff-ids.h`, `riff-media.h`, `riff-read.h`.
- **Dependencies**: All RIFF subheaders.
- **Integration role**: Single entry point for consumers that need full RIFF API surface.
- **Risks**: Broad include can increase compile coupling; consumers may pull more than needed.
- **Study notes**: Prefer this for convenience in app/plugin code; prefer granular headers in low-level/internal compile-sensitive paths.

