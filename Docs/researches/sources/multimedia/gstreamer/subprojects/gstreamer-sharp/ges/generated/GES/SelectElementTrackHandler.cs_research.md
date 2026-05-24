# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/SelectElementTrackHandler.cs

Source group: `group-025166-e7661fca19f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/Marker.cs`
- **Purpose:** Managed wrapper for `GES.Marker` plus full `IMetaContainer` API surface.
- **Important symbols/config:** Read-only `Position`; `NotifyMeta` signal and virtual override chain; many `Get*`/`Set*`/`RegisterMeta*` methods; `GType`, `class_abi`, `abi_info`.
- **Dependencies:** `ges-1.0` C API, `GLib.Object`, `GLib.Value`, `Gst.DateTime`, `GES.MarkerList`, marshalling helpers.
- **Integration role:** Per-marker metadata access point used by timeline/marker-list tooling.
- **Risks:** Heavy manual marshal/unmarshal (`IntPtr`, `PtrToStructure`) can break on ABI mismatch or ownership mistakes.
- **Study notes:** Compare its meta API with `Timeline` and `MetaContainerAdapter` (same pattern, repeated bindings).

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/MarkerAddedHandler.cs`
- **Purpose:** Signal delegate/args wrapper for `marker-added`.
- **Important symbols/config:** `MarkerAddedHandler`, `MarkerAddedArgs.Position`, `MarkerAddedArgs.Marker`.
- **Dependencies:** `GLib.SignalArgs`, `GES.Marker`.
- **Integration role:** Typed event contract consumed by `MarkerList.MarkerAdded`.
- **Risks:** Positional `Args[]` casting; ABI/signal signature drift would fail at runtime.
- **Study notes:** Keep index mapping aligned with native signal parameters.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/MarkerFlags.cs`
- **Purpose:** Managed enum for marker-list behavior flags.
- **Important symbols/config:** `[Flags]` enum values `None`, `Snappable`; `MarkerFlagsGType`.
- **Dependencies:** `ges_marker_flags_get_type()` from `ges-1.0`.
- **Integration role:** Used by `MarkerList.Flags` property.
- **Risks:** Enum expansion upstream requires regeneration.
- **Study notes:** Check whether additional flags exist in target GES version.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/MarkerList.cs`
- **Purpose:** Wrapper for marker collection operations and marker lifecycle signals.
- **Important symbols/config:** `Flags` property; signals `MarkerAdded/MarkerMoved/MarkerRemoved`; methods `Add`, `Move`, `Remove`, `Size`; `Markers` array getter.
- **Dependencies:** `GES.Marker`, `MarkerFlags`, GLib signal override plumbing.
- **Integration role:** Timeline metadata can embed/retrieve marker lists via meta-container APIs.
- **Risks:** List ownership conversions (`ListPtrToArray`) and signal callback marshalling are runtime-sensitive.
- **Study notes:** Validate marker ordering/identity behavior when moving/removing items.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/MarkerMovedHandler.cs`
- **Purpose:** Typed handler for marker move events.
- **Important symbols/config:** `PreviousPosition`, `NewPosition`, `Marker`.
- **Dependencies:** `GLib.SignalArgs`, `GES.Marker`.
- **Integration role:** Event payload for `MarkerList.MarkerMoved`.
- **Risks:** `Args[]` index coupling to native signature.
- **Study notes:** Useful for UI synchronization logic (timeline scrubbing/edit feedback).

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/MarkerRemovedHandler.cs`
- **Purpose:** Typed handler for marker removal events.
- **Important symbols/config:** `MarkerRemovedHandler`, `MarkerRemovedArgs.Marker`.
- **Dependencies:** `GLib.SignalArgs`, `GES.Marker`.
- **Integration role:** Event payload for `MarkerList.MarkerRemoved`.
- **Risks:** Runtime cast failures if signal ABI changes.
- **Study notes:** Simple wrapper, mostly generated boilerplate.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/MetaContainerAdapter.cs`
- **Purpose:** GInterface adapter that exposes `IMetaContainer` on objects that may only implement it natively.
- **Important symbols/config:** `_gtype`, `GetObject(...)` adapter factory, `Implementor`, `NotifyMeta` signal, full meta API mirror (`Get*`, `Set*`, `Register*`, `Foreach`).
- **Dependencies:** `GLib.GInterfaceAdapter`, `ges_meta_container_*`, implementor must be `GLib.Object`.
- **Integration role:** Normalizes metadata access across classes without duplicating caller logic.
- **Risks:** Same marshalling/ownership pitfalls as `Marker`; adapter path can hide concrete type assumptions.
- **Study notes:** Compare with direct implementations to decide whether to call via interface or concrete class.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/MetaFlag.cs`
- **Purpose:** Access/permission flags for metadata keys.
- **Important symbols/config:** `Readable`, `Writable`, `Readwrite`.
- **Dependencies:** `ges_meta_flag_get_type()`.
- **Integration role:** Used by `RegisterMeta*` and registration checks.
- **Risks:** Semantics are native-defined; wrapper does not enforce policies.
- **Study notes:** Treat as declaration metadata, not automatic runtime ACL.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/MetaForeachFunc.cs`
- **Purpose:** Delegate type for iterating metadata entries.
- **Important symbols/config:** `MetaForeachFunc(IMetaContainer, string, GLib.Value)`.
- **Dependencies:** `IMetaContainer`, `GLib.Value`.
- **Integration role:** Callback shape used by `Foreach` methods.
- **Risks:** `GLib.Value` lifetime/type interpretation is caller-sensitive.
- **Study notes:** Validate value type before casting in callback consumers.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/MissingUriHandler.cs`
- **Purpose:** Signal payload for project missing-resource resolution.
- **Important symbols/config:** `Error` (`IntPtr`), `WrongAsset` (`GES.Asset`).
- **Dependencies:** `GLib.SignalArgs`, asset types.
- **Integration role:** Used by `Project.MissingUri` flow.
- **Risks:** Raw error pointer is untyped at this layer.
- **Study notes:** Pair with `Project.OnMissingUri` override behavior for full flow.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/MultiFileSource.cs`
- **Purpose:** Wrapper for URI-driven multi-file video source.
- **Important symbols/config:** `[Obsolete]`; constructor `ges_multi_file_source_new(uri)`; read-only `Uri`.
- **Dependencies:** `GES.VideoSource`, `ges-1.0`.
- **Integration role:** Legacy source element in source hierarchy.
- **Risks:** Obsolete API suggests migration pressure; ABI fields include reserved slots.
- **Study notes:** Prefer newer source APIs unless compatibility requires this type.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/NotifyMetaHandler.cs`
- **Purpose:** Typed signal contract for metadata change notifications.
- **Important symbols/config:** `Key`, `Value`.
- **Dependencies:** `GLib.SignalArgs`, `GLib.Value`.
- **Integration role:** Shared by `Marker`, `Timeline`, and `MetaContainerAdapter`.
- **Risks:** Value typing is dynamic.
- **Study notes:** Central event for metadata-driven UI/state refresh.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/Operation.cs`
- **Purpose:** Base wrapper for timeline operations/effects (`TrackElement` subclass).
- **Important symbols/config:** Protected constructors; `GType`; ABI reserved fields.
- **Dependencies:** `GES.TrackElement`, `ges_operation_get_type`.
- **Integration role:** Parent of concrete operations like `TextOverlay`.
- **Risks:** No behavior exposed here; extensibility relies on native subclasses.
- **Study notes:** Treat as structural type in class hierarchy.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/OperationClip.cs`
- **Purpose:** Clip-level base class for operation clips.
- **Important symbols/config:** Protected constructors, `GType`, ABI scaffolding.
- **Dependencies:** `GES.Clip`.
- **Integration role:** Parent for `OverlayClip` and other operation clip variants.
- **Risks:** Mostly ABI plumbing; little managed-side guardrails.
- **Study notes:** Useful for type filtering in clip collections.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/OverlayClip.cs`
- **Purpose:** Wrapper base for overlay clip types.
- **Important symbols/config:** Protected constructors, `GType`, ABI reserved fields.
- **Dependencies:** `GES.OperationClip`.
- **Integration role:** Parent for `TextOverlayClip`.
- **Risks:** Thin layer; behavior expected from native implementation.
- **Study notes:** Hierarchy bridge more than functional API.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/Pipeline.cs`
- **Purpose:** Main GES playback/render pipeline wrapper with preview and thumbnail APIs.
- **Important symbols/config:** Properties `AudioFilter/AudioSink/VideoFilter/VideoSink/Timeline/Mode`; methods `SetMode`, `SetRenderSettings`, `GetThumbnail*`, `SaveThumbnail`; implements `Gst.Video.IVideoOverlay`.
- **Dependencies:** `ges-1.0`, `gstvideo-1.0-0.dll`, `Gst.Pipeline`, `Gst.PbUtils.EncodingProfile`, `Gst.Sample`.
- **Integration role:** Runtime execution engine connecting `Timeline` to preview/render output.
- **Risks:** Platform-specific DLL name (`gstvideo-1.0-0.dll`) may be problematic outside expected runtime packaging; native errors surfaced as `GLib.GException`.
- **Study notes:** Distinguish preview sink APIs from render settings APIs; mode flags control behavior.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/PipelineFlags.cs`
- **Purpose:** Bitflags for pipeline operating modes.
- **Important symbols/config:** `AudioPreview`, `VideoPreview`, `FullPreview`, `Render`, `SmartRender`.
- **Dependencies:** `ges_pipeline_flags_get_type`.
- **Integration role:** Used by `Pipeline.Mode` and `SetMode`.
- **Risks:** Bitwise combinations allowed; not all combos may be valid in native runtime.
- **Study notes:** `FullPreview = 3` is combined audio+video preview.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/PitiviFormatter.cs`
- **Purpose:** Formatter wrapper likely targeting Pitivi project serialization.
- **Important symbols/config:** `ges_pitivi_formatter_new`, `GType`.
- **Dependencies:** `GES.Formatter`.
- **Integration role:** Candidate formatter for `Project`/`Timeline` save/load flows.
- **Risks:** No managed validation of compatibility with project content.
- **Study notes:** Pair with `Project.AddFormatter` and save APIs.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/Project.cs`
- **Purpose:** High-level project/asset container for loading, saving, and asset lifecycle management.
- **Important symbols/config:** `Uri`; signals (`Loaded`, `Loading`, `ErrorLoading`, `MissingUri`, `AssetAdded/Loading/Removed`, `ErrorLoadingAsset`); methods `AddAsset`, `CreateAsset*`, `Load`, `Save`, `ListAssets`, `ListEncodingProfiles`.
- **Dependencies:** `GES.Asset`, `GES.Timeline`, `Gst.PbUtils.EncodingProfile`, many `ges_project_*` APIs, custom class ABI callback offsets.
- **Integration role:** Orchestrates external media/assets and project persistence around timeline construction.
- **Risks:** Complex native callback wiring via class offsets; raw `IntPtr error` in multiple signal paths; mixed ownership (`Handle` vs `OwnedHandle`) needs caution.
- **Study notes:** Critical class for editor-like workflows; trace signal order during load failures and missing URI recovery.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/SelectElementTrackHandler.cs`
- **Purpose:** Signal args for track selection callback logic.
- **Important symbols/config:** `Clip`, `TrackElement`.
- **Dependencies:** `GLib.SignalArgs`, `GES.Clip`, `GES.TrackElement`.
- **Integration role:** Event payload for `Timeline.SelectElementTrack`.
- **Risks:** Signature mismatch would break selection routing.
- **Study notes:** Complements `Timeline` virtual handler returning selected `GES.Track`.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/SnappingEndedHandler.cs`
- **Purpose:** Event contract for snap-end notifications.
- **Important symbols/config:** `Obj1`, `Obj2`, `Position`.
- **Dependencies:** `GES.TrackElement`.
- **Integration role:** Used by `Timeline.SnappingEnded`.
- **Risks:** Raw positional semantics depend on native snapping behavior.
- **Study notes:** Pair with `SnappingStarted` to compute snap duration/feedback.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/SnappingStartedHandler.cs`
- **Purpose:** Event contract for snap-start notifications.
- **Important symbols/config:** `Obj1`, `Obj2`, `Position`.
- **Dependencies:** `GES.TrackElement`.
- **Integration role:** Used by `Timeline.SnappingStarted`.
- **Risks:** Same index-based signal argument reliance.
- **Study notes:** Useful hook for UX indicators during edit drag operations.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/Source.cs`
- **Purpose:** Base class for source track elements with overridable native hooks.
- **Important symbols/config:** Virtual callbacks `select_pad` and `create_source` via class ABI function pointers; `OnSelectPad`, `OnCreateSource`.
- **Dependencies:** `GES.TrackElement`, `Gst.Pad`, `Gst.Element`.
- **Integration role:** Extension point for custom source behavior in GES subclassing.
- **Risks:** Callback pointer wiring is fragile; wrong overrides can crash native pipeline.
- **Study notes:** Important for advanced custom sources; not just simple property wrapper.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/SourceClip.cs`
- **Purpose:** Wrapper for source clip type.
- **Important symbols/config:** Default ctor calls `ges_source_clip_new_time_overlay()`.
- **Dependencies:** `GES.Clip`.
- **Integration role:** Base clip class for source-derived clip types (`TestClip`).
- **Risks:** Constructor behavior is non-obvious (creates time-overlay flavored clip).
- **Study notes:** Verify expected clip subtype when using parameterless constructor.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/SourceClipAsset.cs`
- **Purpose:** Asset wrapper for source clip extraction.
- **Important symbols/config:** `GType`, inherited ABI.
- **Dependencies:** `GES.ClipAsset`.
- **Integration role:** Asset-layer representation of source clips in project systems.
- **Risks:** Thin generated wrapper; behavior deferred to native asset framework.
- **Study notes:** Useful for asset filtering/type checks.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/SourceSetupHandler.cs`
- **Purpose:** Signal delegate for source-setup callbacks.
- **Important symbols/config:** `SourceSetupArgs.Source` (`Gst.Element`).
- **Dependencies:** `GLib.SignalArgs`, GStreamer element types.
- **Integration role:** Hook point for configuring instantiated source elements.
- **Risks:** Runtime cast depends on signal payload correctness.
- **Study notes:** Common place to apply caps/properties on dynamic sources.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/TestClip.cs`
- **Purpose:** Synthetic source clip wrapper for test tone/pattern media generation.
- **Important symbols/config:** Constructors `new()` and `new(nick)`; properties `Freq`, `Mute`, `Volume`, `Vpattern`; methods/properties `Frequency`, `IsMuted`.
- **Dependencies:** `GES.SourceClip`, `VideoTestPattern`, `ges_test_clip_*`.
- **Integration role:** Useful for diagnostics, prototyping timelines without external media.
- **Risks:** Duplicate-ish APIs (`Freq` vs `Frequency`, `Mute` vs `IsMuted`) can confuse usage.
- **Study notes:** Prefer one property family consistently in codebase conventions.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/TextHAlign.cs`
- **Purpose:** Horizontal text alignment enum for text overlay APIs.
- **Important symbols/config:** `Left`, `Center`, `Right`, `Position`, `Absolute`.
- **Dependencies:** `ges_text_halign_get_type`.
- **Integration role:** Used by `TextOverlay` and `TextOverlayClip`.
- **Risks:** Numeric values are native ABI-coupled.
- **Study notes:** Distinguish `Position` vs `Absolute` semantics in native docs.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/TextOverlay.cs`
- **Purpose:** Operation-level text overlay element wrapper.
- **Important symbols/config:** `Color`, `FontDesc`, `Text`, `Halignment`, `Valignment`, `Xpos`, `Ypos`.
- **Dependencies:** `GES.Operation`, `ges_text_overlay_*`.
- **Integration role:** Effect element for overlaying styled text on video tracks.
- **Risks:** String marshalling and property expectations are unmanaged-runtime dependent.
- **Study notes:** Use when manipulating operation graph directly, not clip abstraction.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/TextOverlayClip.cs`
- **Purpose:** Clip-level text overlay abstraction.
- **Important symbols/config:** Properties mirror text styling/position (`Color`, `FontDesc`, `Text`, `Halignment`, `Valignment`, `Xpos`, `Ypos`); additional setter-only `Halign`/`Valign`.
- **Dependencies:** `GES.OverlayClip`, `ges_text_overlay_clip_*`.
- **Integration role:** Higher-level timeline clip for text overlays, likely easier than raw operation editing.
- **Risks:** API duplication (`Halignment` vs `Halign`, `Valignment` vs `Valign`) may cause inconsistent style updates.
- **Study notes:** Prefer property path used elsewhere in code to avoid confusion.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/TextVAlign.cs`
- **Purpose:** Vertical text alignment enum.
- **Important symbols/config:** `Baseline`, `Bottom`, `Top`, `Position`, `Center`, `Absolute`.
- **Dependencies:** `ges_text_valign_get_type`.
- **Integration role:** Used by text overlay wrappers.
- **Risks:** ABI-coupled enum values.
- **Study notes:** Same semantic caveat as horizontal alignment mode enums.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/Timeline.cs`
- **Purpose:** Core timeline container wrapper (tracks/layers/groups, editing commits, persistence, extractable/meta interfaces).
- **Important symbols/config:** Constructors (`new`, `NewAudioVideo`, `new(uri)`); properties `AutoTransition`, `Duration`, `SnappingDistance`, `Layers`, `Tracks`, `Groups`, `IsEmpty`, `EditApisDisabled`; signals for track/layer/group lifecycle, snapping, selection, and `commited`; methods for add/remove/move/commit/load/save/paste/frame conversion; full `IMetaContainer` and `IExtractable` API.
- **Dependencies:** `Gst.Bin`, `ges_timeline_*`, `ges_meta_container_*`, many GES types (`Layer`, `Track`, `TimelineElement`, `Asset`, `Group`), GLib signal callback machinery.
- **Integration role:** Central editing model consumed by `Pipeline`, `Project`, and most clip/effect/source classes.
- **Risks:** Large interop surface (callbacks, ownership, raw pointers) increases runtime failure blast radius; signal name is `commited` (native typo preserved), easy to miss in app code.
- **Study notes:** This is the key coordination class; study commit/freeze/thaw semantics and layer/track signal ordering for reliable editor behavior.

