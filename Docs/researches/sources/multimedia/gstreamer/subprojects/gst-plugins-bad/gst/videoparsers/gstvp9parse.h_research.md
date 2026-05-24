# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videoparsers/gstvp9parse.h

Source group: `group-024510-c7b19bb50c1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videoparsers/gstvp9parse.c`
**Purpose**
- Implements `vp9parse` (`GstBaseParse` subclass) for VP9 elementary streams.
- Parses VP9 frame/superframe headers, tracks stream properties, negotiates caps, and can output either `super-frame` or per-`frame` alignment.

**Important symbols / config**
- `GstVp9Parse` state: cached codec properties (`width/height`, subsampling, color, profile, bit depth, `codec_alpha`), alignment (`in_align`, `align`), parser instance, and superframe timestamp cache.
- Key methods:
  - Lifecycle: `gst_vp9_parse_start/stop/reset`
  - Parsing: `gst_vp9_parse_handle_frame`, `gst_vp9_parse_parse_frame`, `gst_vp9_parse_process_frame`
  - Caps negotiation/update: `gst_vp9_parse_set_sink_caps`, `gst_vp9_parse_negotiate`, `gst_vp9_parse_update_src_caps`, `gst_vp9_parse_get_sink_caps`
  - Timestamp/tag fixups: `gst_vp9_parse_pre_push_frame`
- Src caps advertise `parsed=true` and `alignment={super-frame,frame}`.

**Dependencies**
- GStreamer base parse API, VP9 codec parser (`gstvp9parser`), video colorimetry helpers, pbutils codec tag helpers, codec utils for VP9 level estimation.

**Integration role**
- Acts as a bridge between raw VP9 input and downstream decoders/muxers requiring stable caps and framing.
- Handles downstream capability preference (including `codec-alpha`) and adjusts output framing accordingly.
- Preserves/repairs per-frame flags (`DELTA_UNIT`, `DECODE_ONLY`, `DISCONT`) and timestamps when splitting superframes.

**Risks / caveats**
- Several tolerant “continue anyway” paths on parse errors may pass malformed data downstream.
- Commented FIXME indicates incomplete treatment for parsing all frames when staying in superframe mode.
- Assumes specific VP9 superframe/display behavior (e.g., decode-only assignment for non-last subframes) which may be edge-case sensitive.
- Caps updates depend on keyframe/header availability; non-profile-0 streams may delay fully populated caps.

**Study notes**
- Read alongside `gst/codecparsers/gstvp9parser.*` to confirm field semantics and error modes.
- Verify timestamp behavior under mixed show/show-existing/decode-only frame sequences.
- Validate `codec-alpha` negotiation behavior with decodebin/autoplug scenarios.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videoparsers/gstvp9parse.h`
**Purpose**
- Public type declaration for `GstVp9Parse`.

**Important symbols / config**
- `GST_TYPE_VP9_PARSE`
- `G_DECLARE_FINAL_TYPE (GstVp9Parse, ..., GstBaseParse)`

**Dependencies**
- `gst/gst.h`, `gst/base/gstbaseparse.h`.

**Integration role**
- Exposes the parser type to plugin/element registration and internal compilation units.

**Risks / caveats**
- Minimal header; behavior is entirely in `.c`.

**Study notes**
- No API surface beyond type identity; operational details are private.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videoparsers/h263parse.c`
**Purpose**
- Bitstream-level H.263 header parser utilities used by the H.263 parser element.
- Extracts frame params (type, format, optional annex features, PAR, frame-rate clock), and derives profile/level heuristically.

**Important symbols / config**
- Core entrypoints:
  - `gst_h263_parse_get_params(...)` parses PSC/PTYPE/PLUSPTYPE and annex flags.
  - `gst_h263_parse_get_profile(...)` maps detected annex feature set to H.263 profile IDs.
  - `gst_h263_parse_get_level(...)` derives level from resolution/fps/bitrate constraints.
  - Accessors: `gst_h263_parse_get_framerate`, `gst_h263_parse_get_par`.
- Uses static lookup tables for PAR and standard sizes.
- Parses many optional annex indicators into `H263Params.features` bitmask.

