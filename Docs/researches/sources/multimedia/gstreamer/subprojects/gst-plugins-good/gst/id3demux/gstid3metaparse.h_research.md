# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/id3demux/gstid3metaparse.h

Source group: `group-024991-35550ca34cd3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/id3demux/gstid3demux.c`

- **Purpose**
  - Implements `id3demux`, a `GstTagDemux`-based plugin that detects/parses ID3v2 tags at stream start and ID3v1 tags at stream end, then forwards non-tag payload with metadata attached.
  - Also registers `id3metaparse` in the same plugin init unit.

- **Important symbols / configuration**
  - Property: `prefer-v1` (`DEFAULT_PREFER_V1 = FALSE`) controls merge precedence when both v1/v2 exist.
  - Constants: `ID3V1_TAG_SIZE=128`, `ID3V2_HDR_SIZE=GST_TAG_ID3V2_HEADER_SIZE`.
  - Virtuals wired in `gst_id3demux_class_init`:
    - `identify_tag` → `gst_id3demux_identify_tag`
    - `parse_tag` → `gst_id3demux_parse_tag`
    - `merge_tags` → `gst_id3demux_merge_tags`
  - Pad template sink caps: `application/x-id3`.
  - Tag helpers used: `gst_tag_get_id3v2_tag_size`, `gst_tag_list_from_id3v2_tag`, `gst_tag_list_new_from_id3v1`.

- **Dependencies**
  - GStreamer core/tag/pbutils (`gst/gst.h`, `gst/tag/tag.h`, `gst/pbutils/pbutils.h`), GLib i18n.
  - Internal header coupling: `gstid3demux.h`, `gstid3metaparse.h`.

- **Integration role**
  - Serves file-like streams containing ID3 wrappers; exposes merged `GstTagList` and relies on parent `GstTagDemux` flow for content passthrough/typefind behavior.
  - Plugin entrypoint `plugin_init` registers both elements: `id3metaparse` and `id3demux`.

- **Risks / edge cases**
  - `plugin_init` uses `res |= GST_ELEMENT_REGISTER(...)`; bitwise-OR can mask failure semantics (if first succeeds, later failure may still return nonzero).
  - `gst_buffer_extract` in marker detection assumes at least 3 bytes are available via parent min-size guarantees.
  - Merge policy is simple replace-order; conflicting frame semantics between ID3v1 and v2 may still surprise users.

- **Study notes**
  - `prefer-v1` behavior is implemented by ordering inputs to `gst_tag_list_merge(..., GST_TAG_MERGE_REPLACE)`.
  - Container format tag is explicitly added via pbutils codec-description helper, using sink template caps.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/id3demux/gstid3demux.h`

- **Purpose**
  - Declares `GstID3Demux` type and public registration/type macros for the `id3demux` element.

- **Important symbols / configuration**
  - Type macros: `GST_TYPE_ID3DEMUX`, `GST_ID3DEMUX`, `GST_IS_ID3DEMUX`, etc.
  - Struct layout:
    - `GstID3Demux` extends `GstTagDemux` with `gboolean prefer_v1`.
    - `GstID3DemuxClass` extends `GstTagDemuxClass`.
  - Exported APIs: `gst_id3demux_get_type()`, `GST_ELEMENT_REGISTER_DECLARE(id3demux)`.

- **Dependencies**
  - Direct dependency on `gst/tag/gsttagdemux.h`.

- **Integration role**
  - Defines ABI contract between implementation and plugin/type system; state field (`prefer_v1`) is shared with property handlers in `.c`.

- **Risks / edge cases**
  - Struct field changes impact ABI; this header must remain stable for plugin binary compatibility expectations.

- **Study notes**
  - Minimal header; behavior is almost entirely virtual-method driven via `GstTagDemuxClass`.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/id3demux/gstid3metaparse.c`

- **Purpose**
  - Implements `id3metaparse`, a `GstBaseParse` element for timed ID3 metadata streams (`meta/x-id3`), assembling complete ID3v2 packets and extracting tags.

