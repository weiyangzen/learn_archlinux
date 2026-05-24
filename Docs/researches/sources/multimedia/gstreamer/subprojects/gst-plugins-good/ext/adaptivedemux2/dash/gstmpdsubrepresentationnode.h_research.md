# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdsubrepresentationnode.h

Source group: `group-024934-24b925f7af79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdrepresentationnode.h`
- **Purpose:** Defines the DASH `Representation` node object shape (no implementation here).
- **Important symbols/config:** `GstMPDRepresentationNode2` (aliased to `GstMPDRepresentationNode`), fields like `id`, `bandwidth`, `qualityRanking`, `dependencyId`, `BaseURLs`, `SubRepresentations`, and mutually alternative segment descriptors (`SegmentBase`, `SegmentTemplate`, `SegmentList`).
- **Dependencies:** Inherits `GstMPDRepresentationBaseNode`; includes segment node headers.
- **Integration role:** Core per-quality-stream container under AdaptationSet/Period in MPD tree.
- **Risks/study notes:** Header exposes raw ownership pointers/lists; correctness depends on matching free logic in corresponding `.c` and parser code.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdrootnode.c`
- **Purpose:** Implements MPD root object lifecycle, properties, and XML serialization (`<MPD>` document output).
- **Important symbols/config:** GObject properties for namespaces, IDs, profile/type, date-times, and key durations; `get_xml_node()`/`get_xml_buffer()` virtuals.
- **Dependencies:** `gstmpdparser.h`, libxml2 APIs, `gst_xml_helper_*`, many child-node free functions.
- **Integration role:** Top-level manifest emitter; aggregates `BaseURLs`, `Locations`, `ProgramInfos`, `Periods`, `Metrics`, `UTCTimings`.
- **Risks/study notes:**  
  - Some MPD fields (`timeShiftBufferDepth`, `suggestedPresentationDelay`, etc.) are serialized but not exposed as properties here.  
  - Uses `schemaLocation` attribute without explicit `xsi:` prefix in setter call, which may impact strict consumers.  
  - Property enum names contain typos (`AVAILABILTY`) but internal behavior is consistent.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdrootnode.h`
