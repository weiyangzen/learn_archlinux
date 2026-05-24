# Research: sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-track-element-deprecated.h

Source group: `group-023982-ed5d7911da23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-timeline.c`

- **Purpose**: Core `GESTimeline` implementation (`GstBin` subclass) managing layers, tracks, clip/track-element placement, commit flow, auto-transitions, snapping, stream selection, and persistence hooks.
- **Important symbols/config**:
  - Private state: `GESTimelinePrivate` (tree, duration, auto-transition flags, snapping state, group list, stream collection, commit synchronization fields, edit-API disable flag).
  - Locking macros: `LOCK_DYN/UNLOCK_DYN` around `dyn_mutex` for MT-sensitive timeline mutations.
  - Signals: `track-added/removed`, `layer-added/removed`, `group-added/removed`, `snapping-started/ended`, `select-tracks-for-object`, `select-element-track`, `commited`.
  - Properties: `duration` (read-only), `auto-transition`, `snapping-distance`.
- **Dependencies**:
  - Internal modules: timeline tree (`ges-timeline-tree`), layers, tracks, clips, auto-transition helper.
  - GStreamer: `GstBin` message/event overrides, ghost pads, stream collection/events, state changes.
  - Project/extractable/meta-container interfaces for asset binding and load/save.
- **Integration role**:
  - Orchestrates mapping from clips to track elements via default or user-provided track selection signals.
  - Keeps output pads per track via ghost pads and handles stream-start/group-id rewriting.
  - Commit pipeline: creates transitions, resyncs layer priorities, commits each track, emits `commited`.
  - Enforces/coordinates overlap and auto-transition behavior described in doc block.
- **Risks / sharp edges**:
  - Many deprecated non-MT-safe getters still exist (raw list/pointer returns).
  - Global static `nb_assets` for extractable IDs is unsynchronized.
  - `all_elements` keyed by mutable element names (comment notes awkward rename handling).
  - Commit freeze/thaw and delayed commit logic can hide timing bugs if callers assume immediate application.
  - Track/layer add-after-population paths can partially fail track placement (error side channel via `track_selection_error`).
- **Study notes**:
  - Focus on `ges_timeline_commit_unlocked`, `_get_selected_tracks`, `clip_track_element_added_cb`, and auto-transition create/find paths.
  - Distinguish “editing API enabled” mode vs `ges_timeline_disable_edit_apis` (turns off snap/auto-transition guarantees).

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-timeline.h`

- **Purpose**: Public API surface and type declaration for `GESTimeline`.
- **Important symbols/config**:
  - Struct exposes `layers` and deprecated `tracks` fields.
  - Macros: `ges_timeline_get_project`, `GES_TIMELINE_GET_TRACKS/LAYERS`.
  - API includes construction, load/save, track/layer management, commit APIs, frame-time conversion, edit-API toggle.
- **Dependencies**:
  - `gst/gst.h`, `gstdiscoverer`, GES type system/macros.
- **Integration role**:
  - Contract for applications and higher-level GES objects to manipulate timeline lifecycle and editing behavior.
- **Risks / sharp edges**:
  - Header still exposes deprecated/unsafe accessors (`ges_timeline_get_groups`, `ges_timeline_get_track_for_pad`).
  - Direct macro access to struct lists is not MT-safe.
- **Study notes**:
  - Treat “_full” APIs as preferred MT-safe replacements in modern usage.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-title-clip.c`

- **Purpose**: `GESTitleClip` (`GESSourceClip` subclass) that wraps title-specific child properties and creates `GESTitleSource` track elements for video tracks.
- **Important symbols/config**:
  - Private `track_titles` list tracks child `GESTitleSource` instances.
  - Deprecated clip-level properties (`text`, `font-desc`, alignments, colors, position) proxy to child properties.
  - `create_track_element` only returns a source for `GES_TRACK_TYPE_VIDEO`.
  - Container callbacks `_child_added/_child_removed` maintain `track_titles`.
