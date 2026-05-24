# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/docs/libs/mpegts/sitemap.txt

Source group: `group-024231-8cc156fdf55e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/docs/libs/mpegts/index.md`

### Purpose
Documentation entry point for GStreamer’s MPEG-TS helper library (`libgstmpegts`), focused on SI/PSI section and descriptor handling for MPEG-2 TS ecosystems (MPEG, DVB, ATSC, SCTE, ARIB, Blu-ray, AVCHD).

### Important symbols / configuration
- Linkage guidance:
  - Use `gstreamer-plugins-bad-{{ gst_api_version.md }}.pc` for `cflags`/`libs`
  - Add `-lgstmpegts-{{ gst_api_version.md }}`
- API stability warning:
  - Explicitly marked **unstable API**
- Core API objects/functions referenced:
  - `GstMpegtsSection`
  - `GstMpegtsDescriptor`
  - `gst_message_new_mpegts_section` (receive sections via message)
  - `gst_mpegts_section_send_event` (send sections via event)
  - `gst_mpegts_descriptor_parse_registration` (registration descriptor parsing)

### Dependencies and standards context
- Depends conceptually on MPEG-TS systems standards and regional extensions:
  - `ISO/IEC 13818-1`, `ITU-T H.222.0` (base)
  - DVB (`ETSI EN 300 468`, `ETSI EN 101 154`)
  - ATSC (`A/53-3`, `A/65`, `A/90`, `A/107`, code points registry)
  - SCTE (`ANSI/SCTE 35`)
  - DSM-CC (`ISO/IEC 13818-6`)
  - SMPTE-RA registry

### Integration role
- Sits between raw TS packet parsing/muxing layers and application/business logic.
- Intended usage pattern:
  - External demux/parsers extract sections from packets.
  - `libgstmpegts` interprets/builds SI/PSI section+descriptor structures.
  - Interaction with pipeline elements through GStreamer messages/events.

### Risks / caveats
- Unstable API can break downstream consumers across versions.
- Scope boundary is strict:
  - Does **not** parse TS packets or PES payloads.
  - Does **not** multiplex/generate TS packets; requires other elements.
- Broad standards coverage implies variant-specific edge cases (descriptor/table semantics differ by ecosystem).

### Study notes
- Treat this page as conceptual and integration guidance, not protocol deep-dive.
- Follow linked symbol docs for concrete structure layouts and parser behavior.
- For compatibility work, validate against the cited standards and registries rather than assuming one-variant behavior.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/docs/libs/mpegts/sitemap.txt`

### Purpose
Minimal docs sitemap stub listing `gi-index`, likely indicating generated introspection index routing for this doc subtree.

### Important symbols / configuration
- Single entry: `gi-index` (no additional hierarchy declared).

### Dependencies
- Depends on doc generation/indexing pipeline that resolves `gi-index` target.

### Integration role
- Acts as navigation/index input for the documentation system; low runtime relevance.

### Risks / caveats
- Sparse sitemap may hide discoverability issues if additional pages are expected but not listed.
- If `gi-index` generation fails, this sitemap provides no fallback links.

### Study notes
- Verify where `gi-index` is generated and whether more entries are intended in adjacent doc trees.

