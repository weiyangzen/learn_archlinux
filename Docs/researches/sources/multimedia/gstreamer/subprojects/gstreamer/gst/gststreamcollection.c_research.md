# Research: sources/multimedia/gstreamer/subprojects/gstreamer/gst/gststreamcollection.c

Source group: `group-025242-1bec5c1cf08c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstquery.h`
- **Purpose:** Public API for `GstQuery`, the miniobject used for capability/position/allocation/etc queries flowing through pads.
- **Key symbols/config:** `GstQueryTypeFlags`, `GST_QUERY_MAKE_TYPE`, `GstQueryType` enum (direction + serialization encoded in value), `GstBufferingMode`, `GstSchedulingFlags`.
- **Core API surface:** Generic query creation/access (`gst_query_new_custom`, `gst_query_get_structure`) plus typed constructors/setters/parsers for position, duration, latency, convert, segment, seeking, formats, buffering, URI, allocation, scheduling, caps, context, bitrate, selectable.
- **Dependencies:** `GstMiniObject`, `GstStructure`, `GstFormat`, `GstPad`, allocators/pools, TOC/context/caps types from core headers.
- **Integration role:** Contract between elements for negotiation and runtime introspection; allocation/scheduling queries are central to zero-copy and performance.
- **Risks/study notes:** Custom query type numbering must avoid collisions; direction/serialized flags must match actual traversal behavior; API requires strict set/parse pairing by query type.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstregistry.c`
- **Purpose:** Implementation of the runtime plugin registry (`GstRegistry`) including plugin/feature storage, lookup, scanning, cache refresh, and lifecycle.
- **Key symbols/config:** singleton `_gst_registry_default`; private hashes (`feature_hash`, `basename_hash`); feature-list `cookie`; env controls like `GST_PLUGIN_PATH`, `GST_PLUGIN_SYSTEM_PATH`, `GST_REGISTRY*`, `GST_REGISTRY_FORK`, `GST_REGISTRY_UPDATE`.
- **Core behavior:** add/remove plugins and features with signals (`plugin-added`, `feature-added`), cacheable filtered list builders, path scanning with recursion and skip heuristics, stale-entry detection via mtime/size/dependency hashes.
- **Dependencies:** plugin loader helper (`gstpluginloader`), binary cache reader/writer (`gstregistrybinary`), GLib file APIs, platform-specific relocation (`dladdr` / Win32 module path).
- **Integration role:** Central discovery/index service used by factory lookups and autoplugging; refresh path is triggered during init and via `gst_update_registry()`.
- **Risks/study notes:** Not atomic/thread-safe for concurrent dynamic pipeline operations during update; basename-based uniqueness can hide path collisions; behavior is heavily environment-dependent and platform-branchy.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstregistry.h`
- **Purpose:** Public registry API declarations.
- **Key symbols/config:** `GstRegistry` type macros, singleton accessor `gst_registry_get()`, scan/filter/find/lookup APIs, feature-list cookie API.
- **Dependencies:** `GstPlugin`, `GstPluginFeature`, `GstObject`.
- **Integration role:** Stable external entry points for plugin introspection and compatibility checks (`gst_registry_check_feature_version`).
- **Risks/study notes:** API exposes mutable operations (`add/remove`) despite registry generally being a global shared object; callers must handle refs and thread coordination.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstregistrybinary.c`
- **Purpose:** Binary cache serialization/deserialization backend for registry contents.
- **Key symbols/config:** `BinaryRegistryCache` (Win32 in-memory vs POSIX temp-file+rename), magic/version validation, alignment-aware chunk writing/reading.
- **Core behavior:** Writes magic header + chunks, uses atomic-ish temp rename on POSIX, optional `GST_REGISTRY_MODE` chmod; reads via mmap fallback to full file read.
- **Dependencies:** chunk codec helpers in `gstregistrychunks.*`, GLib file/mmap APIs, plugin filter hash from private plugin-loading helpers.
- **Integration role:** Performance accelerator for startup by avoiding full plugin load each run.
- **Risks/study notes:** Format/version mismatch invalidates cache; corruption handling is defensive but partial failures force rebuild; architecture/version coupling is explicit via registry filename suffix/version string.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstregistrybinary.h`
- **Purpose:** Binary registry file header definitions.
- **Key symbols/config:** `GST_MAGIC_BINARY_REGISTRY_STR`, `GST_MAGIC_BINARY_VERSION_STR` (`"1.23.90"` here), `GstBinaryRegistryMagic`.
- **Dependencies:** registry/pad headers only for shared type context.
- **Integration role:** Contract for on-disk cache compatibility checks.
- **Risks/study notes:** Any format evolution must bump version string or stale data may be misparsed.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstregistrychunks.c`
- **Purpose:** Chunk-level codec for plugin/feature/dependency metadata used by binary registry cache.
- **Key symbols/config:** `unpack_*` macros with bounds checks, alignment helpers, save/load routines for plugin records, feature subtype records, dependency records, global header.
- **Core behavior:** Serializes supported feature subclasses (`ElementFactory`, `TypeFindFactory`, `DeviceProviderFactory`, `TracerFactory`, `DynamicTypeFactory`, `MetaFactory`) and reconstructs them with metadata/caps/pad templates/extensions.
- **Dependencies:** many factory classes, caps/structures, private plugin dependency structures.
- **Integration role:** Bridge between live GObject graph and compact binary representation.
- **Risks/study notes:** Strict ordering assumptions between save/load; unknown feature types are warned and skipped; failure during plugin feature load removes plugin from registry to keep state consistent.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstregistrychunks.h`
- **Purpose:** Internal chunk structure definitions and codec function declarations.
- **Key symbols/config:** chunk structs for global header, plugin element, deps, generic feature header, specialized feature payloads, pad templates; chunk const-data flags.
- **Dependencies:** `GstRegistry`, `GstPad`.
- **Integration role:** Shared schema between `gstregistrybinary.c` and `gstregistrychunks.c`.
- **Risks/study notes:** Struct layout/alignment is part of implicit binary ABI for cache files; changes require coordinated versioning.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstsample.c`
- **Purpose:** Implementation of `GstSample` miniobject holding media payload context (`buffer/caps/segment/info/buffer_list`).
- **Key symbols/config:** `_GstSample` struct, miniobject copy/free hooks, writable setters (`gst_sample_set_*`), ownership checks for `GstStructure` parent refcount.
- **Dependencies:** `GstBuffer`, `GstCaps`, `GstSegment`, `GstStructure`, `GstBufferList`, miniobject parent-tracking helpers.
- **Integration role:** Common handoff object for app-facing APIs (e.g., sink/appsink style sample delivery).
- **Risks/study notes:** Accessors return borrowed pointers; mutation requires writability; `info` structure must be unowned before set or call fails.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstsample.h`
- **Purpose:** Public `GstSample` API declarations and inline miniobject helpers.
- **Key symbols/config:** type macros, constructor/getters/setters, inline ref/unref/copy/writable utilities, `gst_value_*_sample` macros.
- **Dependencies:** buffer/caps/segment/bufferlist headers.
- **Integration role:** Defines external ABI for sample transport and boxed-value usage.
- **Risks/study notes:** Inlines can be compiled out via `GST_DISABLE_MINIOBJECT_INLINE_FUNCTIONS`; callers must respect transfer annotations.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstsegment.c`
- **Purpose:** Segment math/logic implementation for seeking, clipping, and timestamp domain conversions.
- **Key symbols/config:** `gst_segment_do_seek`, stream-time/running-time forward+inverse conversions (including `_full` variants for negative extrapolation), clip and offset adjustment helpers.
- **Dependencies:** `GstSegment`/`GstSeek*` definitions, math helpers (`ABS`, `ceil`), `gstutils`.
- **Integration role:** Core timing utility used across demuxers/parsers/decoders/sinks for correct playback position and synchronization.
- **Risks/study notes:** Requires format consistency (`segment->format == format`); reverse playback and unknown stop/duration are key edge cases; floating-point `rate/applied_rate` exact comparisons can expose precision sensitivity.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstsegment.h`
- **Purpose:** Public segment/seek type and API definitions.
- **Key symbols/config:** `GstSeekType`, `GstSeekFlags`, `GstSegmentFlags`, `GstSegment` struct fields (`base/offset/start/stop/time/position/duration`), conversion and seek APIs.
- **Dependencies:** `gstformat.h`.
- **Integration role:** Shared semantic contract for seek events and segment events across the pipeline.
- **Risks/study notes:** Flags mapping must stay synced with `gst_segment_do_seek()` logic; `GST_SEGMENT_INSTANT_FLAGS` defines limited flag subset for instant-rate-change flows.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gststreamcollection.c`
- **Purpose:** Implementation of `GstStreamCollection` object (container for multiple `GstStream` instances).
- **Key symbols/config:** private `GstVecDeque` of `Stream` structs, `upstream-id` property, `stream-notify` signal that proxies member stream property notifications.
- **Dependencies:** `GstStream`, `GstVecDeque`, GObject signal/property system, weak refs for callback safety.
- **Integration role:** Represents advertised selectable streams and propagates stream metadata updates to listeners.
- **Risks/study notes:** Collection mutability exists via `gst_stream_collection_add_stream()` even though API docs describe post-message immutability convention; notification proxying adds lifecycle complexity via weak refs/handler cleanup.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gststreamcollection.h`
- **Purpose:** Public type/API for `GstStreamCollection`.
- **Key symbols/config:** type macros, object/class structs, APIs for creation, upstream id, size/indexed stream access, adding streams.
- **Dependencies:** `GstObject`, `GstStream`.
- **Integration role:** API surface used by elements/applications handling stream-collection messages and stream selection.
- **Risks/study notes:** Header self-include pattern is unusual but guarded; practical immutability is a usage contract, not hard-enforced by API.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gststreams.c`
- **Purpose:** Implementation of `GstStream` object (high-level stream descriptor).
- **Key symbols/config:** properties `stream-id`, `stream-flags`, `stream-type`, `tags`, `caps`; setters/getters with notification; automatic random `stream-id` generation if absent.
- **Dependencies:** `GstTagList`, `GstCaps`, stream/event enum types, GObject property system.
- **Integration role:** Canonical metadata object for stream identity/classification passed via stream-start and stream-collection mechanisms.
- **Risks/study notes:** Random fallback stream-id can hurt reproducibility/correlation; tags/caps changes rely on equality checks and notify semantics; thread safety depends on object locking around mutable fields.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gststreams.h`
- **Purpose:** Public declarations for `GstStream` and `GstStreamType`.
- **Key symbols/config:** `GstStreamType` flag enum (audio/video/container/text/metadata), object structs, constructors/accessors, `gst_stream_type_get_name`.
- **Dependencies:** `GstObject`, event/types headers for `GstStreamFlags` and related enums.
- **Integration role:** External ABI for stream descriptors used by pipeline elements and applications.
- **Risks/study notes:** `GstStreamType` is a bitmask (not single enum value); API consumers should use bitwise checks, not equality.