**Dependencies**
- `gstbitreader` and buffer map/unmap APIs; data model from `h263parse.h`.

**Integration role**
- Supplies parsed metadata for caps/stream classification in higher-level element code (`gsth263parse.c`).
- Provides profile/level inference needed for downstream signaling.

**Risks / caveats**
- Multiple explicit TODO/FIXME limitations: partial annex detection, unsupported BCM, assumptions about absent error-correction/submodes.
- `gst_h263_parse_get_params` often returns `GST_FLOW_OK` even after corruption, switching to `PASSTHROUGH`; this favors robustness over strict validation.
- `gst_h263_parse_is_delta_unit()` returns true for `PICTURE_I`; name suggests opposite semantics, so call-site interpretation must be checked.

**Study notes**
- Cross-check with `gsth263parse.c` to confirm how `H263ParseState` and `is_delta_unit` are consumed.
- Profile/level outputs are heuristic due to intentionally incomplete annex introspection.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videoparsers/h263parse.h`
**Purpose**
- Defines H.263 parsing data structures, enums, flags, and helper function prototypes.

**Important symbols / config**
- Parse states: `PARSING`, `GOT_HEADER`, `PASSTHROUGH`.
- Feature flags enum `H263OptionalFeatures` (Annex D/E/F/.../V flags).
- Picture/type/format enums and `H263UUI`.
- `H263Params` struct: temporal ref, features, feature-specific fields, type/format, geometry, PAR, PCF.

**Dependencies**
- `gst/gst.h`, `gst/base/gstadapter.h`.

**Integration role**
- Shared contract between low-level parser helpers (`h263parse.c`) and element implementation (`gsth263parse.c`).

**Risks / caveats**
- Struct fields are tightly tied to partial parser coverage; some annex capabilities cannot be fully represented/detected.

**Study notes**
- Treat feature flags as “detected-from-header” rather than complete stream truth.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videoparsers/meson.build`
**Purpose**
- Build manifest for `videoparsersbad` plugin library.

**Important symbols / config**
- `vparse_sources` and `vparse_headers` include all parser elements (H263/H264/H265/H266/VP9/AV1/etc.).
- Creates shared library `gstvideoparsersbad`.
- Compile flag includes `-DGST_USE_UNSTABLE_API`.
- Dependencies: `gstcodecparsers_dep`, `gstbase_dep`, `gstpbutils_dep`, `gstvideo_dep`.
- Honors Meson option `videoparsers`; early `subdir_done()` when disabled.

**Dependencies**
- Meson build system and parent variables (`gst_plugins_bad_args`, `configinc`, `plugins_install_dir`, etc.).

**Integration role**
- Central wiring point that determines which parser implementations are compiled/installed into the bad plugin set.

**Risks / caveats**
- Any source list drift (missing new parser file/header) silently changes plugin contents.
- Use of unstable API implies ABI/behavior sensitivity across GStreamer versions.

**Study notes**
- Confirm `videoparsers` option defaults in parent Meson files when analyzing feature availability.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videoparsers/plugin.c`
**Purpose**
- Plugin entrypoint registering all video parser elements in this module.

**Important symbols / config**
- `plugin_init(GstPlugin*)` registers: `h263parse`, `h264parse`, `diracparse`, `mpegvideoparse`, `mpeg4videoparse`, `pngparse`, `jpeg2000parse`, `h265parse`, `vc1parse`, `vp9parse`, `av1parse`, `h266parse`.
- `GST_PLUGIN_DEFINE(...)` declares plugin metadata under name `videoparsersbad`.

**Dependencies**
- `gstvideoparserselements.h` (element register declarations/macros), GStreamer plugin API.

**Integration role**
- Runtime activation point: without this registration, individual parser element implementations are not discoverable by GStreamer.

**Risks / caveats**
- `ret |= GST_ELEMENT_REGISTER(...)` pattern accumulates booleans via bitwise OR; functional but coarse-grained for per-element failure diagnosis.

**Study notes**
- Useful map for which parsers are intended to ship together and their introduction notes (`vp9parse`/`av1parse` since 1.20).

