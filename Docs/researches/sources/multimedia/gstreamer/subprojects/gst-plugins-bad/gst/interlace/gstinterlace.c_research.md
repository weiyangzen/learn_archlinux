# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/interlace/gstinterlace.c

Source group: `group-024462-6f1bd76e8c38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/interlace/gstinterlace.c`

**Purpose**
Implements the `interlace` GStreamer element: converts progressive raw video into interlaced output, with support for multiple pulldown/telecine field patterns and optional passthrough for already interlaced-compatible streams.

**Important symbols and configuration**
- Core type/registration:
  - `GstInterlace`, `GstInterlaceClass`
  - `G_DEFINE_TYPE(...)`, `GST_ELEMENT_REGISTER_DEFINE_WITH_CODE(...)`
- User-facing properties:
  - `top-field-first` (`PROP_TOP_FIELD_FIRST`)
  - `field-pattern` (`PROP_PATTERN`, enum `GstInterlacePattern`)
  - `pattern-offset` (`PROP_PATTERN_OFFSET`)
  - `allow-rff` (`PROP_ALLOW_RFF`)
- Pattern model:
  - `PulldownFormat formats[]` encodes output-field cadence (`n_fields[]`) and frame-rate ratio conversion.
- Caps/templates:
  - Broad YUV raw format support via `VIDEO_FORMATS`
  - Sink accepts progressive/interleaved/mixed/alternate variants; src advertises interleaved/mixed/alternate.
- Processing path:
  - `gst_interlace_setcaps()` handles negotiation, mode selection, passthrough decision, field-order switching logic.
  - `gst_interlace_chain()` performs field assembly, timestamping, flags (`TFF/RFF/ONEFIELD/INTERLACED`), and pushes output.
  - Helper routines: `copy_fields()`, `copy_field()`, `gst_interlace_decorate_buffer[_ts]()`, `gst_interlace_caps_double_framerate()`.

**Dependencies**
- GStreamer core/video APIs (`gst/gst.h`, `gst/video/video.h`)
- Standard C libs (`stdlib.h`, `string.h`, `math.h`)
- Runtime dependency on upstream/downstream caps negotiation behavior.

**Integration role**
Sits in video pipelines as a transform/filter between decoders/scalers/rate converters and sinks/encoders requiring interlaced cadence. Negotiates interlace mode and field order with peers and adjusts framerate semantics for some patterns.

**Risks / caveats visible in source**
- Multiple `FIXME` notes: telecine framerate conversions are incomplete in caps logic (framerate often removed instead of fully derived).
- Disabled EOS handling block (`#if 0`) suggests incomplete flushing of partial stored fields at end-of-stream.
- Passthrough/field-order negotiation has acknowledged ambiguity when `field-order` is absent in caps; comments note possible wrong output in edge cases.
- Potential macro typo:
  - `GST_IS_GST_INTERLACE_CLASS(obj)` uses `klass` token internally, which looks inconsistent and error-prone.
- Timestamp generation depends on negotiated fps (`src_fps_n/src_fps_d`); when unknown, timestamps/durations become `GST_CLOCK_TIME_NONE`.

**Study notes**
- Start with `gst_interlace_setcaps()` + `gst_interlace_getcaps()` to understand negotiation branches.
- Then trace `gst_interlace_chain()` with two scenarios: `alternate` true/false.
- Cross-check flag semantics (`TFF`, `RFF`, `ONEFIELD`, `TOP_FIELD/BOTTOM_FIELD`) against downstream expectations.
- Review reconfigure flow in `set_property(PROP_PATTERN)` for dynamic pattern changes.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/interlace/meson.build`

**Purpose**
Build definition for the `interlace` plugin shared library (`gstinterlace`) in `gst-plugins-bad`.

**Important symbols/configuration**
- Sources:
  - `interlace_sources = ['gstinterlace.c']`
- Docs/indexing:
  - `doc_sources` collected and inserted into `plugin_sources` map under key `'interlace'`.
- Feature gate:
  - `if get_option('interlace').disabled() subdir_done()`
- Target:
  - `library('gstinterlace', ... install: true, install_dir: plugins_install_dir)`

**Dependencies**
- Meson deps: `gstbase_dep`, `gstvideo_dep`
- Include dirs: `[configinc]`
- Compile args: `gst_plugins_bad_args`

**Integration role**
Hooks this element into the broader plugin build/install pipeline and conditional feature toggling via Meson option `interlace`.

**Risks / caveats**
- No extra headers/sources listed, so all functionality is concentrated in one C file (higher maintenance concentration).
- Behavior depends on build option `interlace`; disabled option silently skips subdir.

**Study notes**
- Check top-level Meson options to see default/packager behavior for `interlace`.
- Confirm resulting plugin naming/loading conventions in the parent `gst-plugins-bad` build.

