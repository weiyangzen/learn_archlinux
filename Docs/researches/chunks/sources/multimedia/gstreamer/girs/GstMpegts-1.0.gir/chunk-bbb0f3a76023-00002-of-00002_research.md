## `sources/multimedia/gstreamer/girs/GstMpegts-1.0.gir` (CHUNK `chunk-bbb0f3a76023-00002-of-00002`)

### Purpose
This chunk exposes GObject-Introspection metadata for `GstMpegts` APIs centered on MPEG-TS section parsing/serialization, descriptor handling, and signaling via GStreamer events/messages. It is an ABI/binding contract (not implementation), mapping C symbols and ownership rules into introspectable types.

### Important symbols and configuration surface
- `Section` methods for typed extraction: `get_pat`, `get_pmt`, `get_cat`, `get_nit`, `get_sdt`, `get_eit`, `get_tot`, `get_tdt`, `get_sit`, ATSC getters (`get_atsc_*`), SCTE getter (`get_scte_sit`).
- `Section` construction/serialization path: `from_*` constructors (`from_pat`, `from_pmt`, `from_nit`, `from_sdt`, ATSC/SCTE variants), `packetize`, `get_data`, `send_event`.
- Table/type enums defining protocol identity and dispatch:
  - `SectionTableID` (ISO/IEC 13818-1 base IDs)
  - `SectionDVBTableID`, `SectionATSCTableID`, `SectionSCTETableID`
  - `SectionType` (library-level classified section kinds)
  - `StreamType` (elementary stream type registry, includes newer entries like JPEG-XS/VVC with version tags).
- Descriptor-related constructors/parsers:
  - `descriptor_from_custom`, `_with_extension`, DVB-specific constructors, metadata/JPEG-XS constructors.
  - `parse_descriptors`, `find_descriptor`, `find_descriptor_with_extension`.
- Signaling integration helpers:
  - `event_new_mpegts_section` / `event_parse_mpegts_section`
  - `message_new_mpegts_section` / `message_parse_mpegts_section`
- Init and meta:
  - `initialize` (`gst_mpegts_initialize`) must be called before usage.
  - PES metadata APIs (`buffer_add_mpegts_pes_metadata_meta`, meta type/info getters).
- DVB descriptor records in this chunk include `T2DeliverySystemDescriptor`, `TerrestrialDeliverySystemDescriptor`, `TOT`, and related enums for guard interval/hierarchy/transmission mode.

### Dependencies and coupling
- Strong coupling to GLib/GObject (`GPtrArray`, `GArray`, `GBytes`, `GType`) and GStreamer core (`GstBuffer`, `GstEvent`, `GstMessage`, `GstElement`, `GstDateTime`, `GstClockTime`).
- Cross-spec integration: MPEG-TS base + DVB + ATSC + SCTE represented in one namespace.
- `source-position` links indicate origin headers/units in `gst-plugins-bad/gst-libs/gst/mpegts/*`, confirming GIR is generated from those C headers/docs.

### Integration role
- Primary role is language binding interoperability: consumers in Python/JS/Rust (via GI) rely on this for callable signatures, nullable behavior, transfer ownership, and version availability.
- Also acts as machine-readable API documentation for section lifecycle: parse -> inspect typed payload -> construct -> packetize -> transport through pipeline bus/events.

### Risks and gotchas
- Ownership semantics are critical and mixed (`none`, `full`, `container`); misuse can leak or double-free in bindings/wrappers.
- “Moved-to” functions indicate API migration toward methods (e.g., `Section.from_*`, `Descriptor.from_*`); stale callers may use deprecated entrypoints.
- Version-gated members/functions (`1.18`, `1.20`, `1.24`, `1.26`) require runtime feature checks in multi-version deployments.
- `parse_descriptors` notes no data copy from source buffer; lifetime of underlying buffer must outlive descriptor use.
- Several getters return nullable typed pointers on parse/type mismatch; callers must treat all as fallible.
- Chunk is partial; full type completeness (all records/enums/functions) requires combining with chunk 1.

### Study notes
- For practical use, model APIs by lifecycle buckets: `initialize` -> parse/getters -> descriptor ops -> construct/from_* -> packetize -> event/message transport.
- Treat `SectionType` and table-ID enums as the dispatch matrix for deciding which `get_*` parser is valid.
- When building bindings/tests, prioritize transfer-ownership and nullability cases first; most behavioral bugs come from those contracts rather than symbol lookup.
