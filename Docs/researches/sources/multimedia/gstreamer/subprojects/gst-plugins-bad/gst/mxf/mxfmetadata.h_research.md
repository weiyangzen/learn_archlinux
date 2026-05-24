# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfmetadata.h

Source group: `group-024479-0f93cda18c0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfmetadata.c`

- **Purpose:** Core implementation of MXF structural/descriptive metadata handling in the GStreamer MXF plugin: parse local tags, instantiate typed metadata objects, resolve cross-references by UUID/UMID, serialize back to MXF local sets, and export metadata as `GstStructure`.
- **Important symbols/configuration:**
- `MXFMetadataBase` lifecycle and polymorphic hooks: `handle_tag`, `resolve`, `to_structure`, `write_tags`.
- Global type registry: `_mxf_metadata_registry`, `mxf_metadata_init_types()`, `mxf_metadata_register()`, `mxf_metadata_new()`.
- Descriptive metadata scheme registry: `_dm_schemes`, `mxf_descriptive_metadata_register()`, `mxf_descriptive_metadata_new()`.
- Resolve-state guard (`MXF_METADATA_BASE_RESOLVE_STATE_*`) prevents recursion loops/double-resolution.
- Conversion helpers tying metadata to media negotiation:  
  `mxf_metadata_generic_picture_essence_descriptor_{set_caps,from_caps}` and  
  `mxf_metadata_generic_sound_essence_descriptor_{set_caps,create_caps,from_caps}`.
- Track typing table (`mxf_metadata_track_identifier[]`) maps ULs to `MXFMetadataTrackType`.
- **Dependencies:**
- GObject type system/macros and class inheritance.
- GStreamer core/value types (`GstStructure`, `GstBuffer`, `GstCaps`, `GstAudioInfo`).
- MXF utility layer (`mxftypes.h`, primer/tag mapping, UL/UUID/UMID/timestamp/fraction parsing/writing helpers).
- GLib containers (`GHashTable`, `GArray`, `GList`) for registries and object graphs.
- **Integration role:**
- This is the central “metadata model + resolver + serializer” for MXF demux/mux paths.
- Demux side: parse local sets into strongly-typed objects, resolve references, expose metadata trees.
- Mux side: emit local tags + primer mappings from object state to MXF buffer payloads.
- Bridges essence descriptor metadata to runtime caps negotiation.
- **Risks / sharp edges:**
- Very stateful cross-object resolution; failures can partially populate arrays (null holes) and rely on caller tolerance.
- Parser/writer tag consistency issues appear possible:
- `MXFMetadataNetworkLocator`: parser uses tag `0x4101` but writer maps `0x4001`.
- `MXFMetadataTextLocator` and `MXFMetadataNetworkLocator` both set `metadata_class->type = 0x0133` (possible collision).
- `MXFMetadataDMSegment` tag `0x6102` parsing logic looks suspicious (double pointer advance + `len < tag_size/4` check).
- Heavy manual memory management (`g_malloc/g_free`, arrays, nested lists) means leak/UAF risk if future edits miss finalize/cleanup symmetry.
- **Study notes:**
- Read top-down by abstraction layer: `MXFMetadataBase` → common `MXFMetadata` → concrete subclasses.
- For debugging broken files, start with `handle_tag` for relevant class, then `resolve` errors (`GST_ERROR` paths are informative).
- For writer changes, verify: local tag ID, UL mapping, size encoding, and corresponding parser case all match.
- For pipeline negotiation bugs, inspect the `*_set_caps` / `*_from_caps` conversion assumptions first.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfmetadata.h`

- **Purpose:** Public/internal schema header defining the MXF metadata object hierarchy, type macros, struct layouts, enums, and function APIs used by the MXF metadata engine.
- **Important symbols/configuration:**
- Full GType declarations/macros for all metadata classes (`MXF_TYPE_METADATA_*`, cast/check helpers).
- Core structs encode parse+resolve state and resolved links (e.g., UID arrays plus resolved object pointer arrays).
- `MXFMetadataTrackType` enum defines semantic track categories used by resolver logic.
- API surface:
- Parse/resolve/serialize: `mxf_metadata_base_parse`, `mxf_metadata_base_resolve`, `mxf_metadata_base_to_structure`, `mxf_metadata_base_to_buffer`.
- Factory/registration: `mxf_metadata_new`, `mxf_metadata_init_types`, `mxf_metadata_register`.
- Descriptor↔caps conversion helpers for picture/sound.
- Descriptive metadata registration/factory.
- `mxf_metadata_hash_table_new()` for UUID-keyed metadata stores.
- **Dependencies:**
- `gst/gst.h`, `gst/audio/audio.h` for GStreamer types.
- `mxftypes.h` for MXF primitives (`MXFUUID`, `MXFUL`, `MXFUMID`, `MXFTimestamp`, `MXFFraction`, `MXFProductVersion`).
- **Integration role:**
- Contract shared across MXF parser/muxer and any extension modules adding metadata/descriptive-metadata handlers.
- Defines ABI-level field expectations for resolver/writer code in `mxfmetadata.c`.
- **Risks / sharp edges:**
- Struct fields are directly mutable and cross-linked; invariants are implicit (easy to break without matching resolve/finalize updates).
- API callers must obey lifecycle/order: parse → resolve → `to_structure`/use; otherwise guards return failure/null.
- Registration order matters for handler discovery (`mxf_metadata_new`, descriptive schemes).
- **Study notes:**
- Use this file as the canonical map of class relationships and ownership fields before diving into implementation.
- When adding metadata types, update: type macros/typedefs, struct/class declarations, registration, parse/write/resolve hooks consistently.
- Treat UID array fields and resolved pointer arrays as paired data structures that must stay in sync.