- **Purpose:** Declares MPD root node struct and factory/free APIs.
- **Important symbols/config:** `GstMPDRootNode2` fields mirror MPD root attributes and top-level child lists.
- **Dependencies:** Inherits `GstMPDNode` (declared as `GstObject` field; type macro binds to MPD base class).
- **Integration role:** Shared state contract for parser/serializer/manipulation code.
- **Risks/study notes:** Duration units are documented as ms; callers must keep unit consistency across parser and serializer paths.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdsegmentbasenode.c`
- **Purpose:** Implements `<SegmentBase>` node serialization and cleanup.
- **Important symbols/config:** Fields serialized: `timescale`, `presentationTimeOffset`, `indexRange`, `indexRangeExact`, plus optional child nodes `Initialization`/`RepresentationIndex`.
- **Dependencies:** `gstmpdurltypenode` free/add-child routines and XML helper setters.
- **Integration role:** Base segment addressing model used when MPD uses index/range-based access.
- **Risks/study notes:** `indexRangeExact` is only emitted when `indexRange` exists, which couples two attributes and may hide explicit false/true states when range is absent.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdsegmentbasenode.h`
- **Purpose:** Declares `SegmentBase` node shape and constructor/free APIs.
- **Important symbols/config:** Holds byte range struct (`GstXMLRange`) and URL-type subnodes.
- **Dependencies:** `gstmpdnode.h`, `gstmpdurltypenode.h`.
- **Integration role:** Data model consumed by parser and emitted by XML serializer.
- **Risks/study notes:** Contains an autoptr-clear alias macro that appears unrelated (`GstMPDMultSegmentBaseNode` naming), worth checking for copy/paste artifact.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdsegmentlistnode.c`
- **Purpose:** Implements `<SegmentList>` node lifecycle, serialization, and append helper.
- **Important symbols/config:** `SegmentURL` list, `xlink_href`, `actuate`; `gst_mpd_segment_list_node_add_segment()`.
- **Dependencies:** Inherits `GstMPDMultSegmentBaseNode`; uses segment-URL node free function.
- **Integration role:** Explicit segment-by-segment addressing path for DASH manifests.
- **Risks/study notes:** Serializes attribute as `"xlink_href"` (underscore) instead of namespace form (`xlink:href`), likely interoperability risk.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdsegmentlistnode.h`
- **Purpose:** Declares `SegmentList` node structure/API.
- **Important symbols/config:** Child list of `GstMPDSegmentURLNode`, xlink metadata fields.
- **Dependencies:** `gstmpdmultsegmentbasenode.h`, `gstmpdsegmenturlnode.h`, helper enums.
- **Integration role:** Container node used under Representation/Adaptation contexts when full list is provided.
- **Risks/study notes:** Ownership of appended segment nodes is transfer-like but implicit; callers must not double free.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdsegmenttemplatenode.c`
- **Purpose:** Implements `<SegmentTemplate>` properties, serialization, and object lifecycle.
- **Important symbols/config:** GObject properties: `media`, `index`, `initialization`, `bitstream-switching`.
- **Dependencies:** Inherits `GstMPDMultSegmentBaseNode`; XML helper string setters.
- **Integration role:** Template-driven segment URL generation model (common in live/VOD DASH).
- **Risks/study notes:** Only template-specific attributes are emitted here; inherited timing/number/template-base fields are expected to be handled by parent classes/parser paths.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdsegmenttemplatenode.h`
- **Purpose:** Declares template node struct and APIs.
- **Important symbols/config:** Four string attributes map directly to MPD template attributes.
- **Dependencies:** `gstmpdmultsegmentbasenode.h`.
- **Integration role:** Shared state representation for parser and writer for template addressing.
- **Risks/study notes:** No explicit validation of template syntax here; validation must happen elsewhere.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdsegmenttimelinenode.c`
- **Purpose:** Implements `<SegmentTimeline>` node with cloning support.
- **Important symbols/config:** Uses `GQueue S` of `GstMPDSNode`; `clone()` deep-copies each `S` entry.
- **Dependencies:** `gst_mpd_s_node_free/clone`, queue iteration helpers.
- **Integration role:** Timeline expansion metadata for template/list models.
- **Risks/study notes:** Queue element type is convention-based (void pointers); type safety relies on disciplined inserts.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdsegmenttimelinenode.h`
- **Purpose:** Declares segment timeline node.
- **Important symbols/config:** `GQueue S` stores ordered `<S>` elements.
- **Dependencies:** Base `GstMPDNode`.
- **Integration role:** Common reusable timeline container for DASH segment timing.
- **Risks/study notes:** Clone/free semantics are provided; callers should prefer them over shallow copies.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdsegmenturlnode.c`
- **Purpose:** Implements `<SegmentURL>` node properties, serialization, finalize, and clone.
- **Important symbols/config:** Property `media`; optional fields `mediaRange`, `index`, `indexRange`.
- **Dependencies:** `gstxmlhelper` for range clone/set, parser for integration.
- **Integration role:** Element type inside `SegmentList`.
- **Risks/study notes:** Mixed allocators (`g_free` vs `xmlFree`) reflect mixed provenance; future setters must preserve allocator discipline.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdsegmenturlnode.h`
- **Purpose:** Declares segment URL node data/API.
- **Important symbols/config:** Holds media/index URLs and byte-range structs.
- **Dependencies:** `gstmpdnode.h`.
- **Integration role:** Atomic segment addressing unit.
- **Risks/study notes:** `index` typed as `gchar*` but often XML-allocated; easy source of allocator mismatch in new code.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdsnode.c`
- **Purpose:** Implements timeline `<S>` entry serialization and clone.
- **Important symbols/config:** `t` (start time), `d` (duration), `r` (repeat count).
- **Dependencies:** Base MPD node virtual XML hook.
- **Integration role:** Fine-grained timeline timing entry used by `SegmentTimeline`.
- **Risks/study notes:** Serialization skips zero values; for fields where zero is meaningful, omission behavior must match parser expectations.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdsnode.h`
- **Purpose:** Declares `S` node struct and APIs.
- **Important symbols/config:** Plain numeric timing fields; clone helper.
- **Dependencies:** Base node infra.
- **Integration role:** Minimal data carrier for repeated segment timing.
- **Risks/study notes:** `r` is signed (as in DASH, negative has special meaning); consumers must preserve signed semantics.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdsubrepresentationnode.c`
- **Purpose:** Implements `<SubRepresentation>` serialization and lifecycle.
- **Important symbols/config:** `level`, `dependencyLevel[]`, `bandwidth`, `contentComponent[]`.
- **Dependencies:** Inherits representation-base node, XML vector/string helpers.
- **Integration role:** Optional sub-stream metadata under `Representation`.
- **Risks/study notes:**  
  - XML write uses `self->level` for `bandwidth` attribute (likely bug; should use `self->bandwidth`).  
  - `dependencyLevel` is freed with `xmlFree`; if allocated via GLib allocator, this is unsafe.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdsubrepresentationnode.h`
