# Research: sources/multimedia/gstreamer/subprojects/gst-editing-services/docs/libs/GESTimeOverlaySourceClip-children-props.md

Source group: `group-023970-8c3d656b9fc2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/docs/libs/GESAudioTestSource-children-props.md`
- **Purpose**: Generated reference of child properties exposed by `GESAudioTestSource` (test-tone source plus audio processing controls).
- **Important symbols/config**: `freq`, `volume` (appears twice via different owners), `mute`, `reverse`, `input-channels-reorder`, `input-channels-reorder-mode`, `mix-matrix`.
- **Dependencies**: Links to underlying element properties from `audiotestsrc`, `audioconvert`, `volume`, and `nlesource`.
- **Integration role**: Documents which downstream GStreamer child props can be tuned from a GES timeline element.
- **Risks**: Duplicate `volume` entries can confuse API users about which element owns effective gain; channel reorder/mix settings can silently change channel layout.
- **Study notes**: Treat this as generated surface area, not semantic precedence documentation.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/docs/libs/GESAudioUriSource-children-props.md`
- **Purpose**: Child-property reference for URI-backed audio clips in GES.
- **Important symbols/config**: Channel mapping controls (`input-channels-reorder`, `...-mode`, `mix-matrix`), playback controls (`mute`, `reverse`), gain (`volume`).
- **Dependencies**: `audioconvert`, `volume`, `nlesource`.
- **Integration role**: Defines per-clip audio transform knobs for imported media.
- **Risks**: Forced reorder mode can break intended multichannel semantics; `mix-matrix` complexity raises misconfiguration risk.
- **Study notes**: Compare with `GESAudioTestSource`; same processing layer but no test-tone generator params.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/docs/libs/GESTimeOverlayClip-children-props.md`
- **Purpose**: Property surface for a clip combining test audio/video and rendered time text overlay.
- **Important symbols/config**: Text style/placement (`font-desc`, `halignment`, `valignment`, `text-x/y/width`), time source (`time-mode`), video generation (`pattern`, `video-direction`, geometry), audio (`freq`, `mute`, duplicate `volume`).
- **Dependencies**: `videotestsrc`, `audiotestsrc`, `volume`, `timeoverlay`, `GstBaseTextOverlay`, `GstVideoDirection`, `nlesource`.
- **Integration role**: Useful for diagnostics/slates where both synthetic media and time stamping are required in one GES clip.
- **Risks**: Mixed concerns (audio/video/text) increase parameter interaction complexity; duplicate `volume` docs may mislead.
- **Study notes**: `time-mode` enum here is shorter than in `GESTimeOverlaySourceClip`, indicating class/version capability differences.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/docs/libs/GESTimeOverlaySourceClip-children-props.md`
- **Purpose**: Rich child-property map for a compositable source clip with time overlay, test media options, and audio channel controls.
- **Important symbols/config**: Float + int geometry (`fposx/y`, `fwidth/fheight`, `posx/y`, `width/height`), composition (`operator`, `zorder`), overlay (`time-mode`, text placement), audio routing (`input-channels-reorder*`, `mix-matrix`), duplicate `reverse` and `volume`.
- **Dependencies**: `videotestsrc`, `audiotestsrc`, `audioconvert`, `timeoverlay`, `volume`, `nlesource`, `GstBaseTextOverlay`, `GstVideoDirection`.
- **Integration role**: Central “advanced source” doc for timeline compositing and diagnostics.
- **Risks**: Duplicate property entries (`reverse`, `volume`) suggest inherited/aliased props and can cause ambiguity; manual `zorder` overrides layer priority (explicit warning).
- **Study notes**: Extended `time-mode` enum (includes buffer counters/reference timestamp) indicates newer `timeoverlay` capabilities than sibling docs.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/docs/libs/GESTitleSource-children-props.md`
- **Purpose**: Child properties for text/title rendering source with compositing and background pattern support.
- **Important symbols/config**: Text content/style (`text`, `font-desc`, `color`, `outline-color`, `draw-shadow`, `shaded-background`), positioning/alignment (`halignment`, `valignment`, `xpos/ypos`, `x-absolute/y-absolute`), compositing (`operator`, `zorder`), background test pattern controls.
- **Dependencies**: `GstBaseTextOverlay`, `videotestsrc`, `GstVideoDirection`, `nlesource`.
- **Integration role**: Documents full title card control surface in GES timelines.
- **Risks**: Multiple positioning models (absolute/clamped/int/float) can conflict if set together; `zorder` override can break expected layer ordering.
- **Study notes**: Presence of both rendered metrics (`text-width/height/x/y`) and styling props helps separate “inputs” vs “computed outputs”.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/docs/libs/GESTransitionClip-children-props.md`
- **Purpose**: Minimal property reference for transition clip behavior.
- **Important symbols/config**: `border` and `invert`, each documented twice (legacy/effect element vs GES transition abstraction).
- **Dependencies**: `smptealpha` and `GESVideoTransition`.
- **Integration role**: Bridges low-level transition-mask params into clip-level editing API.
- **Risks**: Type mismatch on duplicated `border` (`gint` vs `guint`) can confuse bindings/users; duplicate names obscure authoritative source.
- **Study notes**: Useful signal that transition props may be exposed through multiple owner types.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/docs/libs/GESVideoTestSource-children-props.md`
- **Purpose**: Property doc for synthetic video source clips in GES.
- **Important symbols/config**: Pattern/color generation (`pattern`, `foreground-color`, `background-color`), composition (`alpha`, `operator`, `zorder`), transform/orientation (`video-direction`), geometry (int/float forms), `reverse`.
- **Dependencies**: `videotestsrc`, `GstVideoDirection`, `nlesource`.
- **Integration role**: Core reference for generating slate/test visuals in timelines.
- **Risks**: Many pattern enum values increase accidental mismatch risk; manual `zorder` override warning indicates layering hazards.
- **Study notes**: Float and int geometry duplication likely reflects convenience APIs and inherited transform layers.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/docs/libs/GESVideoUriSource-children-props.md`
- **Purpose**: Child-property reference for URI-backed video clips with compositing controls.
- **Important symbols/config**: Position/size (`pos*`, `fpos*`, `width/height`, `fwidth/fheight`), alpha/compositing (`alpha`, `operator`, `zorder`), orientation (`video-direction`), `reverse`.
- **Dependencies**: `GstVideoDirection`, `nlesource` (and composition internals implied by `operator`).
- **Integration role**: Defines per-clip transform/compositing knobs for imported video assets.
- **Risks**: Conflicting geometry representations can produce non-obvious precedence; `zorder` manual override can desync from layer priority model.
- **Study notes**: Compared with `GESVideoTestSource`, lacks test-pattern controls, confirming media-origin distinction.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/docs/libs/document-children-props.py`
- **Purpose**: Generator script that introspects GES timeline elements and writes `*-children-props.md` docs.
- **Important symbols/config**:
  - `overrides`: maps owner type names to link targets or suppression (`False`).
  - `get_enum_values_from_property()`: compatibility path for enum extraction across PyGObject versions, including enum gaps handling.
  - `add_clip()`: builds timeline with representative clips/elements to enumerate child properties.
  - Output naming: `gtype + '-children-props.md'`.
- **Dependencies**: GI introspection modules `Gst`, `GES`, `GObject`; local test asset `tests/check/assets/audio_video.ogg`.
- **Integration role**: Primary automation for keeping docs synced with runtime-exposed child properties.
- **Risks**:
  - Enum-gap compensation mutates loop bound (`n_values += 1`) and may over/under-collect edge cases.
  - Generated duplicates (same property name from different owner types) are not de-duplicated, causing ambiguity in docs.
  - Requires runtime GI environment and asset path availability.
- **Study notes**: Duplicate entries seen in docs are expected artifacts of introspection across multiple owner types; link override table is key to readable cross-references.

