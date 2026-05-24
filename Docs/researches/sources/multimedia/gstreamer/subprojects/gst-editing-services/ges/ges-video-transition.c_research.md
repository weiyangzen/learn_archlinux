# Research: sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-video-transition.c

Source group: `group-023984-4ca0432f41d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-video-transition.c`

- **Purpose**: Implements `GESVideoTransition` runtime behavior (crossfade/wipe/fade-in) by building a mini-bin with conversion, SMPTE alpha, mixer, and frame positioner.
- **Important symbols/config**:
  - `GESVideoTransitionPrivate`: stores transition type, pending settings, mixer/smpte elements, control sources.
  - Properties: `border`, `transition-type`, `invert` (legacy/deprecated path still supported).
  - `ges_video_transition_create_element()`: assembles pipeline and ghost pads (`sinka`, `sinkb`, `src`).
  - `set_interpolation()` + `ges_video_transition_update_control_sources()`: keyframe alpha/position automation.
- **Dependencies**: `GES_TYPE_SMART_MIXER`, `framepositioner`, `smptealpha`, `videoconvert`, GstController (`gstdirectcontrolbinding`).
- **Integration role**: Core video transition track element in GES timeline playback/rendering; reacts to duration and priority updates.
- **Risks**:
  - Inversion semantics are intentionally flipped (`!inverted`) when mapped to `smptealpha::invert`, easy to misuse.
  - Pending fields (`pending_type`, `pending_border_value`, `pending_inverted`) can hide ordering bugs if set before element creation.
  - Uses pad linking with `GST_PAD_LINK_CHECK_NOTHING` (fewer checks).
- **Study notes**: Compare with `ges-audio-transition.c` for parity; inspect `ges-smart-video-mixer` and `framepositioner` to understand z-order/operator behavior.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-video-transition.h`

- **Purpose**: Public type/API declaration for `GESVideoTransition`.
- **Important symbols/config**:
  - `GES_DECLARE_TYPE(VideoTransition, ...)`.
  - API: `ges_video_transition_set/get_transition_type`.
  - Deprecated API wrappers: border/invert setters/getters and `ges_video_transition_new`.
- **Dependencies**: `ges-transition.h`, `ges-types.h`, GLib type system.
- **Integration role**: Exposes transition controls to applications and introspection.
- **Risks**: Deprecated APIs still present; callers should migrate to child-property APIs to avoid future breakage.
- **Study notes**: Track migration path in docs: `ges_timeline_element_set/get_children_properties`.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-video-uri-source.c`

- **Purpose**: Video URI track source implementation (`GESVideoUriSource`) including source creation, natural size detection, and filter insertion.
- **Important symbols/config**:
  - `ges_video_uri_source_needs_converters()`: decides converter usage based on track mixing and nested-timeline assets.
  - `ges_video_uri_source_get_natural_size()`: computes width/height with PAR correction and rotation handling.
  - `ges_video_uri_source_create_filters()`: conditionally inserts `deinterlace`, `videoconvert`, `imagefreeze`.
  - `PROP_URI` is construct-only and immutable after first set.
- **Dependencies**: URI asset/discoverer APIs, pbutils missing-plugin messaging, timeline child property lookup (`GstVideoFlip::video-direction`).
- **Integration role**: Main clip source path for external video files and still images.
- **Risks**:
  - Rotation handling depends on flip mode values and orientation tag parsing; incorrect tags can skew natural size.
  - Missing `deinterlace` plugin degrades behavior (warns but continues).
- **Study notes**: Follow call chain through `ges-uri-source.c` and `ges-uri-asset` stream info to understand asset-level metadata flow.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-video-uri-source.h`

- **Purpose**: Public declaration of `GESVideoUriSource`.
- **Important symbols/config**:
  - Struct embeds `GESVideoSource`, stores `uri` and `priv` (`GESUriSource*` helper state).
  - Declares child-properties doc hook.
- **Dependencies**: `ges-video-source.h`, forward-declared `GESUriSource`.
- **Integration role**: API surface used by clip/source construction and bindings.
- **Risks**: Mixed `uri`/`priv->uri` ownership pattern is subtle; implementation must keep them in sync.
- **Study notes**: Check `ges_uri_source_init()` usage to understand private helper lifecycle.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-xml-formatter.c`