- **Purpose:** Declares subrepresentation node structure/API.
- **Important symbols/config:** UInt vector + size pairing for dependency levels; string vector for content components.
- **Dependencies:** `gstmpdrepresentationbasenode.h`, helper types.
- **Integration role:** Struct contract consumed by parser and serializer.
- **Risks/study notes:** Manual vector management means parser/writer must keep `*_size` and pointer ownership synchronized.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdsubsetnode.c`
- **Purpose:** Implements `<Subset>` node serialization and cleanup.
- **Important symbols/config:** `contains` vector and `contains_size` for referenced adaptation sets.
- **Dependencies:** XML helper vector setter.
- **Integration role:** DASH subset signaling under Period-level composition.
- **Risks/study notes:** `contains` is freed with `xmlFree`; likely allocator mismatch if data came from GLib allocation.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdsubsetnode.h`
- **Purpose:** Declares subset node and APIs.
- **Important symbols/config:** Uint vector field naming mirrors MPD `contains`.
- **Dependencies:** Base node.
- **Integration role:** Lightweight metadata node in MPD hierarchy.
- **Risks/study notes:** Has explicit class struct definition unlike many peers; mostly stylistic inconsistency.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdurltypenode.c`
- **Purpose:** Implements generic URL-type node used by multiple MPD elements (e.g., Initialization).
- **Important symbols/config:** Dynamic `node_name` controls emitted XML tag; fields `sourceURL`, `range`; clone API.
- **Dependencies:** XML helper range clone/set; parser integration.
- **Integration role:** Reusable abstraction for similarly shaped URL-bearing child nodes.
- **Risks/study notes:** `node_name` is mandatory for serialization; creating node without name would yield invalid behavior.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdurltypenode.h`
- **Purpose:** Declares URL-type node contract.
- **Important symbols/config:** Constructor requires tag name parameter (`gst_mpd_url_type_node_new(const gchar *name)`).
- **Dependencies:** Base MPD node and `GstXMLRange`.
- **Integration role:** Shared primitive used in segment base/index sub-elements.
- **Risks/study notes:** `sourceURL` stored as `gchar*` but often XML-allocated, so setter provenance matters.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdutctimingnode.c`
- **Purpose:** Implements `<UTCTiming>` node and scheme↔enum mapping utilities.
- **Important symbols/config:** `gst_mpd_utctiming_methods[]` includes both `:2014` and compatibility `:2012` URNs; `method` + `urls`.
- **Dependencies:** GLib string helpers, XML helper property setters.
- **Integration role:** Clock synchronization metadata for live DASH timing alignment.
- **Risks/study notes:** Method matching uses prefix compare with full method length; permissive matching may accept trailing garbage after valid URN.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdutctimingnode.h`
- **Purpose:** Declares UTCTiming node, enum flags, and conversion helpers.
- **Important symbols/config:** `GstMPDUTCTimingType` uses bitmask-like values; node stores single method plus URL list.
- **Dependencies:** Base MPD node.
- **Integration role:** Shared enum contract across parser and serializer.
- **Risks/study notes:** Bitmask-style enum values suggest combinability, but code treats `method` as single choice.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstxmlhelper.c`
- **Purpose:** Central XML parsing/serialization utility layer for MPD nodes.
- **Important symbols/config:**  
  - Parsers for scalar/vector/range/ratio/framerate/boolean/datetime/duration types.  
  - Setters for corresponding XML attributes/content.  
  - Clone helpers for shared structs.
- **Dependencies:** libxml2 (`xmlGetProp`, `xmlSetProp`, buffer/node dump), GStreamer date/time, GLib parsing/alloc/logging.
- **Integration role:** Common contract that normalizes XML handling across all MPD node implementations.
- **Risks/study notes:**  
  - `_mpd_helper_parse_duration()` assumes `T` path in a way that looks fragile for pure date durations (`P1D`).  
  - Month/day/year conversion is approximate (30-day months, 365-day years), not calendar-accurate.  
  - `gst_xml_helper_set_prop_uint_vector_type()` appears broken (`temp` unused; string assembly uses wrong operands), likely producing incorrect output.  
  - Several getters return XML-allocated memory directly; callers must use `xmlFree`, not `g_free`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstxmlhelper.h`
- **Purpose:** Public declarations for XML helper APIs and shared XML value structs.
- **Important symbols/config:** `GstXMLRange`, `GstXMLRatio`, `GstXMLFrameRate`, `GstXMLConditionalUintType`; comprehensive get/set API surface.
- **Dependencies:** libxml2 headers, GStreamer core, DASH debug/prelude headers.
- **Integration role:** Central interface boundary used by parser and all node serializers.
- **Risks/study notes:** API exposes raw pointers and mixed allocator expectations; consistent memory ownership conventions are critical for safe use.

