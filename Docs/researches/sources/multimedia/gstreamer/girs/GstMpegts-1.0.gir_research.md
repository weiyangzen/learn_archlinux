# Research: sources/multimedia/gstreamer/girs/GstMpegts-1.0.gir

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/gstreamer/girs/GstMpegts-1.0.gir`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstMpegts-1.0.gir/chunk-bbb0f3a76023-00001-of-00002_research.md` |
| 2 | 262144-394587 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstMpegts-1.0.gir/chunk-bbb0f3a76023-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-bbb0f3a76023-00001-of-00002`

## `sources/multimedia/gstreamer/girs/GstMpegts-1.0.gir` (chunk `00001/00002`)

### Purpose
This is an auto-generated GObject Introspection Repository (GIR) file for `GstMpegts` (`gstreamer-mpegts-1.0`, `libgstmpegts-1.0.so.0`).  
It describes the MPEG-TS API surface (types, enums, records, constructors, methods, ownership rules) so language bindings can call the underlying C library safely.

### Important symbols and configuration
- Namespace and linkage:
  - `namespace="GstMpegts" version="1.0"`
  - Depends on `Gst-1.0`; C include `gst/mpegts/mpegts.h`.
- Major model objects in this chunk:
  - Core container types: `Section`, `Descriptor`, `PMT`, `PMTStream`, `PatProgram`, `NIT`, `SDT`, `EIT`, `SIT`, `SCTESIT`.
  - Standard/domain-specific enums and records:
    - ATSC (`Atsc*`, `ATSCDescriptorType`, `ATSCStreamType`)
    - DVB (`DVBDescriptorType`, `DVBServiceType`, `DVBLinkage*`, delivery-system descriptors)
    - SCTE (`SCTESplice*`, `SCTEDescriptorType`, `ScteStreamType`)
    - ISDB (`ISDBDescriptorType`)
    - Metadata/JPEG-XS (`MetadataDescriptor`, `MetadataPointerDescriptor`, `JpegXsDescriptor`)
- API shape patterns:
  - `Descriptor.parse_*` methods decode descriptor payloads by spec.
  - `Descriptor.from_*` functions construct descriptor payloads.
  - `Section.get_*` methods provide typed parsed views from raw PSI/SI sections.
  - Explicit transfer semantics (`transfer-ownership`, nullable, out-params) are pervasive and binding-critical.
- Version-gated additions in this chunk include symbols marked `1.18`, `1.20`, `1.24`, `1.26`.

### Dependencies
- GLib/GObject introspection types (`GPtrArray`, `GArray`, `gboolean`, `guint*`, `gchar*`).
- GStreamer core types (`Gst.DateTime`, `Gst.Meta`, `Gst.MiniObject`).
- External standards baked into enum/tag spaces: ISO/IEC 13818-1, ETSI EN 300 468, ATSC A/65/A/53, SCTE-35, ISDB specs.

### Integration role
- Acts as the ABI/API contract layer for non-C consumers (Python/JS/Rust via GI tooling) over the MPEG-TS subsystem.
- Bridges raw binary section/descriptor parsing and higher-level app logic (EPG, service discovery, splice signaling, metadata carriage).
- Central for tooling that must inspect or emit PSI/SI tables without hand-writing C bindings.

### Risks and sharp edges
- Ownership/memory hazards if bindings mis-handle `transfer-ownership` or `*_free` expectations.
- Many parse methods are tag/type-specific; calling with wrong descriptor type yields failure/null.
- Some records intentionally incomplete (for example `MetadataPointerDescriptor` docs note missing standard fields).
- Mixed strongly typed arrays and `gpointer` arrays reduce type safety in some paths.
- Versioned symbols can break consumers on older runtime libraries.
- This chunk is partial (`00001/00002`), so section coverage is incomplete here.

### Study notes
- Read this GIR as schema, not implementation; behavior lives in referenced C headers/sources.
- Good study path:
  1. `Section` lifecycle (`new`, `get_*`, packetization concepts).
  2. `Descriptor` parsing/building families (`parse_*` and `from_*`).
  3. Spec-domain clusters (ATSC/DVB/SCTE/ISDB) by enum tag spaces.
- For downstream codegen/binding audit, prioritize:
  - out-parameter signatures,
  - nullable returns,
  - fixed-size arrays and language code fields,
  - version annotations.

### Chunk 2: `chunk-bbb0f3a76023-00002-of-00002`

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