- **Dependencies**:
  - `ges-title-source`, source-clip/container/track-element APIs, timeline element locking helpers.
- **Integration role**:
  - Clip-level UX wrapper over per-track title sources; enables old API while newer child-property API remains canonical.
- **Risks / sharp edges**:
  - Heavy deprecation surface; legacy getters/setters return allocated strings in some cases.
  - Background mapping uses `"foreground-color"` behind deprecated `"background"` naming.
  - Assumes at least one track title for getters (uses `track_titles->data`).
- **Study notes**:
  - Migration path is `ges_timeline_element_set/get_children_properties` on the clip or child elements.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-title-clip.h`

- **Purpose**: Public type/API declaration for `GESTitleClip`.
- **Important symbols/config**:
  - Almost all property-style setters/getters are marked `GES_DEPRECATED_FOR(...)`.
  - `ges_title_clip_new()` is the primary non-deprecated constructor here.
- **Dependencies**:
  - `GESSourceClip`, track/type headers.
- **Integration role**:
  - Keeps ABI for older title-clip callers while pushing child-property APIs.
- **Risks / sharp edges**:
  - Consumers relying on deprecated API will inherit legacy semantics and MT caveats.
- **Study notes**:
  - Prefer direct timeline-element child-property APIs and/or operate on `GESTitleSource`.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-title-source.c`

- **Purpose**: `GESTitleSource` (`GESVideoSource` subclass) that builds the actual source bin (`videotestsrc` + `textoverlay`) and exposes relevant child properties.
- **Important symbols/config**:
  - Private cached fields: text/font/alignment/colors/x/y plus pointers to created Gst elements.
  - `create_source` constructs `titlesrc-bin`, links bg `videotestsrc` to `textoverlay`, exports ghost `src`.
  - Child-property registration via `ges_track_element_add_children_props` with whitelists.
  - `_lookup_child` remaps `"background"` and `"GstTextOverlay:background"` to `"foreground-color"`.
  - `disable_scale_in_compositor = TRUE`, default has-internal-source overridden to `FALSE`.
- **Dependencies**:
  - GES video-source/track-element base classes, GStreamer `textoverlay` and `videotestsrc`.
- **Integration role**:
  - Rendering backend for title clips; property control/animation can bind to exposed child properties.
- **Risks / sharp edges**:
  - No property IDs declared in `GObject` layer; all meaningful control flows through child properties.
  - Uses specific plugin elements; runtime availability matters (`textoverlay`, `videotestsrc`).
- **Study notes**:
  - Property surface is intentionally child-property-driven, not classical GObject property-driven.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-title-source.h`

- **Purpose**: Public declaration for `GESTitleSource` and its legacy direct setters/getters.
- **Important symbols/config**:
  - Documents “Children Properties” as core external interface.
  - Exposes text/font/alignment/color/position API methods.
- **Dependencies**:
  - `GESVideoSource`.
- **Integration role**:
  - Public programmable unit for standalone title track elements and internals of `GESTitleClip`.
- **Risks / sharp edges**:
  - Getter signatures return `const` pointers/values though some docs imply allocated results in deprecated paths.
- **Study notes**:
  - For new code, child-property access patterns are still the most interoperable path.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-track-element-asset.c`

- **Purpose**: `GESTrackElementAsset` specialization of `GESAsset` carrying track-type metadata and optional natural-framerate virtual dispatch.
- **Important symbols/config**:
  - Property `track-type` (`GParamSpecFlags`, construct/readwrite).
  - Class vfunc hook `get_natural_framerate`.
  - Helpers: `ges_track_element_asset_set/get_track_type`, `..._get_natural_framerate`.
- **Dependencies**:
  - GES asset base class/type system.
- **Integration role**:
  - Feeds extraction-time defaults for `GESTrackElement` (notably in `ges_track_element_set_asset`).
