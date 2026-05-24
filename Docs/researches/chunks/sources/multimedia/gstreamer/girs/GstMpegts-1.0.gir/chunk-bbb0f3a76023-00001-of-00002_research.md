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
