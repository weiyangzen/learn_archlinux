# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfjpeg2000.c

Source group: `group-024478-720cf6ada06c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfdms1.c`
- **Purpose:** Implements SMPTE S380M DMS-1 metadata parsing/resolution for MXF in GStreamer, with a large GObject type hierarchy for frameworks and descriptive sets.
- **Important symbols/config:**
  - Base abstract types: `MXFDMS1`, `MXFDMS1TextLanguage`, `MXFDMS1Thesaurus`, `MXFDMS1Framework`, etc.
  - Per-type `handle_tag` functions map local tags (via primer UL lookup) to struct fields.
  - Per-type `resolve` functions convert stored UUID arrays into typed object pointers via metadata hash table.
  - `mxf_dms1_initialize()` registers all DMS-1 types under scheme `0x01` through `mxf_descriptive_metadata_register`.
- **Dependencies:** GLib/GObject, GStreamer logging/macros, MXF core helpers (`mxf_utf16_to_utf8`, `mxf_uuid_array_parse`, `mxf_timestamp_parse`, `mxf_fraction_parse`, UL/UUID utilities), and base metadata class virtuals.
- **Integration role:** Core metadata decoder for rich descriptive metadata attached to MXF essence/tracks; used after primer/tag parsing and before downstream metadata exposure.
- **Risks/notes:**
  - Very high tag/UL surface area; easy to introduce UL or size-validation mistakes.
  - `mxf_dms1_production_clip_framework_resolve()` appears to `memset(self->contract_sets, ..., self->n_captions_description_sets)` (likely should use `n_contract_sets`).
  - `MXFDMS1Titles`: `main_title_ul` and `secondary_title_ul` are identical in code, making branch distinction suspect.
  - Multiple fixed-size char buffers use `memcpy` with only max-length checks; null-termination depends on zero-initial state and can be fragile if fields are rewritten.
  - TODOs indicate incomplete locator handling and tag synthesis.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfdms1.h`
- **Purpose:** Public/internal declaration surface for all DMS-1 metadata types, fields, and init entrypoint.
- **Important symbols/config:**
  - Type macros/getters for every DMS-1 class.
  - Struct layouts defining parsed payload storage (strings, scalar fields, UUID references, resolved pointer arrays).
  - `void mxf_dms1_initialize (void);`.
- **Dependencies:** `gst/gst.h`, `mxfmetadata.h`, MXF types (`MXFUUID`, `MXFTimestamp`, `MXFFraction`).
- **Integration role:** Contract between parser implementation (`mxfdms1.c`) and the rest of MXF plugin code.
- **Risks/notes:** Header mirrors complexity of spec mapping; field naming consistency matters (e.g., typo `rights_managment_authority` propagated in API/ABI).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfdv-dif.c`
- **Purpose:** SMPTE 383M mapping for DV-DIF essence in MXF, for both reading (track detection/caps/element validation) and writing (descriptor/writer registration).
- **Important symbols/config:**
  - Reader handler triple: `mxf_is_dv_dif_essence_track`, `mxf_dv_dif_get_track_wrapping`, `mxf_dv_dif_create_caps`.
  - Essence element key validation in `mxf_dv_dif_handle_essence_element`.
  - Writer setup: `mxf_dv_dif_get_descriptor`, `mxf_dv_dif_get_edit_rate`, `mxf_dv_dif_get_track_number_template`.
  - `mxf_dv_dif_init()` registers both handler and writer pad template (`video/x-dv`, `systemstream=true`).
