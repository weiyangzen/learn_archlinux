# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/tag/id3v2.4.0-structure.txt

Source group: `group-024776-7f3d37f5bedf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/tag/gstxmptag.c`
- **Purpose:** Bi-directional bridge between XMP packets and `GstTagList`; includes schema/tag mappings plus custom (de)serializers for tricky fields (notably EXIF GPS).
- **Important symbols/configuration:** `schema_list`, global `__xmp_schemas`, `XmpTag`/`GstXmpTagType` (`Simple/Bag/Seq/Struct/Compound`), `xmp_tags_initialize()` (`GOnce`), namespace map `ns_match`, and public APIs `gst_tag_list_from_xmp_buffer()` / `gst_tag_list_to_xmp_buffer()`.
- **Dependencies:** GLib (`GHashTable`, `GSList`, `GString`, `GQuark`, `GOnce`), GStreamer tag/date APIs, EXIF orientation helpers from `gsttageditingprivate.h`.
- **Integration role:** Central XMP utility used by plugins needing metadata import/export across Dublin Core, XMP, TIFF, EXIF, Photoshop, IPTC Core/Ext schemas.
- **Risks:** Parser is explicitly “lightweight and not strict”; manual string/XML scanning is fragile, struct nesting handling is limited, and compound pending-tag matching can fail if counterpart tags are missing or malformed.
- **Study notes:** Pay attention to compound EXIF mappings (`Altitude/Ref`, `Speed/Ref`, direction pairs), merge mode policy (`append` for bag/seq), timezone formatting in datetime serialization, and schema filtering via `schemas` parameter.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/tag/id3v2.3.0.txt`
- **Purpose:** Informal ID3v2.3.0 standard reference bundled with source; defines header/frame format, flags, unsynchronisation, and frame semantics.
- **Important symbols/configuration:** Header `%abc00000`, 28-bit syncsafe-like tag size (`4 * %0xxxxxxx`), frame IDs/flags, frame catalogs (`T***`, `W***`, `COMM`, `APIC`, etc.).
- **Dependencies:** External standards/references (`ISO-8859-1`, `ISO-639-2`, `MIME`, `MPEG`, `zlib`, RFC URLs).
- **Integration role:** Spec baseline for parser compatibility and legacy frame behavior (especially for v2.3 and older frame naming/semantics).
- **Risks:** It is an informal, historical document with ambiguities/typos; implementers must tolerate malformed real-world tags and revision drift.
- **Study notes:** Key areas for parser behavior are section 3.1/3.3.1 (header/frame flags), section 5 (unsync), and frame uniqueness/multiplicity constraints.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/tag/id3v2.4.0-frames.txt`
- **Purpose:** ID3v2.4 native frame definitions and per-frame payload contracts.
- **Important symbols/configuration:** Expanded 2.4 frame set (e.g., `RVA2`, `EQU2`, `SIGN`, `SEEK`, `ASPI`, new timestamp text frames like `TDRC`/`TDOR`/`TDRL`), default frame-preservation classes.
- **Dependencies:** Relies on companion structure spec (`id3v2.4.0-structure.txt`) for common framing/flags/encoding.
- **Integration role:** Semantic contract for `id3v2_parse_frame` implementations and frame-ID normalization targets.
- **Risks:** Mixed strictness keywords (`MUST/SHOULD`) plus historical inconsistencies can cause interoperability gaps if interpreted too rigidly.
- **Study notes:** Focus on changed/renamed frames from 2.3 to 2.4 and on advanced frames (`ASPI`, `SEEK`, `RVA2`) that impact seeking/playback behavior.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/tag/id3v2.4.0-structure.txt`
- **Purpose:** ID3v2.4 container-level format specification (header, extended header, frame header flags, padding/footer, unsynchronisation, synchsafe integers).
- **Important symbols/configuration:** Header flags `%abcd0000`, frame flags `%0abc0000 %0h00kmnp`, extended-header flag byte `%0bcd0000`, tag location rules, unsync rules, synchsafe integer definition.
- **Dependencies:** RFC 2119 semantics and encoding standards (UTF-8/UTF-16, ISO-8859-1, ISO-639-2).
- **Integration role:** Directly informs low-level parser logic in `id3v2.c` (size decoding, footer handling, ext-header interpretation, frame-flag meaning).
- **Risks:** Real-world files often violate spec (bad synchsafe values, partial unsync), so strict-only parsers break.
- **Study notes:** Most implementation-critical sections are 3.1/3.2 (sizes and extended header), 4.1 (format flags), and 6 (unsynchronisation ordering vs compression/encryption).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/tag/id3v2.c`
- **Purpose:** Core ID3v2 tag parser that reads tag boundaries, handles version/flags/unsync, iterates frames, normalizes legacy IDs, and builds `GstTagList`.
- **Important symbols/configuration:** `id3v2_read_synch_uint()`, `gst_tag_get_id3v2_tag_size()`, `id3v2_ununsync_data()`, `gst_tag_list_from_id3v2_tag()`, `id3v2_frames_to_tag_list()`, `convert_fid_to_v240()`, `obsolete_frame_ids`, `frame_id_conversions`, `HANDLE_INVALID_SYNCSAFE`.
- **Dependencies:** `id3v2.h` constants/structs, `id3v2_parse_frame()` (in `id3v2frames.c`), GStreamer buffer/tag APIs, GLib utilities.
- **Integration role:** Entry point used by GStreamer tag extraction path for ID3v2 metadata; delegates frame payload decoding but owns framing/version compatibility and fallback blob capture.
- **Risks:** Invalid synchsafe fallback may mask malformed data; legacy-version handling is heuristic; unsupported/failed frames become opaque blobs; parser stops when frame size/header sanity fails.
- **Study notes:** Follow control flow: tag size detection → version/flag checks → optional whole-tag ununsync (v2.3-) → frame loop (header parse, ID conversion, delegate parse) → TDAT day/month post-fixup.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/tag/id3v2.h`
- **Purpose:** Shared declarations for ID3v2 parser internals.
- **Important symbols/configuration:** Size macros (`ID3V2_HDR_SIZE`, `ID3V2_FOOTER_SIZE`), version macros (`ID3V2_VERSION`, major/minor extractors), state structs (`ID3v2Header`, `ID3TagsWorking`), header/extended/frame flag bitmasks, `ID3V2_3_FRAME_FLAGS_MASK`, private tag key `GST_TAG_ID3V2_FRAME`.
- **Dependencies:** GStreamer core/tag headers; consumed by `id3v2.c` and frame-parsing implementation.
- **Integration role:** Defines parser state contract and flag semantics across translation units.
- **Risks:** Hardcoded masks/version assumptions can drift from spec updates; “private” frame blob tag suggests unstable API surface.
- **Study notes:** Useful as a map for interpreting parser branches and frame-flag logging in `id3v2.c`; check mask differences for v2.3 compatibility logic.

