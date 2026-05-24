# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdrepresentationbasenode.h

Source group: `group-024260-7d65c4eae2d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdclient.c`
- **Purpose:** Core DASH MPD runtime client: parses MPD into model, resolves xlink/external resources, builds active stream/segment state, performs representation/period selection, seek, and next-fragment URL/range generation.
- **Important symbols/config:** `GstMPDClient` lifecycle (`new/free/finalize`), period setup (`gst_mpd_client_setup_media_presentation`), representation setup (`gst_mpd_client_setup_representation`), fragment iteration (`get_next_fragment`, `advance_segment`, `stream_seek`), live timing helpers, and builder-style node mutation APIs (`set_period_node`, `set_representation_node`, etc.).
- **Dependencies/integration:** Uses `gstmpdparser.*` for XML/model parsing and URL template logic, `gstmpdhelper_combine_urls` for BaseURL chaining, `GstUriDownloader` for external XML fetches, and GStreamer time/URI APIs; this is the bridge between parsed MPD tree and demux download scheduling.
- **Risks/study notes:** Complex list mutation during xlink resolution (delete/insert while iterating), many inheritance fallbacks (Period/AdaptationSet/Representation) make edge cases hard to reason about, partial TODOs (e.g., audio channels), and temporal math (timescale/PTO/repeat/period clipping) is high-regression surface.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdclient.h`
- **Purpose:** Public interface for MPD client orchestration and stream navigation.
- **Important symbols/config:** `struct _GstMPDClient` state (`mpd_root_node`, `periods`, `active_streams`, `mpd_uri`, profile flags, downloader); APIs grouped around parse/setup, period/rep selection, segment stepping, metadata queries, and MPD tree mutation.
- **Dependencies/integration:** Pulls parser/node types from `gstmpdparser.h`; consumed by DASH demux logic needing fragment URIs and timing.
- **Risks/study notes:** API is broad and stateful; callers must respect init/setup ordering (`parse` -> `setup_media_presentation` -> `setup_streaming`) to avoid NULL-path failures.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdcontentcomponentnode.c`
- **Purpose:** Implements `ContentComponent` MPD node object serialization/finalization.
- **Important symbols/config:** `gst_mpd_content_component_get_xml_node`, lists for `Accessibility/Role/Rating/Viewpoint`, and properties `id/lang/contentType/par`.
- **Dependencies/integration:** Uses descriptor-node free helpers and XML helper setters; parser populates this node under `AdaptationSet`.
- **Risks/study notes:** Ownership mix (`xmlFree` for libxml strings, `g_slice_free` for ratio) requires consistent allocator discipline.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdcontentcomponentnode.h`
- **Purpose:** Declares `GstMPDContentComponentNode` data model.
- **Important symbols/config:** Fields mirror MPD schema (`id`, RFC5646 `lang`, `contentType`, `par`, descriptor lists).
- **Dependencies/integration:** Extends `GstMPDNode`; included by parser/adaptation set handling.
- **Risks/study notes:** No validation in struct itself; correctness depends on parser constraints.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpddescriptortypenode.c`
- **Purpose:** Generic descriptor node (`Accessibility`, `Role`, `ContentProtection`, etc.) with XML emit.
- **Important symbols/config:** `node_name`, `schemeIdUri`, `value`; `gst_mpd_descriptor_type_get_xml_node`.
- **Dependencies/integration:** Used widely by parser for descriptor-like child elements.
- **Risks/study notes:** `value` may hold raw XML string when no `value` attribute exists, so downstream consumers must not assume plain text semantics.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpddescriptortypenode.h`
- **Purpose:** Descriptor node type declaration and constructor/free API.
- **Important symbols/config:** `node_name` determines emitted XML element tag.
- **Dependencies/integration:** Shared utility node across many MPD element types.
- **Risks/study notes:** Callers must provide meaningful `name`; there is no schema-level enforcement here.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdhelper.c`
- **Purpose:** Parsing/utility helpers for MPD type/SAP parsing, mimetype->caps mapping, URL combination, and tolerant string-prefix comparison.
- **Important symbols/config:** `gst_mpd_helper_get_mpd_type`, `gst_mpd_helper_get_SAP_type`, `gst_mpd_helper_combine_urls`, `gst_mpd_helper_mimetype_to_caps`, `gst_mpd_helper_strncmp_ext`.
- **Dependencies/integration:** Central helper used by parser and client URL resolution path.
- **Risks/study notes:** `strncmp_ext` returns nonstandard semantics for NULL inputs; caps mapping is hardcoded and sparse; query extraction/removal in URL combine must stay consistent with fragment URL reconstruction.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdhelper.h`
- **Purpose:** Declares helper enums and utility API.
- **Important symbols/config:** `GstMPDSAPType`, `GstMPDFileType`, `GstMPDXLinkActuate`, constant `GST_MPD_XLINK_ACTUATE_ON_LOAD_STR`.
- **Dependencies/integration:** Included broadly across node/parser/client code.
- **Risks/study notes:** Shared enums are behavioral contracts; changing values impacts parser/client cross-file logic.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdlocationnode.c`
- **Purpose:** Implements MPD `<Location>` node storage and XML emission.
- **Important symbols/config:** `location` text content and `gst_mpd_location_get_xml_node`.
- **Dependencies/integration:** Parser appends these under root node; used for alternate MPD location handling.
- **Risks/study notes:** Very thin object; behavior depends on external users interpreting multiple locations.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdlocationnode.h`
- **Purpose:** Declares `GstMPDLocationNode`.
- **Important symbols/config:** Single `gchar *location` payload.
- **Dependencies/integration:** Root-node child type.
- **Risks/study notes:** No URI validation at node layer.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdmetricsnode.c`
- **Purpose:** Implements MPD `<Metrics>` node model/serialization.
- **Important symbols/config:** `metrics` attribute, `MetricsRanges` list, `Reportings` list.
- **Dependencies/integration:** Parser collects ranges; reporting substructure is mostly placeholder.
- **Risks/study notes:** `Reportings` list is emitted/finalized but parser currently logs unknown structure rather than parsing concrete data.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdmetricsnode.h`
- **Purpose:** Declares metrics node structure.
- **Important symbols/config:** Lists for range/reporting child nodes.
- **Dependencies/integration:** Used in root MPD node parse tree.
- **Risks/study notes:** Semantics of reporting entries remain underspecified in this code path.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdmetricsrangenode.c`
- **Purpose:** Implements `<Range>` child under Metrics.
- **Important symbols/config:** `starttime` and `duration` (stored as duration units parsed by helpers).
- **Dependencies/integration:** Created by parser metrics handling, serialized back to XML.
- **Risks/study notes:** No finalize override needed due to POD fields; correctness depends on duration parsing conventions.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdmetricsrangenode.h`
- **Purpose:** Declares metrics range node type.
- **Important symbols/config:** `guint64 starttime/duration`.
- **Dependencies/integration:** Companion type for metrics node.
- **Risks/study notes:** Comments say ms; parser helper semantics must remain aligned.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdmultsegmentbasenode.c`
- **Purpose:** Base implementation for SegmentList/SegmentTemplate shared fields and XML emission.
- **Important symbols/config:** Properties `duration`, `start-number`; child pointers `SegmentBase`, `SegmentTimeline`, `BitstreamSwitching`; helper `gst_mpd_mult_segment_base_node_add_child_node`.
- **Dependencies/integration:** Core inheritance target for parser when handling multi-segment constructs.
- **Risks/study notes:** Comment says duration in seconds while parser/client often treat as timescale units; unit consistency is critical.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdmultsegmentbasenode.h`
- **Purpose:** Declares shared multisegment base node struct/API.
- **Important symbols/config:** Struct embeds child nodes and start/duration knobs used in segment math.
- **Dependencies/integration:** Included by segment list/template/period/representation logic.
- **Risks/study notes:** `GstObject base` naming differs from many `parent_instance` patterns; mostly stylistic but worth noting during refactors.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdnode.c`
- **Purpose:** Abstract MPD node base utilities.
- **Important symbols/config:** Virtual dispatch for `get_xml_buffer`/`get_xml_node`, helpers to append list items/child nodes.
- **Dependencies/integration:** Every MPD node type inherits this contract.
- **Risks/study notes:** No safety around duplicate insertion or parent ownership; callers manage tree structure discipline.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdnode.h`
- **Purpose:** Base class declaration for all MPD nodes.
- **Important symbols/config:** `GstMPDNodeClass` vfuncs `get_xml_buffer` and `get_xml_node`.
- **Dependencies/integration:** Foundational polymorphic interface for serializer/parser ecosystem.
- **Risks/study notes:** Missing vfunc implementation yields silent FALSE/NULL paths; subclasses must wire methods deliberately.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdparser.c`
- **Purpose:** Main MPD XML parser plus helper routines for external xlink parsing, URL template expansion, and active-stream utilities.
- **Important symbols/config:** Parse pipeline (`gst_mpdparser_get_mpd_root_node` -> `parse_root` -> nested element parsers), inheritance-aware parsing for SegmentBase/List/Template, UTCTiming parsing, URL template validator/formatter (`validate_format`, `promote_format_to_uint64`, `gst_mpdparser_build_URL_from_template`).
- **Dependencies/integration:** Uses libxml2 (`xmlReadMemory` etc.), helper/node constructors, and provides core model consumed by `gstmpdclient`.
- **Risks/study notes:** Extensive recursive parsing with inheritance precedence rules is regression-prone; template parsing is strict and can reject malformed manifests; several forgiving behaviors (e.g., some schema violations tolerated) may hide bad manifests.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdparser.h`
- **Purpose:** Public parser API, stream runtime structs, and utility declarations.
- **Important symbols/config:** Runtime structs `GstStreamPeriod`, `GstMediaSegment`, `GstMediaFragmentInfo`, `GstActiveStream`; enum `GstStreamMimeType`; sentinel `GST_MPD_DURATION_NONE`.
- **Dependencies/integration:** Shared contract between parser and client; includes most node headers.
- **Risks/study notes:** Structs are mutable and widely accessed; no encapsulation means invariants are enforced by convention.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdperiodnode.c`
- **Purpose:** Implements MPD `<Period>` node object, properties, finalization, and XML serialization.
- **Important symbols/config:** Properties `id/start/duration/bitstream-switching`; child containers for SegmentBase/List/Template, AdaptationSets, Subsets, BaseURLs, and xlink fields.
- **Dependencies/integration:** Parser creates/fills; client consumes for period timeline and stream setup.
- **Risks/study notes:** Duration defaults to `G_MAXUINT64` while parser uses `GST_MPD_DURATION_NONE`; conversions between sentinel meanings require care.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdperiodnode.h`
- **Purpose:** Period node declaration.
- **Important symbols/config:** Contains both timeline data and child node lists, plus xlink metadata (`xlink_href`, `actuate`).
- **Dependencies/integration:** Central model object for period selection in client.
- **Risks/study notes:** `Subsets` comment says “Representation nodes” but type is subset list; potential documentation drift.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdprograminformationnode.c`
- **Purpose:** Implements `<ProgramInformation>` node parse/emit object.
- **Important symbols/config:** Fields `lang`, `moreInformationURL`, plus child text nodes `Title/Source/Copyright`.
- **Dependencies/integration:** Parser attaches to MPD root; serialization restores optional metadata block.
- **Risks/study notes:** All payload strings use `xmlFree`; allocator consistency is important if manually assigned elsewhere.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdprograminformationnode.h`
- **Purpose:** Declares program information node structure.
- **Important symbols/config:** Metadata text fields and constructor/free functions.
- **Dependencies/integration:** Root-level optional MPD descriptive metadata.
- **Risks/study notes:** No schema-level constraints on required children.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdreportingnode.c`
- **Purpose:** Minimal placeholder node for `<Reporting>`.
- **Important symbols/config:** Only emits empty `Reporting` XML node.
- **Dependencies/integration:** Referenced by metrics model but not deeply parsed.
- **Risks/study notes:** Feature incomplete; real reporting attributes/content are currently ignored.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdreportingnode.h`
- **Purpose:** Declares empty reporting node type.
- **Important symbols/config:** No payload fields.
- **Dependencies/integration:** Structural placeholder in metrics-related lists.
- **Risks/study notes:** Future schema extension point; currently low functional impact.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdrepresentationbasenode.c`
- **Purpose:** Implements shared RepresentationBaseType fields for AdaptationSet/Representation/SubRepresentation serialization and selected GObject properties.
- **Important symbols/config:** Media capability fields (`mimeType`, `codecs`, dimensions, frame rates, audioSamplingRate, SAP/coding flags), descriptor lists (`FramePacking`, `AudioChannelConfiguration`, `ContentProtection`), helper `gst_mpd_representation_base_node_get_list_item`.
- **Dependencies/integration:** Parser fills these attributes; client uses them for mime/caps and rendition filtering.
- **Risks/study notes:** `get_property` uses `atoi(self->audioSamplingRate)` without NULL guard and mutates `codingDependency` in getter path, both suspicious and worth targeted tests/fix.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdrepresentationbasenode.h`
- **Purpose:** Declares RepresentationBase node schema fields.
- **Important symbols/config:** Encodes most codec/media capability metadata common to multiple DASH element types.
- **Dependencies/integration:** Inheritance base for `GstMPDRepresentationNode`; also embedded conceptually in adaptation/subrepresentation parsing.
- **Risks/study notes:** Many optional pointers/lists; consumers must handle absent values defensively.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdrepresentationnode.c`
- **Purpose:** Implements concrete `<Representation>` node, extending RepresentationBase with ID/bandwidth and segment source structures.
- **Important symbols/config:** Properties `bandwidth`, `quality-ranking`; fields `id`, dependency vectors, `BaseURLs`, `SubRepresentations`, `SegmentBase/Template/List`; XML emit includes base extension plus segment nodes.
- **Dependencies/integration:** Parsed by parser, selected and managed at runtime by `gstmpdclient` for adaptation/segment fetching.
- **Risks/study notes:** Correct cleanup spans mixed containers and child node ownership; representation ID/bandwidth are treated as mandatory by parser.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdrepresentationnode.h`
- **Purpose:** Declares representation node structure and lifecycle API.
- **Important symbols/config:** Core adaptation variant identity and segment addressability fields (`id`, `bandwidth`, segment node pointers).
- **Dependencies/integration:** Central to bitrate selection, URL template resolution, and stream capability derivation.
- **Risks/study notes:** Fields are directly mutable; keeping parser/client assumptions aligned is essential (e.g., non-NULL `id`, valid bandwidth).