- **Risks / sharp edges**:
  - Default framerate return is `(0, -1)` and `FALSE`; callers must check return value.
- **Study notes**:
  - This is metadata plumbing, not media logic; key for clip/element creation consistency.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-track-element-asset.h`

- **Purpose**: Public declarations for `GESTrackElementAsset`.
- **Important symbols/config**:
  - Class vfunc contract for `get_natural_framerate`.
  - API for track type and natural framerate queries.
- **Dependencies**:
  - `GESAsset`, GIO/GObject headers.
- **Integration role**:
  - Exposed extension point for track-element asset subclasses.
- **Risks / sharp edges**:
  - API returns `const GESTrackType` (cosmetic constness, not deep immutability).
- **Study notes**:
  - Review subclasses to see real framerate inference behavior.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-track-element-deprecated.h`

- **Purpose**: Compatibility header for deprecated `GESTrackElement` APIs.
- **Important symbols/config**:
  - Deprecated wrappers for child-property access, lookup/listing, edit, and old gnlobject accessor.
- **Dependencies**:
  - Modern replacements in `GESTimelineElement`/`GESTrackElement`.
- **Integration role**:
  - Maintains source compatibility for older consumers.
- **Risks / sharp edges**:
  - Encourages non-MT-safe/legacy call paths if used in new code.
- **Study notes**:
  - Treat as migration map only; avoid in fresh implementations.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-track-element.c`

- **Purpose**: Core abstract `GESTrackElement` implementation: NLE object wrapping, timing/property propagation, track assignment, child-property exposure, and control-binding management.
- **Important symbols/config**:
  - Private fields: `nleobject`, controlled `element`, `track`, track type, active/layer-active, bindings table, internal-source flags, outpoint/clamp settings.
  - Virtuals wired into `GESTimelineElement`: set start/inpoint/duration/max-duration/priority, natural framerate, deep-copy props.
  - Constructed path defaults track type/internal-source behavior via class ABI knobs.
  - Control binding API: create/remove/query bindings; supports `direct` and `direct-absolute`.
  - Auto-clamp logic updates timed control sources to inpoint/outpoint window.
- **Dependencies**:
  - GStreamer controller subsystem (`GstControlBinding`, timed value/interpolation sources).
  - NLE object model (nleobject factory + wrapped child element).
  - Clip parent validation hooks (`ges_clip_can_set_*_of_child`).
- **Integration role**:
  - Fundamental bridge between high-level GES timeline semantics and low-level track/NLE execution.
  - Shared mechanism used by sources/effects/transitions for property control and timing constraints.
- **Risks / sharp edges**:
  - `dispose` hard-errors if element still belongs to a track (strict lifecycle requirement).
  - Control-source clamping assumes timed-value control sources; non-timed sources are ignored.
  - Several getters are deprecated due to MT-safety; full-ref variants should be preferred.
  - In-point/max-duration constraints depend on `has-internal-source`, and incorrect flagging can block valid edits.
- **Study notes**:
  - Key functions: `ges_track_element_set_asset`, `ges_track_element_create_gnl_object_func`, `_update_control_source`, `ges_track_element_set_control_source`.
  - Understand parent clip veto paths before debugging “can’t set property” behavior.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-track-element.h`

- **Purpose**: Public API/type declaration for `GESTrackElement`.
- **Important symbols/config**:
  - Class ABI flags/macros include `default_has_internal_source`.
  - Public APIs for track/type, activity, internal-source semantics, control bindings, and child-property registration helpers.
  - Includes deprecated API shim header.
- **Dependencies**:
  - `GESTimelineElement`, `GESClip`, `GESTrack`, GStreamer controller headers.
- **Integration role**:
  - Main consumer-facing contract for all concrete track elements (sources, effects, operations).
- **Risks / sharp edges**:
  - Mix of legacy and modern APIs in same header can cause accidental deprecated usage.
- **Study notes**:
  - Prefer `_full` accessor variants and timeline-element child-property APIs for new code.