- **Purpose**: Full XML load/save implementation for `.xges` project format, including assets, timeline/layers/clips/effects/control bindings, groups, encoding profiles, and subprojects.
- **Important symbols/config**:
  - Version constants: `API_VERSION=0`, `MINOR_VERSION=8`.
  - Parser callbacks: `_parse_element_start/_end` dispatch to `_parse_*` helpers.
  - Serializer helpers: `_serialize_properties`, `_save_*` family.
  - Global subproject map: `uri_subprojects_map` guarded by `uri_subprojects_map_lock`.
  - `min_version` is auto-raised based on used features.
- **Dependencies**: `GESBaseXmlFormatter`, GLib `GMarkup`, GstCaps/Structure serialization, encoding profiles, control bindings, project/asset APIs.
- **Integration role**: Primary persistence format for GES projects; called by formatter load/save entrypoints.
- **Risks**:
  - Complex parsing path with many manual conversions (`strtoull/strtoll`) and `errno` checks; malformed input handling is broad but brittle.
  - Subproject extraction writes temp files and tracks line/char offsets; edge cases in nested markup can be hard to debug.
  - Global URI map introduces shared mutable state across formatter instances.
- **Study notes**: Start from `_save_project()` and `_parse_element_start()`; map each XML tag to corresponding add_* call in `ges-base-xml-formatter`.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-xml-formatter.h`

- **Purpose**: Type declaration for `GESXmlFormatter`.
- **Important symbols/config**:
  - `GES_DECLARE_TYPE(XmlFormatter, ...)`, embeds `GESBaseXmlFormatter`.
- **Dependencies**: `ges-base-xml-formatter.h`.
- **Integration role**: Public formatter type registration/introspection.
- **Risks**: None notable in header; behavior complexity is in `.c`.
- **Study notes**: Pair with `ges_formatter_class_register_metas` in `.c` for format registration details.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges.c`

- **Purpose**: Library init/deinit and option-group plumbing for GES.
- **Important symbols/config**:
  - Init guards: `init_lock`, `initialized_thread` (thread affinity enforced for deinit).
  - `ges_init_post()`: validates prerequisites (`nlecomposition`), sets up asset/formatter systems, registers element types (`gesvideoscale`, `gesaudiomixer`, `gescompositor`, `framepositioner`, `gespipeline`).
  - CLI options: `--ges-version`, sample path relocation options.
- **Dependencies**: Core GStreamer, URI asset setup/cleanup, formatter registration, type/class refs.
- **Integration role**: Entry point required before using GES APIs.
- **Risks**:
  - Deinit asserts same thread as init; misuse in multithreaded apps can abort.
  - Init partially depends on plugin presence; missing `nle` causes failure.
- **Study notes**: Verify interaction between `ges_init()`, `ges_init_check()`, and option parsing when embedding in larger apps.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges.h`

- **Purpose**: Umbrella public header for GES APIs and type includes.
- **Important symbols/config**:
  - Re-exports broad API surface (timeline, clips, sources, transitions, formatter, project, etc.).
  - Declares init/version/status APIs.
- **Dependencies**: Large include graph across GES and GStreamer.
- **Integration role**: Primary include for applications.
- **Risks**: Heavy include cost; transitive dependency churn can affect compile time/API visibility.
- **Study notes**: For minimal builds, include narrower headers instead of umbrella where possible.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/gesmarshal.list`

- **Purpose**: Input signatures for generated GLib marshallers.
- **Important symbols/config**:
  - `VOID:OBJECT`
  - `VOID:OBJECT,INT,INT`
- **Dependencies**: Build-time marshaller generation flow.
- **Integration role**: Supports signal callback ABI glue where generic marshallers are insufficient.
- **Risks**: Signature drift vs actual signal declarations can cause runtime issues.
- **Study notes**: Locate generated marshaller C/H usage in the tree when tracing signal emissions.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/gesvideoscale.c`

- **Purpose**: `GESVideoScale` bin element that dynamically updates scaling caps based on `GESFrameCompositionMeta`.
- **Important symbols/config**:
  - Internal pipeline: `videoscale ! capsfilter`.
  - Custom sink chain reads frame composition meta and updates dimensions via `set_dimension()`.
  - Resets cached width/height on `PAUSED->READY`.
- **Dependencies**: GStreamer core, `ges-frame-composition-meta`.
- **Integration role**: Registered in `ges_init_post()` as `"gesvideoscale"` for effect/scaling workflows.
- **Risks**:
  - Caps rewritten during streaming; frequent dimension changes may stress renegotiation paths.
  - Forces PAR to `1/1` in caps, which may not match all source expectations.
- **Study notes**: Compare behavior with `gstframepositioner` metadata producer for end-to-end sizing pipeline.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/glib-compat-private.h`