- **Dependencies:** `mxfessence` registry APIs, MXF metadata descriptor conversion helpers, GStreamer caps/tags/pads.
- **Integration role:** Plugin module enabling DV-in-MXF ingest and mux path.
- **Risks/notes:** Known TODOs/bugs in comment (playbin/decodebin/descriptor topology); minimal write/update logic may miss advanced descriptor cases (multi-descriptor or split audio/video semantics).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfdv-dif.h`
- **Purpose:** Declaration for DV-DIF MXF module init.
- **Important symbols/config:** `void mxf_dv_dif_init (void);`
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Included by module bootstrap to register DV-DIF handler/writer.
- **Risks/notes:** Thin wrapper; behavior entirely in `.c`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfessence.c`
- **Purpose:** Central runtime registries for MXF essence element handlers (demux side) and writers (mux side).
- **Important symbols/config:**
  - Handler registry: `_mxf_essence_element_handler_registry`, register/find APIs.
  - Writer registry: `_essence_element_writer_registry`, plus cached pad template array for element pad exposure.
  - Lookup logic is descriptor-driven (`handles_descriptor`) and template pointer equality for writers.
- **Dependencies:** GLib `GSList/GList/GPtrArray`, MXF metadata model, GStreamer pad templates.
- **Integration role:** Dispatch hub used by codec-specific modules (DV-DIF, JPEG2000, FFV1, etc.) and MXF mux/demux orchestration.
- **Risks/notes:** Global mutable registries are not synchronized; assumes single-threaded init/registration discipline.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfessence.h`
- **Purpose:** API/ABI for essence handler/writer plugin points.
- **Important symbols/config:**
  - `MXFEssenceWrapping` enum.
  - `MXFEssenceElementHandler` and `MXFEssenceElementWriter` structs with callback contracts.
  - Register/find/query function prototypes.
- **Dependencies:** GStreamer core/base (`GstAdapter`), MXF core types/metadata.
- **Integration role:** Shared interface for all MXF essence mapping modules.
- **Risks/notes:** Callback signatures are broad; implementers must consistently validate key/layout assumptions.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfffv1.c`
- **Purpose:** Implements FFV1-in-MXF mapping per RDD48 Amd1 (decode path + FFV1-specific metadata subdescriptor registration).
- **Important symbols/config:**
  - Essence handler for FFV1 container/element key checks and caps creation (`video/x-ffv`, `ffvversion=1`).
  - Custom metadata type `MXFMetadataFFV1PictureDescriptor` (subclass of CDCI descriptor) parsing initialization data from UL subclass tags.
  - `mxf_ffv1_init()` registers handler and metadata class.
- **Dependencies:** `mxfessence`, `mxfmetadata` type system, `mxfquark`, GStreamer caps/tags/buffers.
- **Integration role:** Enables demux to expose FFV1 streams with `codec_data` when descriptor initialization data is present.
- **Risks/notes:**
  - `initialization_data` is heap-allocated but no explicit finalize override shown here; likely leak risk unless parent framework frees generic fields differently.
  - `ffvversion` is hardcoded to 1 despite comment mentioning versions 0/1/3 mapping.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfffv1.h`
- **Purpose:** FFV1 module init declaration.
- **Important symbols/config:** `void mxf_ffv1_init (void);`
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Entry for registering FFV1 mapping.
- **Risks/notes:** Thin header.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfjpeg2000.c`
- **Purpose:** Implements SMPTE 422M JPEG2000 codestream mapping for MXF read/write.
- **Important symbols/config:**
  - Reader handler validates container UL and essence element key (`0x15` with item variants).
  - Caps synthesis to `image/x-jpc` with inferred `colorspace` (`sRGB`/`sYUV`) from descriptor class/pixel layout.
  - Writer creates RGBA picture descriptor, sets essence container and picture coding ULs, maps colorspace to pixel layout.
  - `mxf_jpeg2000_init()` registers handler + request sink template.
- **Dependencies:** `mxfessence`, generic picture descriptor helpers, GStreamer video caps/ranges/tags.
- **Integration role:** Enables MXF demux/mux support for JPEG2000 tracks.
- **Risks/notes:**
  - Explicit TODO: JPEG2000 sub-descriptor parsing not implemented.
  - XYZ colorspace is detected but rejected.
  - Descriptor selection logic can fall back to generic file descriptor, reducing metadata fidelity.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfjpeg2000.h`
- **Purpose:** JPEG2000 module init declaration.
- **Important symbols/config:** `void mxf_jpeg2000_init (void);`
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Hook for registration during MXF plugin initialization.
- **Risks/notes:** No additional logic in header.

