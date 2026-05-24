## `sources/multimedia/gstreamer/girs/GstVideo-1.0.gir` (chunk `00004/00006`)

**Purpose**
- This chunk defines a large mid-layer of the GStreamer Video API introspection surface: frame mapping/copying, video metadata schemas, HDR metadata structs, interlace/multiview descriptors, overlay/windowing interfaces, and overlay composition primitives.
- It is primarily contract metadata for language bindings (not algorithm bodies), but the docs encode critical lifecycle and threading rules.

**Important symbols / configuration**
- `GstVideoFrame` ops: `map`, `map_id`, `unmap`, `copy`, `copy_plane`.
- Frame flags: `GstVideoFrameFlags`, `GstVideoFrameMapFlags` (`NO_REF` is notable).
- Core format container: `GstVideoInfo` (+ caps conversion, alignment, interlace-aware setup).
- DMABuf/DRM bridge: `GstVideoInfoDmaDrm` (`drm_fourcc`, `drm_modifier`, `*_from_caps`, `to_caps`, conversion helpers).
- Metadata-heavy structs: `GstVideoMeta`, `GstVideoHDRMeta`, `GstVideoHDR10Plus`, `GstVideoMasteringDisplayInfo`, `GstVideoRegionOfInterestMeta`.
- Transform helpers: `GstVideoMetaTransform`, `GstVideoMetaTransformMatrix` (matrix/point/rectangle transforms, clipping variants).
- Stereo/multiview enums: `GstVideoMultiviewMode`, `GstVideoMultiviewFlags`, `GstVideoMultiviewFramePacking`.
- Orientation and display control interfaces: `GstVideoOrientation`, `GstVideoOverlay` (+ interface structs and virtual methods).
- Overlay composition model: `GstVideoOverlayComposition`, `GstVideoOverlayRectangle`, `GstVideoOverlayCompositionMeta`, format flags.
- Misc conversion policy enums: `VideoGammaMode`, `VideoMatrixMode`, `VideoPrimariesMode`, `VideoPackFlags`.

**Dependencies**
- Heavy coupling to GStreamer core types: `GstBuffer`, `GstCaps`, `GstMeta`, `GstMapInfo`, `GstMapFlags`, `GstStructure`, `GstTagList`.
- GLib/GObject ABI and type system: `GType`, `GQuark`, boxed copy/free funcs, interface vfunc tables.
- Platform/stack-specific integration points: OpenGL texture upload callbacks, DMA-DRM negotiation, native window handles (`guintptr`) for overlay sinks.
- Caps and meta negotiation are central: many APIs convert to/from caps and rely on per-buffer metas.

**Integration role**
- This chunk is the schema glue between pipeline negotiation (`caps`), buffer memory layout (`VideoInfo`, `VideoMeta`), rendering output (`VideoOverlay`), and advanced metadata paths (HDR/ROI/multiview/GL textures).
- It enables sink/transform/plugin interoperability by standardizing:
  - how raw/surface frames are mapped,
  - how geometry/orientation is expressed,
  - how overlays and per-region encoding hints travel downstream.

**Risks / gotchas**
- Mapping lifecycle risk: `gst_video_frame_map*()` must be paired with `unmap`; `NO_REF` flag shifts lifetime responsibility to caller.
- Alignment complexity: `VideoMeta`/`VideoInfo` alignment APIs can fail; deprecated `set_alignment` replaced by `set_alignment_full`.
- Interlace/multiview correctness risk: multiple modes with different buffer/field semantics (`FIELDS`, `ALTERNATE`, frame IDs).
- Overlay threading risk: `prepare-window-handle` is expected in sync bus handler/streaming thread; GUI toolkit calls there can deadlock/crash.
- Writability constraints: overlay rectangle/composition mutation requires writable objects (refcount-sensitive copy/make_writable path).
- Metadata interpretation risk: sequence numbers can change for reasons (e.g., global alpha changes) that do not imply pixel-data changes.
- GI surface nuance: duplicate/alias-like enum members in frame flags appear in this chunk (e.g., `ONEFIELD` plus alias semantics), so consumers should rely on identifiers/docs, not uniqueness assumptions.

**Study notes**
- Treat this GIR region as API contract reference for binding generation and plugin integration behavior.
- For implementation research next, inspect corresponding C files mentioned in docs (`video-frame.c`, `video-info.c`, `gstvideometa.c`, `videooverlay.c`, `video-overlay-composition.c`) to validate edge-case behavior and failure paths.
- Keep a checklist for: map/unmap pairing, caps↔info roundtrips, alignment validity, and overlay thread/context rules.
