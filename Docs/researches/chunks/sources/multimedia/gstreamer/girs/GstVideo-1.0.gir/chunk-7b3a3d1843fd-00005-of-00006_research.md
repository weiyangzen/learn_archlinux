## CHUNK Notes — `sources/multimedia/gstreamer/girs/GstVideo-1.0.gir` (`chunk-7b3a3d1843fd-00005-of-00006`)

### Purpose
This chunk is a GIR API description segment for `GstVideo` focused on mid/high-level video utility APIs: resampling/scaling, sink base behavior, timecode, transfer functions, ancillary/VBI handling, navigation events/messages/queries, and a large set of `GstBuffer` video meta attach/get helpers.

### Important symbols and configuration
- **Resampling/scaling**
  - `GstVideoResampler`: `init`, `clear`; config includes `method`, `flags`, phases/taps, in/out sizes, optional `GstStructure`.
  - `GstVideoResamplerMethod`: `nearest`, `linear`, `cubic`, `sinc`, `lanczos`.
  - `GstVideoResamplerFlags`: includes `HALF_TAPS` (interlaced-related optimization).
  - `GstVideoScaler`: `new`, `2d`, `horizontal`, `vertical`, `get_coeff`, `get_max_taps`, `free`; `GstVideoScalerFlags` includes `INTERLACED`.
- **Sink base class**
  - `GstVideoSink` extends `GstBaseSink`.
  - Vfuncs: `show_frame`, `set_info`.
  - Property: `show-preroll-frame` (default `TRUE`).
  - Doc notes default late-frame drop threshold of ~20ms.
- **Timecode subsystem**
  - `GstVideoTimeCode`, `GstVideoTimeCodeConfig`, `GstVideoTimeCodeInterval`, `GstVideoTimeCodeMeta`.
  - Rich constructors/parsers and arithmetic (`add_frames`, `add_interval`, conversions to/from `GDateTime`, string).
  - Flags: `DROP_FRAME`, `INTERLACED`, `DISCONT` (versioned).
- **Color transfer**
  - `GstVideoTransferFunction` enum plus `encode`, `decode`, `from_iso`, `to_iso`, `is_equivalent`.
  - Includes SDR/HDR curves (`BT709`, `BT2020`, `SMPTE2084`, `HLG`, etc.).
- **Ancillary/VBI/SEI metadata**
  - `GstVideoVBIEncoder` / `GstVideoVBIParser` APIs.
  - `GstVideoSEIUserDataUnregisteredMeta`.
  - Many `gst_buffer_add_*_meta` and `gst_buffer_get_*_meta` helpers (AFD, bar, caption, HDR, DSC, ROI, overlay, timecode, GL texture upload, etc.).
- **Navigation API surface**
  - Event/message/query builders/parsers for key/mouse/touch/navigation commands.
  - Many entries marked `moved-to="Navigation.*"` (namespace migration in bindings).

### Dependencies and integration role
- Depends heavily on **GStreamer core/base** types: `GstBuffer`, `GstMeta`, `GstCaps`, `GstStructure`, `GstEvent`, `GstMessage`, `GstQuery`, `GstBaseSink`.
- Uses **GLib/GObject** primitives: `GType`, `GDateTime`, `GQuark`, boxed copy/free callbacks.
- Encodes interoperability with external standards (SMPTE, ITU-T H.273, ISO/IEC 23001-8, ARIB, H.264/H.265 SEI).
- Integration role: this GIR layer defines what language bindings and introspection consumers can see/call for video pipeline metadata/control behavior.

### Risks and gotchas
- **Introspection gaps**: many helpers are `function-macro` or `introspectable="0"`; bindings may miss them.
- **Version gating**: symbols appear across `1.6`→`1.30`; runtime feature checks are necessary.
- **Ownership/nullable semantics**: mixed transfer rules (`full`, `none`, nullable outputs) can cause leaks or misuse.
- **Timecode validity constraints**: constructors may create invalid values; callers must validate.
- **Multiplicity assumptions**: docs repeatedly note buffers may contain multiple metas; “get first meta” helpers can be misleading.
- **Deprecations/migrations**: e.g., deprecated `center_rect`, moved navigation functions; older codepaths may rot.

### Study notes
- Treat this as an API contract map; pair with corresponding headers/sources named in `source-position`/`filename` docs for behavior details.
- Prioritize deep reading of: `video-resampler.*`, `video-scaler.*`, `gstvideotimecode.*`, `video-anc.*`, `navigation.*`, `gstvideometa.*`.
- This chunk starts/ends mid-file, so surrounding symbols (before/after) are not visible and should be reconciled with adjacent chunks.