- **Purpose**: Compatibility shim for `g_sort_array` on older GLib (<2.81.1).
- **Important symbols/config**:
  - Macro maps `g_sort_array` to inline `gst_g_sort_array`.
  - Bounds-checks `n_elements` then calls `g_qsort_with_data`, else aborts.
- **Dependencies**: GLib version macros.
- **Integration role**: Keeps source portable across GLib versions without ABI concern.
- **Risks**: Hard abort path if invalid element count; acceptable internally but abrupt.
- **Study notes**: Confirm all calls pass mutable arrays and valid `gssize` range.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/gstframepositioner.c`

- **Purpose**: `GstFramePositioner` base-transform that writes per-frame composition metadata (alpha/position/size/zorder/operator) and syncs positioning with track caps/restrictions.
- **Important symbols/config**:
  - Properties include int/float pairs (`posx/fposx`, `width/fwidth`, etc.) and controllable `operator`.
  - `gst_compositor_operator_get_type_and_default_value()` introspects compositor pad enum dynamically.
  - `auto_position()`, `reposition_properties()`, `gst_frame_positioner_update_properties()` implement adaptive sizing/repositioning.
  - `ges_frame_positioner_set_source_and_filter()` binds track source + capsfilter and tracks restriction changes.
- **Dependencies**: GstBaseTransform, GES track/clip APIs, frame-composition meta, compositor factory from `ges-internal`.
- **Integration role**: Central metadata tagging element used in transition and source pipelines before compositing.
- **Risks**:
  - Complex logic around track mixing, downstream scaling, and aspect-ratio changes; regressions can cause visual placement drift.
  - Control-binding rescaling only handles direct/timed-value sources; other binding types are ignored with FIXME logs.
  - Potential typo bug in header macro (`GST_IS_FRAME_POSITIONNER_CLASS` uses `klass` token).
- **Study notes**: Trace both property-set path and transform path to understand when caps vs metadata are authoritative.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/gstframepositioner.h`

- **Purpose**: Internal/public-ish declaration of `GstFramePositioner`.
- **Important symbols/config**:
  - Full struct fields exposed (no padding, explicitly “should never be made public” note).
  - Declares helper internals:
    - `gst_frame_positioner_check_can_add_binding`
    - `gst_compositor_operator_get_type_and_default_value`
    - `ges_frame_positioner_set_source_and_filter`
- **Dependencies**: GstBaseTransform, GES track/track-element.
- **Integration role**: Shared internal contract for positioner integration.
- **Risks**: Macro typo risk noted above; exposed struct increases coupling.
- **Study notes**: Treat as internal ABI; refactors must update both C and users carefully.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/meson.build`

- **Purpose**: Build definition for `libges-1.0`, headers install, lexer generation, GIR, pkg-config, dependency override.
- **Important symbols/config**:
  - `ges_sources` / `ges_headers` exhaustive lists.
  - Conditional `ges-pitivi-formatter` inclusion when `libxml_dep` is found.
  - Flex custom target generates `lex.priv_ges_parse_yy.c` + header from `parse.l`.
  - Registers pkg-config package `gst-editing-services-1.0`.
- **Dependencies**: Meson, GStreamer deps (`gst`, `gstbase`, `gstpbutils`, `gstcontroller`), optional GIR/libxml/flex.
- **Integration role**: Defines compilation/link/install behavior and introspection generation.
- **Risks**:
  - Missing `flex` hard-errors build.
  - Manual source/header lists require maintenance to avoid stale omissions.
- **Study notes**: Check sync between source lists and installed headers when adding new public API.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/parse.l`

- **Purpose**: Flex lexer for GES structure parser syntax (clips, effects, tracks, setters, keyframes, values).
- **Important symbols/config**:
  - Reentrant scanner (`%option reentrant`) with `GESStructureParser *` extra state.
  - Token patterns for commands (`+clip`, `+transition`, `set-*`, etc.).
  - `VALUE` grammar approximates `gst_structure_from_string` token set.
- **Dependencies**: Generated scanner feeds `ges-structure-parser` callbacks.
- **Integration role**: Front-end tokenizer for command-line/structured editing input format.
- **Risks**:
  - Token character set constraints can reject unexpected locale/symbol input.
  - Fallback `.` rule sends unknown chars to default parser path, so subtle syntax errors may degrade into confusing parser behavior.
- **Study notes**: Pair with parser implementation (`ges-structure-parser.c`) to understand full grammar/AST behavior.