- **Important symbols / configuration**
  - Pads:
    - Sink caps: `meta/x-id3`
    - Src caps: `meta/x-id3, parsed=true`
  - BaseParse hooks:
    - `start` sets `min_frame_size = GST_TAG_ID3V2_HEADER_SIZE`.
    - `handle_frame`:
      - skips delta buffers (`GST_BUFFER_FLAG_DELTA_UNIT`)
      - computes full tag size via `gst_tag_get_id3v2_tag_size`
      - waits until enough bytes accumulated
      - parses tags with `gst_tag_list_from_id3v2_tag`
      - merges tags with `gst_base_parse_merge_tags`
      - outputs one frame via `gst_base_parse_finish_frame(..., tag_size)`.
  - Registration via `GST_ELEMENT_REGISTER_DEFINE_CUSTOM` and `id3metaparse_element_init`.

- **Dependencies**
  - GStreamer base/audio/tag/pbutils APIs; internal header `gstid3metaparse.h`.

- **Integration role**
  - Intended after demuxers exposing timed ID3 tracks (e.g., metadata PID in transport streams); converts raw packetized metadata into parsed frame-aligned stream plus tag events.

- **Risks / edge cases**
  - `g_assert(buf_size >= header)` is debug-only protection; release behavior relies on BaseParse min-frame guarantees.
  - No explicit handling for invalid/zero/oversized ID3 length beyond parse helpers; robustness delegated to tag library behavior.
  - Delta buffers are fully skipped; correctness depends on upstream marking semantics.

- **Study notes**
  - Element is marked “Since: 1.28”, indicating relatively new timed-metadata support path.
  - Parser doesn’t transform payload content, mainly frame-boundary detection + tag extraction side effects.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/id3demux/gstid3metaparse.h`

- **Purpose**
  - Declares `GstId3MetaParse` element type and macros for the timed-ID3 parser.

- **Important symbols / configuration**
  - Type macros: `GST_TYPE_ID3_META_PARSE`, cast/check helpers.
  - Structs:
    - `GstId3MetaParse` extends `GstBaseParse` (no extra instance fields).
    - Class extends `GstBaseParseClass`.
  - Exported APIs: `gst_id3meta_parse_get_type()`, `GST_ELEMENT_REGISTER_DECLARE(id3metaparse)`.

- **Dependencies**
  - `gst/gst.h`, `gst/base/gstbaseparse.h`.

- **Integration role**
  - ABI/type declaration consumed by plugin registration and external type checks.

- **Risks / edge cases**
  - No private state means all behavior is runtime/frame-driven; future feature growth likely requires struct extension strategy.

- **Study notes**
  - Clean BaseParse subclass skeleton; most extension points are in class vfuncs set in `.c`.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/id3demux/meson.build`

- **Purpose**
  - Build definition for `id3demux` plugin shared library and doc source aggregation.

- **Important symbols / configuration**
  - Sources: `gstid3demux.c`, `gstid3metaparse.c`.
  - Headers tracked for docs: `gstid3demux.h`, `gstid3metaparse.h`.
  - Feature gate: `if get_option('id3demux').disabled() subdir_done()`.
  - Library target: `gstid3demux` installed into `plugins_install_dir`.
  - Dependencies: `gst_dep`, `gstbase_dep`, `gsttag_dep`, `gstpbutils_dep`.
  - Updates `plugin_sources` map for documentation tooling.

- **Dependencies**
  - Meson variables from parent scope: `gst_plugins_good_args`, `configinc`, `libsinc`, `plugins_install_dir`, dependency objects.

- **Integration role**
  - Hooks this subproject into gst-plugins-good plugin set and install pipeline; ensures both demux/parser elements ship together.

- **Risks / edge cases**
  - Correctness depends on external option definition (`id3demux`) and parent-provided dependency variables.
  - Misconfigured parent build context can fail this module despite local file correctness.

- **Study notes**
  - Plugin packaging is unified: one shared object contains both file-demux (`id3demux`) and timed-metadata parser (`id3metaparse`).

