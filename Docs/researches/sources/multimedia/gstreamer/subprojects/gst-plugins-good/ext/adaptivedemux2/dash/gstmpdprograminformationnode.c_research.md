# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdprograminformationnode.c

Source group: `group-024933-89d8c00be430`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdclient.c`
- **Purpose:** Main DASH MPD runtime client: parses MPD, resolves external XLink resources, builds period/representation/segment state, and emits next fragment/header requests.
- **Important symbols/config:** `GstMPDClient2`; `gst_mpd_client2_setup_media_presentation`, `gst_mpd_client2_setup_streaming`, `gst_mpd_client2_setup_representation`, `gst_mpd_client2_get_next_fragment`, `gst_mpd_client2_stream_seek`, `gst_mpd_client2_advance_segment`; profile flag `profile_isoff_ondemand`; XLink `onLoad` handling; `CUSTOM_WRAPPER_*` for external Period parsing.
- **Dependencies:** `gstmpdparser.*`, `gstmpdhelper.*`, `downloadhelper`, GStreamer core (`GstUri`, `GstBuffer`, clocks), GLib lists/arrays.
- **Integration role:** Core logic layer between parsed MPD tree and adaptivedemux download scheduling; determines URLs/timestamps/ranges for media and index fetches.
- **Risks:** Heavy in-place list mutation while iterating; mixed static/on-demand/live code paths; repeated time-scale conversions and repeat handling (`r < 0`) are correctness-sensitive; fetch failures can silently reduce available content.
- **Study notes:** Read in this order: parse/fetch functions -> period setup -> representation setup -> seek/advance -> fragment URI construction.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdclient.h`
- **Purpose:** Public API and state layout for `GstMPDClient2`.
- **Important symbols/config:** `struct _GstMPDClient2` fields (`mpd_root_node`, `periods`, `active_streams`, URI fields, profile flag, download helper); high-level streaming/seek/period-selection APIs.
- **Dependencies:** `gstmpdparser.h` (types like `GstActiveStream`, `GstMediaFragmentInfo`), `downloadhelper.h`.
- **Integration role:** Contract consumed by DASH demux code for MPD lifecycle, navigation, and URL/segment generation.
- **Risks:** Broad API surface with mutable internal pointers; callers must respect ordering (parse/setup before fragment access).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdcontentcomponentnode.c`
- **Purpose:** Implements MPD `ContentComponent` node object and XML serialization.
- **Important symbols/config:** Finalizer frees `lang/contentType/par` and descriptor lists (`Accessibility`, `Role`, `Rating`, `Viewpoint`); `get_xml_node` writes attributes and child descriptor nodes.
- **Dependencies:** `gstmpdparser.h` (descriptor free function), `gstmpdnode` virtual XML path, libxml helpers.
- **Integration role:** Parsed/serialized as child metadata inside AdaptationSet structures.
- **Risks:** Ownership correctness depends on descriptor/list allocation conventions.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdcontentcomponentnode.h`
- **Purpose:** Type declaration and struct fields for `ContentComponent`.
- **Important symbols/config:** RFC5646 `lang`, `contentType`, `par` ratio, descriptor lists.
- **Dependencies:** `gstmpdhelper.h`/base node types.
- **Integration role:** Data model used by parser and XML emitter for adaptation metadata.
- **Risks:** Struct stores raw pointers/lists; no encapsulation outside GObject lifecycle.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpddescriptortypenode.c`
- **Purpose:** Generic descriptor node implementation (`schemeIdUri`, `value`, dynamic node name).
- **Important symbols/config:** `gst_mpd_descriptor_type_node_new(name)`; XML output uses `self->node_name`.
- **Dependencies:** parser for creation/use, libxml for XML property handling.
- **Integration role:** Reused for multiple DASH descriptor tags (Role, Accessibility, ContentProtection, etc.).
- **Risks:** `node_name` must be valid XML element name; malformed input would propagate to output.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpddescriptortypenode.h`
- **Purpose:** Declaration of descriptor node type and constructor/free API.
- **Important symbols/config:** Fields `node_name`, `schemeIdUri`, `value`.
- **Dependencies:** MPD helper/base node stack.
- **Integration role:** Shared descriptor container across many node types.
- **Risks:** Caller-provided name drives serialization shape.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdhelper.c`
- **Purpose:** Parsing/util helpers (MPD type/SAP parsing, MIME-to-caps mapping, BaseURL composition, null-tolerant prefix compare).
- **Important symbols/config:** `gst_mpd_helper_get_mpd_type`, `gst_mpd_helper_get_SAP_type`, `gst_mpd_helper_mimetype_to_caps`, `gst_mpd_helper_combine_urls`, `gst_mpd_helper_strncmp_ext`.
- **Dependencies:** libxml property access, GStreamer `GstUri`, `gst/pbutils`.
- **Integration role:** Shared utility layer for parser/client and media type resolution.
- **Risks:** `strncmp_ext` returns `1` for either-null asymmetrically (nonstandard compare semantics); URL query handling strips/reapplies query parts and must stay consistent.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdhelper.h`
- **Purpose:** Shared enums/constants and helper function declarations.
- **Important symbols/config:** `GstMPDSAPType`, `GstMPDFileType`, `GstMPDXLinkActuate`, `GST_MPD_XLINK_ACTUATE_ON_LOAD_STR`.
- **Dependencies:** Core MPD node/helper headers.
- **Integration role:** Central header linking parser and node implementations to common types.
- **Risks:** Enum values are used across parsing and runtime decisions; ABI changes would ripple broadly.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdlocationnode.c`
- **Purpose:** MPD `Location` node object with content serialization.
- **Important symbols/config:** Single `location` string field; `get_xml_node` writes node text.
- **Dependencies:** parser for fill-in, XML helpers.
- **Integration role:** Supports manifest relocation hints in root MPD.
- **Risks:** Minimal; correctness mostly depends on parser input.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdlocationnode.h`
- **Purpose:** Declaration of `Location` node type.
- **Important symbols/config:** `gchar *location`.
- **Dependencies:** MPD helper base.
- **Integration role:** Data holder for MPD root `Location` entries.
- **Risks:** Raw pointer ownership lifecycle via GObject finalization.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdmetricsnode.c`
- **Purpose:** MPD `Metrics` node object and XML emit logic.
- **Important symbols/config:** `metrics` attribute, lists of `MetricsRanges` and `Reportings`.
- **Dependencies:** metrics-range node/free function, generic node list emit.
- **Integration role:** Carries DASH metrics metadata blocks from parser to model/output.
- **Risks:** `Reportings` list is serialized but parser currently only logs unknown reporting structure.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdmetricsnode.h`
- **Purpose:** Metrics node declaration.
- **Important symbols/config:** `metrics` string plus `MetricsRanges`/`Reportings` lists.
- **Dependencies:** MPD helper stack.
- **Integration role:** Type definition used by parser root handling.
- **Risks:** Incomplete reporting schema support by design.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdmetricsrangenode.c`
- **Purpose:** MPD `Range` subnode used under `Metrics`.
- **Important symbols/config:** `starttime` and `duration` (duration-typed values), XML serialization as attributes.
- **Dependencies:** XML helper duration functions.
- **Integration role:** Represents metrics collection windows.
- **Risks:** Defaults `0` may blur unset vs explicit zero without sentinel handling.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdmetricsrangenode.h`
- **Purpose:** Declaration of metrics range node.
- **Important symbols/config:** `guint64 starttime`, `duration`.
- **Dependencies:** helper/base node types.
- **Integration role:** model backing `Metrics` ranges.
- **Risks:** No explicit validity flags for optional fields.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdmultsegmentbasenode.c`
- **Purpose:** Common MultipleSegmentBase implementation for `SegmentList`/`SegmentTemplate`.
- **Important symbols/config:** properties `duration`, `start-number`; child pointers `SegmentBase`, `SegmentTimeline`, `BitstreamSwitching`; helper `gst_mpd_mult_segment_base_node_add_child_node`.
- **Dependencies:** segment base/timeline/url node modules.
- **Integration role:** Shared inheritance-like payload that parser/client rely on for timeline and numbering logic.
- **Risks:** Unit comment says “duration in seconds” while parser/client treat values with timescale semantics; needs careful interpretation.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdmultsegmentbasenode.h`
- **Purpose:** Declaration for mult-segment base type and child-node add helper.
- **Important symbols/config:** struct fields for duration/startNumber and three optional child nodes.
- **Dependencies:** helper headers, node types.
- **Integration role:** Struct embedded/extended by concrete segment container nodes.
- **Risks:** Public direct field access increases coupling.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdnode.c`
- **Purpose:** Base MPD node class glue for XML buffer/node polymorphism and list-child helpers.
- **Important symbols/config:** `gst_mpd_node_get_xml_buffer`, `gst_mpd_node_get_xml_pointer`, `gst_mpd_node_get_list_item`, `gst_mpd_node_add_child_node`.
- **Dependencies:** GObject vfunc dispatch; libxml node operations.
- **Integration role:** Core abstraction enabling every concrete MPD node to serialize itself.
- **Risks:** Null-node checks exist for pointer path but caller discipline still required for buffer path.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdnode.h`
- **Purpose:** Base derivable type declaration for all MPD nodes.
- **Important symbols/config:** vfuncs `get_xml_buffer` and `get_xml_node`; helper APIs for list/child serialization.
- **Dependencies:** GStreamer object system, xml helper.
- **Integration role:** Common interface contract across parser model objects.
- **Risks:** ABI-sensitive base class used everywhere.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdparser.c`
- **Purpose:** Full MPD XML parser and selected serialization/runtime helpers (URL template expansion, stream structs management).
- **Important symbols/config:** recursive parse functions for MPD tree; inheritance logic for SegmentBase/List/Template; `gst_mpdparser_get_mpd_root_node`; external node parsers (`get_external_*`); URL template validation (`validate_format`, RFC1738 ID checks); active stream helpers.
- **Dependencies:** libxml2 (`xmlReadMemory`, node traversal), `gstmpdhelper`, many concrete node types, `gst/pbutils` codec caps.
- **Integration role:** Produces in-memory MPD graph consumed by `gstmpdclient`; also provides template/media URL builders used at fragment fetch time.
- **Risks:** Large recursive parser with many optional-field branches; inheritance override semantics are subtle; partial handling of some elements (`Reporting`) and “generous” spec-violation tolerance can hide bad manifests.
- **Study notes:** Track three critical paths: root/period/adaptation parse order, segment inheritance resolution, template token expansion/validation.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdparser.h`
- **Purpose:** Public parser API plus runtime structs (`GstActiveStream`, `GstStreamPeriod`, `GstMediaSegment`, `GstMediaFragmentInfo`).
- **Important symbols/config:** `GST_MPD_DURATION_NONE`; parse entry points; URL/template helpers; stream memory lifecycle APIs.
- **Dependencies:** extensive node header set; `gstadaptivedemux.h`.
- **Integration role:** Shared contract between parser internals and MPD client/demux logic.
- **Risks:** Structs are mutable and shared; misuse can break client invariants (segment indices, active pointers).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdperiodnode.c`
- **Purpose:** `Period` node implementation with properties, finalization, XML output.
- **Important symbols/config:** properties `id/start/duration/bitstream-switching`; child lists (`AdaptationSets`, `Subsets`, `BaseURLs`); XLink fields.
- **Dependencies:** segment/list/template nodes, adaptation/subset/baseurl free/emit helpers.
- **Integration role:** Central container for adaptation sets and segment inheritance scopes.
- **Risks:** Period timing fields are in ms and widely reused; incorrect values cascade into segment timing/seek behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdperiodnode.h`
- **Purpose:** Declaration of period node data model.
- **Important symbols/config:** timing fields, bitstream flag, segment nodes, adaptation/baseurl lists, XLink (`xlink_href`, `actuate`).
- **Dependencies:** helper and segment node types.
- **Integration role:** Parsed period representation consumed by setup and streaming routines.
- **Risks:** `actuate` stored as `int` not enum type; loose typing may invite misuse.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdprograminformationnode.c`
- **Purpose:** Implements MPD `ProgramInformation` node parsing model output.
- **Important symbols/config:** fields `lang`, `moreInformationURL`, plus `Title/Source/Copyright`; XML serialization includes child text nodes.
- **Dependencies:** XML helpers and base node vfunc.
- **Integration role:** Carries descriptive metadata from manifest root.
- **Risks:** Mostly low-risk metadata path; ownership relies on consistent allocator usage from parser helpers.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdprograminformationnode.h`
- **Purpose:** Declaration of program information node.
- **Important symbols/config:** language/url and text child fields.
- **Dependencies:** helper/base node types.
- **Integration role:** Used by root-node parse/serialize path.
- **Risks:** No validation of text content beyond XML helper behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdreportingnode.c`
- **Purpose:** Minimal placeholder node for MPD `Reporting`.
- **Important symbols/config:** emits empty `<Reporting>` node; no additional fields.
- **Dependencies:** base node machinery.
- **Integration role:** Present for schema coverage, but parser currently treats reporting structure as unspecified.
- **Risks:** Functional gap: reporting attributes/content are not captured.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdreportingnode.h`
- **Purpose:** Type declaration for reporting node placeholder.
- **Important symbols/config:** empty struct beyond parent.
- **Dependencies:** helper/base node types.
- **Integration role:** Enables object creation/typing where reporting nodes are needed.
- **Risks:** Placeholder nature may surprise callers expecting parsed reporting data.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdrepresentationbasenode.c`
- **Purpose:** Shared representation-base attribute container and XML emitter for AdaptationSet/Representation/SubRepresentation.
- **Important symbols/config:** media properties (size/framerate/codecs/mime), capability derivation storage (`caps`), descriptor lists (`FramePacking`, `AudioChannelConfiguration`, `ContentProtection`), selected GObject properties.
- **Dependencies:** descriptor nodes, XML helpers, GStreamer caps.
- **Integration role:** Base class used by representation-like nodes; parsed values drive capability negotiation and stream selection.
- **Risks:** Mixed string/numeric storage for some fields (`audioSamplingRate` as string) and partial property exposure can create conversion edge cases.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdrepresentationbasenode.h`
- **Purpose:** Declaration of representation-base type and fields.
- **Important symbols/config:** all common representation attributes plus `GstCaps *caps`.
- **Dependencies:** helper types (`GstXMLRatio`, `GstXMLFrameRate`, `GstMPDSAPType`).
- **Integration role:** Structural foundation reused across representation hierarchy.
- **Risks:** Broad mutable public struct increases coupling and makes invariant enforcement harder.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdrepresentationnode.c`
- **Purpose:** Concrete `Representation` node implementation on top of representation-base.
- **Important symbols/config:** properties/fields `id`, `bandwidth`, `qualityRanking`, `dependencyId`, `mediaStreamStructureId`; child nodes `SegmentBase/Template/List`, `BaseURLs`, `SubRepresentations`.
- **Dependencies:** representation-base node helpers, segment/baseurl/subrepresentation node modules.
- **Integration role:** Primary selectable media rendition unit used by `gstmpdclient` for ABR-like picking and fragment URL generation.
- **Risks:** Correctness depends on required attributes (`id`, `bandwidth`) being validated by parser; serialization order/child consistency must match inheritance expectations.

