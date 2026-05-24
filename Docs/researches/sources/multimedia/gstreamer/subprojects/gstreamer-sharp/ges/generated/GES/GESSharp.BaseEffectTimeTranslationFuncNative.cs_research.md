# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/GESSharp.BaseEffectTimeTranslationFuncNative.cs

Source group: `group-025165-91335be1e95d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GES/Asset.cs`
- **Purpose:** Core managed wrapper for `GES.Asset`; also implements `IMetaContainer`, async init (`IAsyncInitable`) and sync init (`IInitable`).
- **Key symbols/config:** Properties (`ExtractableType`, `Id`, `Proxy`, `ProxyTarget`), static request APIs (`Request`, `RequestAsync`, `RequestFinish`, `NeedsReload`), extraction (`Extract`), proxy management, full meta-container API, many virtual/signal bridges (`start_loading`, `extract`, `inform_proxy`, `proxied`, `request_id_update`, `notify-meta`), explicit `class_abi`/`abi_info`.
- **Dependencies & integration:** Heavy P/Invoke into `ges-1.0` plus `gio-2.0-0.dll`; uses `GLib.Marshaller`, `GLib.Object.GetObject`, `GException`, `ExtractableAdapter`, callback wrappers.
- **Risks/study notes:** ABI offset correctness is critical; ownership flags (`GetObject(..., true/false)`) matter; many `IntPtr error` paths must be checked; generated file so manual edits are fragile.

### FILE: `.../AssetAddedHandler.cs`
- **Purpose:** Signal delegate + args type for “asset-added”.
- **Key symbols/config:** `AssetAddedHandler`, `AssetAddedArgs.Asset`.
- **Dependencies & integration:** `GLib.SignalArgs`; consumed by signal events on other GES classes.
- **Risks/study notes:** Thin wrapper; depends on correct signal arg ordering (`Args[0]`).

### FILE: `.../AssetLoadingHandler.cs`
- **Purpose:** Signal delegate + args for asset-loading notifications.
- **Key symbols/config:** `AssetLoadingHandler`, `AssetLoadingArgs.Asset`.
- **Dependencies & integration:** `GLib.SignalArgs`.
- **Risks/study notes:** Same positional-arg fragility as other generated signal args.

### FILE: `.../AssetLoadingReturn.cs`
- **Purpose:** Managed enum mirroring native asset-loading return status.
- **Key symbols/config:** `Error=0`, `Async=1`, `Ok=2`.
- **Dependencies & integration:** Used by `Asset.OnStartLoading` and related vfunc paths.
- **Risks/study notes:** Numeric mapping must stay aligned with native ABI.

### FILE: `.../AssetRemovedHandler.cs`
- **Purpose:** Signal delegate + args for “asset-removed”.
- **Key symbols/config:** `AssetRemovedHandler`, `AssetRemovedArgs.Asset`.
- **Dependencies & integration:** `GLib.SignalArgs`.
- **Risks/study notes:** Positional cast from `Args[0]`.

### FILE: `.../AudioSource.cs`
- **Purpose:** Base managed wrapper for `GES.AudioSource` type hierarchy.
- **Key symbols/config:** Protected constructors, `GType`, `class_abi`/`abi_info`.
- **Dependencies & integration:** Inherits `GES.Source`; initializes through `ObjectManager`.
- **Risks/study notes:** Mostly structural; class/instance ABI declarations must match native layout.

### FILE: `.../AudioTestSource.cs`
- **Purpose:** Wrapper for test-tone audio source.
- **Key symbols/config:** Properties `Freq`, `Volume`; `GType`; ABI descriptors.
- **Dependencies & integration:** Inherits `AudioSource`, P/Invoke to `ges_audio_test_source_*`.
- **Risks/study notes:** Property range/validation delegated to native side; generated wrapper does no guards.

### FILE: `.../AudioTrack.cs`
- **Purpose:** Wrapper for audio timeline track object.
- **Key symbols/config:** Default constructor calling `ges_audio_track_new`, `GType`, ABI descriptors.
- **Dependencies & integration:** Inherits `GES.Track`.
- **Risks/study notes:** Constructor has subclass branch (`CreateNativeObject`) vs direct native constructor path.

### FILE: `.../AudioTransition.cs`
- **Purpose:** Wrapper for audio transition track element.
- **Key symbols/config:** Default constructor via `ges_audio_transition_new`, `GType`, ABI descriptors.
- **Dependencies & integration:** Inherits `GES.Transition`.
- **Risks/study notes:** Thin binding; behavior lives in native GES.

### FILE: `.../AudioUriSource.cs`
- **Purpose:** Audio source backed by URI media.
- **Key symbols/config:** Read-only `Uri` property via generic `GetProperty`, `GType`, ABI includes `uri` field.
- **Dependencies & integration:** Inherits `AudioSource`.
- **Risks/study notes:** URI lifetime/validation handled natively; no setter exposed here.

### FILE: `.../BaseEffect.cs`
- **Purpose:** Base wrapper for clip effects/operations.
- **Key symbols/config:** `IsTimeEffect`, `RegisterTimeProperty`, `GType`.
- **Dependencies & integration:** Inherits `GES.Operation`; used by concrete effects.
- **Risks/study notes:** `RegisterTimeProperty` depends on child property names exactly matching underlying element properties.

### FILE: `.../BaseEffectClip.cs`
- **Purpose:** Base wrapper for operation clips that represent effects.
- **Key symbols/config:** Protected construction, `GType`, ABI stubs.
- **Dependencies & integration:** Inherits `GES.OperationClip`.
- **Risks/study notes:** No behavior in managed layer; extension points likely in subclasses/native.

### FILE: `.../BaseEffectTimeTranslationFunc.cs`
- **Purpose:** Managed delegate signature for time-translation callback.
- **Key symbols/config:** `ulong BaseEffectTimeTranslationFunc(BaseEffect, ulong, IntPtr)`.
- **Dependencies & integration:** Paired with native wrapper/invoker class in `GESSharp.*`.
- **Risks/study notes:** Raw pointer argument (`time_property_values`) requires careful unmanaged interpretation.

### FILE: `.../BaseTransitionClip.cs`
- **Purpose:** Base wrapper for transition clips.
- **Key symbols/config:** Protected constructors, `GType`, ABI metadata.
- **Dependencies & integration:** Inherits `OperationClip`.
- **Risks/study notes:** Pure type exposure; no guardrails in managed side.

### FILE: `.../BaseXmlFormatter.cs`
- **Purpose:** Base XML formatter wrapper with class ABI exposing parser/save hooks.
- **Key symbols/config:** `content_parser`, `save` fields in `class_abi`; `GType`; custom alignment struct.
- **Dependencies & integration:** Inherits `Formatter`; ties into formatter infrastructure.
- **Risks/study notes:** Struct alignment is sensitive; wrong offset breaks virtual dispatch.

### FILE: `.../ChildAddedHandler.cs`
- **Purpose:** Signal args/delegate for container child-add events.
- **Key symbols/config:** `ChildAddedArgs.Element`.
- **Dependencies & integration:** Used by `Container.ChildAdded`.
- **Risks/study notes:** `Args[0]` type cast must match emission signature.

### FILE: `.../ChildPropertyAddedHandler.cs`
- **Purpose:** Signal delegate + args for child property registration events.
- **Key symbols/config:** `PropObject`, raw `IntPtr Prop`.
- **Dependencies & integration:** Property notification workflows.
- **Risks/study notes:** `Prop` is unmanaged pointer; callers must marshal cautiously.

### FILE: `.../ChildPropertyRemovedHandler.cs`
- **Purpose:** Signal delegate + args for child property removal.
- **Key symbols/config:** `PropObject`, `Prop`.
- **Dependencies & integration:** Symmetric with added handler.
- **Risks/study notes:** Raw pointer semantics same as add case.

### FILE: `.../ChildRemovedHandler.cs`
- **Purpose:** Signal delegate + args for child removal.
- **Key symbols/config:** `ChildRemovedArgs.Element`.
- **Dependencies & integration:** Used by container events.
- **Risks/study notes:** Positional arg dependency.

### FILE: `.../ChildrenControlMode.cs`
- **Purpose:** Enum for container child update/notification modes.
- **Key symbols/config:** `Update`, `IgnoreNotifies`, `UpdateOffsets`, `UpdateAllValues`, `Last`.
- **Dependencies & integration:** Read from `Container.children_control_mode`.
- **Risks/study notes:** `Last` sentinel likely non-operational state.

### FILE: `.../Clip.cs`
- **Purpose:** Major wrapper for timeline clips and their track elements/effects.
- **Key symbols/config:** Properties (`DurationLimit`, `Layer`, `SupportedFormats`), track element creation/find APIs, time conversion helpers, top-effect stack management, layer move/split APIs, virtual class ABI for track element creation.
- **Dependencies & integration:** Inherits `Container`; extensive P/Invoke with error propagation via `GException`; uses `Track`, `TrackElement`, `BaseEffect`, `Layer`, `TrackType`.
- **Risks/study notes:** Many APIs have both unchecked and `_full` error-returning variants; list ownership flags differ per method; effect index vs priority can be confused.

### FILE: `.../ClipAddedHandler.cs`
- **Purpose:** Signal delegate + args for layer clip-added events.
- **Key symbols/config:** `ClipAddedArgs.Clip`.
- **Dependencies & integration:** Used by `Layer.ClipAdded`.
- **Risks/study notes:** Straight signal wrapper.

### FILE: `.../ClipAsset.cs`
- **Purpose:** Asset wrapper specialized for clip assets.
- **Key symbols/config:** `SupportedFormats`, `GetFrameTime`, `GetNaturalFramerate`, virtual hook `get_natural_framerate`.
- **Dependencies & integration:** Inherits `Asset`; used to instantiate/describe media clip types.
- **Risks/study notes:** Vfunc override path depends on class ABI offset; framerate numerator/denominator validity must be checked by caller.

### FILE: `.../ClipRemovedHandler.cs`
- **Purpose:** Signal delegate + args for clip-removed.
- **Key symbols/config:** `ClipRemovedArgs.Clip`.
- **Dependencies & integration:** Layer event plumbing.
- **Risks/study notes:** Positional signal arg assumption.

### FILE: `.../CommandLineFormatter.cs`
- **Purpose:** Formatter wrapper for command-line timeline syntax.
- **Key symbols/config:** Static helpers `GetHelp(commands)`, `GetTimelineUri(timeline)`, `GType`.
- **Dependencies & integration:** Inherits `Formatter`; marshals string arrays to native `strv`.
- **Risks/study notes:** Correct `nargs`/array lifetime handling is important (explicit free done here).

### FILE: `.../Constants.cs`
- **Purpose:** Generated constant surface for common GES keys/version numbers.
- **Key symbols/config:** Meta keys (`META_*`), URI prefix (`MULTI_FILE_URI_PREFIX`), layout padding, sentinel values (`FRAME_NUMBER_NONE`, `TIMELINE_ELEMENT_NO_LAYER_PRIORITY`), version tuple.
- **Dependencies & integration:** Used across managed consumers for canonical keys/values.
- **Risks/study notes:** Version constants are compile-time snapshot, not runtime query.

### FILE: `.../Container.cs`
- **Purpose:** Wrapper for timeline-element containers/grouping/edit operations.
- **Key symbols/config:** Structural fields (`Children`, `HeightField`, `ChildrenControlMode`, `InitiatedMove`), signals (`child-added`, `child-removed`), vfunc bridges (`add_child`, `remove_child`, `ungroup`, `edit`), static `Group`, mutators `Add/Remove/Edit/Ungroup`.
- **Dependencies & integration:** Inherits `TimelineElement`; uses `GLib.List`, `EditMode`, `Edge`.
- **Risks/study notes:** Direct field-pointer access assumes ABI stability; `Edit` has obsolete signature; list ownership semantics must be tracked.

### FILE: `.../ControlBindingAddedHandler.cs`
- **Purpose:** Signal delegate + args for control-binding add events.
- **Key symbols/config:** `ControlBindingAddedArgs.ControlBinding`.
- **Dependencies & integration:** Uses `Gst.ControlBinding`.
- **Risks/study notes:** Simple signal type map.

### FILE: `.../ControlBindingRemovedHandler.cs`
- **Purpose:** Signal delegate + args for control-binding removal.
- **Key symbols/config:** `ControlBindingRemovedArgs.ControlBinding`.
- **Dependencies & integration:** `Gst.ControlBinding`.
- **Risks/study notes:** No extra validation in wrapper.

### FILE: `.../CreateElementForGapFunc.cs`
- **Purpose:** Delegate signature to create filler element for timeline gaps.
- **Key symbols/config:** `CreateElementForGapFunc(Track) -> Gst.Element`.
- **Dependencies & integration:** Used via `GESSharp.CreateElementForGapFuncNative` adapter.
- **Risks/study notes:** Returned element ownership/lifetime must match native expectations.

### FILE: `.../CreateTrackElementFunc.cs`
- **Purpose:** Delegate signature for one track element creation per clip/type.
- **Key symbols/config:** `CreateTrackElementFunc(Clip, TrackType) -> TrackElement`.
- **Dependencies & integration:** Bridged by `GESSharp.CreateTrackElementFuncNative`.
- **Risks/study notes:** Caller must return compatible element type for requested track type.

### FILE: `.../CreateTrackElementsFunc.cs`
- **Purpose:** Delegate signature for creating multiple track elements.
- **Key symbols/config:** Returns `TrackElement[]`.
- **Dependencies & integration:** Bridged via list marshalling wrapper.
- **Risks/study notes:** Array-to-`GLib.List` conversion implies ownership and null-handling concerns.

### FILE: `.../DeepNotifyHandler.cs`
- **Purpose:** Delegate + args for deep property notification.
- **Key symbols/config:** `PropObject`, raw `Prop` pointer.
- **Dependencies & integration:** Signal pathways involving nested object props.
- **Risks/study notes:** Raw `GParamSpec*` pointer exposed as `IntPtr`.

### FILE: `.../DiscoveredHandler.cs`
- **Purpose:** Signal delegate + args for discoverer completion.
- **Key symbols/config:** `DiscovererInfo Info`, raw `Error` pointer.
- **Dependencies & integration:** Used by `DiscovererManager.Discovered`.
- **Risks/study notes:** Error is unmanaged pointer, not wrapped `GException`.

### FILE: `.../DiscovererManager.cs`
- **Purpose:** Wrapper managing media discovery/caching and related signals.
- **Key symbols/config:** Properties `Timeout`, `UseCache`; signals `discovered`, `source-setup`, `load-serialized-info`; singleton `Default`.
- **Dependencies & integration:** Uses `Gst.PbUtils.DiscovererInfo`, `Gst.Element`, virtual signal chaining with `g_signal_chain_from_overridden`.
- **Risks/study notes:** Signal override behavior mixes chain-based and callback-based paths; incorrect handling of `DiscovererInfo` ownership can leak or double-free.

### FILE: `.../Edge.cs`
- **Purpose:** Enum for edit edge selection with GType registration.
- **Key symbols/config:** Aliases (`EdgeStart`/`Start`, etc.), `EdgeGType`.
- **Dependencies & integration:** Used in container/clip editing APIs.
- **Risks/study notes:** Alias duplicates are convenient but can obscure logs/debug output.

### FILE: `.../EditMode.cs`
- **Purpose:** Enum for timeline edit behavior modes.
- **Key symbols/config:** `Normal`, `Ripple`, `Roll`, `Trim`, `Slide` (+ prefixed aliases), `EditModeGType`.
- **Dependencies & integration:** Used by edit methods on container/clip-like types.
- **Risks/study notes:** Mode semantics are native-driven; wrapper provides no constraints.

### FILE: `.../Effect.cs`
- **Purpose:** Concrete effect wrapper built from bin description.
- **Key symbols/config:** Constructor `Effect(string bin_description)`, read-only `BinDescription`, static `RegisterRateProperty`.
- **Dependencies & integration:** Inherits `BaseEffect`; registers time/rate properties for elements.
- **Risks/study notes:** Bin description strings are opaque and error-prone; runtime failures occur in native parsing.

### FILE: `.../EffectAsset.cs`
- **Purpose:** Asset type wrapper for effect track elements.
- **Key symbols/config:** `GType`; constructors only.
- **Dependencies & integration:** Inherits `TrackElementAsset`.
- **Risks/study notes:** Minimal managed API; behavior mostly through base asset/track-element systems.

### FILE: `.../EffectClip.cs`
- **Purpose:** Clip wrapper that applies audio/video bin effects at clip level.
- **Key symbols/config:** Constructor with `video_bin_description` + `audio_bin_description`; properties exposing both descriptions.
- **Dependencies & integration:** Inherits `BaseEffectClip`; integrates into clip/layer timeline flows.
- **Risks/study notes:** Dual-bin descriptions must be valid GStreamer bin syntax; wrapper does no pre-validation.

### FILE: `.../Error.cs`
- **Purpose:** Enum for GES error codes.
- **Key symbols/config:** Includes asset, formatter, frame number/time, overlap, and invalid effect bin errors.
- **Dependencies & integration:** Matches `ges_error_quark` domain and thrown `GException` payloads.
- **Risks/study notes:** Numeric stability with native enum is required.

### FILE: `.../ErrorLoadingAssetHandler.cs`
- **Purpose:** Signal args for asset-load failures.
- **Key symbols/config:** Raw `Error` pointer, failed `Id`, `ExtractableType`.
- **Dependencies & integration:** Used where asset loading signals are emitted.
- **Risks/study notes:** Error pointer must be wrapped/decoded by consumer.

### FILE: `.../ErrorLoadingHandler.cs`
- **Purpose:** Signal args for timeline load failures.
- **Key symbols/config:** `Timeline`, raw `Error`.
- **Dependencies & integration:** Formatter/timeline loading signal paths.
- **Risks/study notes:** Same raw-pointer error handling caveat.

### FILE: `.../ExtractableAdapter.cs`
- **Purpose:** GInterface adapter implementing managed/native bridge for `IExtractable`.
- **Key symbols/config:** Internal interface struct with function pointers (`SetAsset`, `GetId`), `Initialize` hook, `GetObject` adapter factory, native calls for asset/id/setter.
- **Dependencies & integration:** Uses `GLib.GInterfaceAdapter`, `IExtractableImplementor`, `GLib.GType.Register`.
- **Risks/study notes:** Interface offset math (`class_offset`) is brittle; callbacks allocate/free strings; wrong implementor type throws at runtime.

### FILE: `.../ExtractableCheckId.cs`
- **Purpose:** Delegate for ID normalization/validation callback.
- **Key symbols/config:** `ExtractableCheckId(GLib.GType type, string id)`.
- **Dependencies & integration:** Wrapped by `GESSharp.ExtractableCheckIdNative`.
- **Risks/study notes:** Contract likely allows returning adjusted IDs; unmanaged error channel exists in native wrapper side.

### FILE: `.../FillTrackElementFunc.cs`
- **Purpose:** Delegate for populating/configuring a track element with NLE object.
- **Key symbols/config:** `FillTrackElementFunc(Clip, TrackElement, Gst.Element) -> bool`.
- **Dependencies & integration:** Bridged by `GESSharp.FillTrackElementFuncNative`.
- **Risks/study notes:** Return `false` signaling must be handled by native caller; no managed exception propagation by default in wrapper.

### FILE: `.../Formatter.cs`
- **Purpose:** Base formatter wrapper for loading/saving timelines to URIs; also extractable.
- **Key symbols/config:** Static registration (`RegisterMetas`), capability checks (`CanLoadUri`, `CanSaveUri`), default formatter asset, obsolete instance load/save methods, class ABI with formatter vfunc slots/metadata fields.
- **Dependencies & integration:** Inherits `InitiallyUnowned`; uses `Timeline`, `Asset`, `Gst.Rank`, extractable APIs.
- **Risks/study notes:** Several APIs marked `[Obsolete]`; URI-based methods can throw `GException`; class ABI includes alignment-sensitive fields (`double version`, enum rank).

### FILE: `.../FormatterCanLoadURIMethod.cs`
- **Purpose:** Delegate signature for formatter class method: can-load check.
- **Key symbols/config:** `(Formatter dummy_instance, string uri) -> bool`.
- **Dependencies & integration:** Used with native wrapper for callback marshalling.
- **Risks/study notes:** “dummy_instance” indicates class-style dispatch, easy to misuse as instance state.

### FILE: `.../FormatterLoadFromURIMethod.cs`
- **Purpose:** Delegate signature for custom load implementation.
- **Key symbols/config:** `(Formatter, Timeline, string uri) -> bool`.
- **Dependencies & integration:** Wrapped by `FormatterLoadFromURIMethodNative`.
- **Risks/study notes:** Must obey native error conventions even though delegate returns bool.

### FILE: `.../FormatterSaveToURIMethod.cs`
- **Purpose:** Delegate signature for custom save implementation.
- **Key symbols/config:** `(Formatter, Timeline, string uri, bool overwrite) -> bool`.
- **Dependencies & integration:** Bridged to native function pointer.
- **Risks/study notes:** Overwrite semantics entirely native; wrapper adds no safeguards.

### FILE: `.../FrameCompositionMeta.cs`
- **Purpose:** Managed struct mapping `GESFrameCompositionMeta`.
- **Key symbols/config:** Fields (`Alpha`, position/size, `Zorder`, `Operator`), `New(IntPtr)`, equality/hash helpers, `Zero`.
- **Dependencies & integration:** Used with `Global.BufferAddFrameCompositionMeta`.
- **Risks/study notes:** Value-type copying of metadata can hide mutability/lifetime assumptions from native buffers.

### FILE: `.../GESSharp.BaseEffectTimeTranslationFuncNative.cs`
- **Purpose:** Native delegate + invoker/wrapper for `BaseEffectTimeTranslationFunc`.
- **Key symbols/config:** `BaseEffectTimeTranslationFuncNative`, invoker finalizer with `DestroyNotify`, wrapper `PersistUntilCalled()` with `GCHandle`.
- **Dependencies & integration:** Bridges managed delegate to unmanaged callback ABI.
- **Risks/study notes:** Lifetime management is manual; forgetting to persist can cause callback target collection.

### FILE: `.../GESSharp.CreateElementForGapFuncNative.cs`
- **Purpose:** Bridge for gap-element creation callback.
- **Key symbols/config:** Native delegate `IntPtr CreateElementForGapFuncNative(IntPtr track)` + managed wrapper/invoker.
- **Dependencies & integration:** Converts `Track` <-> `Gst.Element`.
- **Risks/study notes:** Returned element handle ownership is implicit; misuse can leak or crash.

### FILE: `.../GESSharp.CreateTrackElementFuncNative.cs`
- **Purpose:** Bridge for single track-element creation callback.
- **Key symbols/config:** Native delegate with `(IntPtr clip, int type)`; wrapper casts `TrackType`.
- **Dependencies & integration:** Used by clip class vfunc/custom creation hooks.
- **Risks/study notes:** Enum value mismatch or invalid returned handle can break native pipeline composition.

### FILE: `.../GESSharp.CreateTrackElementsFuncNative.cs`
- **Purpose:** Bridge for multi-element creation callback.
- **Key symbols/config:** Marshals `TrackElement[]` to/from `GLib.List`.
- **Dependencies & integration:** Used where clip exposes multi-element creation hooks.
- **Risks/study notes:** List ownership flags (`false, true`) are subtle and worth re-checking during debugging.

### FILE: `.../GESSharp.ExtractableCheckIdNative.cs`
- **Purpose:** Bridge for extractable ID check callback with error out-param on native side.
- **Key symbols/config:** Native delegate `(type, id, out error) -> IntPtr`; managed wrapper returns managed string.
- **Dependencies & integration:** Connects `ExtractableCheckId` delegates to GES interface callbacks.
- **Risks/study notes:** Wrapper ignores non-zero `error` in invoker path; study expected error usage from native docs/code.

### FILE: `.../GESSharp.FillTrackElementFuncNative.cs`
- **Purpose:** Bridge for filling track element callback.
- **Key symbols/config:** Native delegate returning `bool`; managed wrapper catches exceptions and returns `false`.
- **Dependencies & integration:** Connects clip/track element construction customization hooks.
- **Risks/study notes:** Exception-to-`false` behavior can mask root causes unless logs are monitored.

### FILE: `.../GESSharp.FormatterCanLoadURIMethodNative.cs`
- **Purpose:** Bridge for formatter can-load URI method.
- **Key symbols/config:** Native delegate includes `out IntPtr error`; wrapper converts uri string and result.
- **Dependencies & integration:** Used by formatter class method callback hooks.
- **Risks/study notes:** Managed callback exceptions are swallowed into `false` in wrapper path.

### FILE: `.../GESSharp.FormatterLoadFromURIMethodNative.cs`
- **Purpose:** Bridge for formatter load callback.
- **Key symbols/config:** Native delegate with formatter/timeline/uri + error out.
- **Dependencies & integration:** Ties managed load delegate into native formatter vfunc mechanism.
- **Risks/study notes:** Same exception-to-false behavior; error pointer output not explicitly populated by managed code.

### FILE: `.../GESSharp.FormatterSaveToURIMethodNative.cs`
- **Purpose:** Bridge for formatter save callback.
- **Key symbols/config:** Native signature adds `overwrite` flag.
- **Dependencies & integration:** Works with formatter save vfunc hooks.
- **Risks/study notes:** Silent `false` on managed exception; callers need diagnostics elsewhere.

### FILE: `.../GESSharp.MetaForeachFuncNative.cs`
- **Purpose:** Bridge for meta iteration callback.
- **Key symbols/config:** Native callback `(container,key,value,user_data)`; wrapper maps to `IMetaContainer`, `string`, `GLib.Value`.
- **Dependencies & integration:** Used by `IMetaContainer.Foreach` implementations.
- **Risks/study notes:** `GLib.Value` marshalling per callback can be heavy; exception handling logs only.

### FILE: `.../Global.cs`
- **Purpose:** Static facade for global GES functions/utilities.
- **Key symbols/config:** Init/deinit/version/is-initialized, formatter lookup, asset listing, names for enums, metadata helpers, relocation URI management, frame composition meta helper, hashing/equality helpers.
- **Dependencies & integration:** Central entry points into `ges-1.0`; touches `Gst.Buffer`, `Gst.Caps`, `Gst.Sample`, `Asset`, `TrackType`.
- **Risks/study notes:** Some APIs obsolete (`PlaySinkConvertFrame`); initialization ordering (`Init` before usage) remains caller responsibility.

### FILE: `.../Group.cs`
- **Purpose:** Concrete container grouping object.
- **Key symbols/config:** Constructor `ges_group_new`, property shadows (`Duration`, `InPoint`, `MaxDuration`, `Priority`, `Start`), `GType`.
- **Dependencies & integration:** Inherits `Container`; used for grouped timeline edits.
- **Risks/study notes:** `new` property shadowing can confuse base-vs-derived property access.

### FILE: `.../GroupAddedHandler.cs`
- **Purpose:** Signal delegate + args for group-added events.
- **Key symbols/config:** `GroupAddedArgs.Group`.
- **Dependencies & integration:** Used where timeline/project emits group additions.
- **Risks/study notes:** Standard generated signal pattern.

### FILE: `.../IExtractable.cs`
- **Purpose:** Managed interface contract for extractable objects + implementor interface for custom managed implementations.
- **Key symbols/config:** `Asset`, `Id`, `SetAsset`; implementor exposes settable `Asset`.
- **Dependencies & integration:** Bound to `ExtractableAdapter` via `[GLib.GInterface]`.
- **Risks/study notes:** Implementor must be `GLib.Object`; adapter enforces this at runtime.

### FILE: `.../IMetaContainer.cs`
- **Purpose:** Managed interface for metadata container capabilities.
- **Key symbols/config:** Full meta CRUD API + typed getters/setters + `NotifyMeta` event.
- **Dependencies & integration:** Bound by `[GLib.GInterface(typeof(MetaContainerAdapter))]`; implemented by classes like `Asset` and `Layer`.
- **Risks/study notes:** Large API surface with many typed paths; consistency of key names/types is caller responsibility.

### FILE: `.../ImageSource.cs`
- **Purpose:** Obsolete wrapper for image-based video source.
- **Key symbols/config:** `[Obsolete]`, read-only `Uri`, `GType`, ABI includes `uri`.
- **Dependencies & integration:** Inherits `VideoSource`.
- **Risks/study notes:** Deprecated status suggests migration to newer source type.

### FILE: `.../Layer.cs`
- **Purpose:** Wrapper for timeline layer management with clip operations and metadata.
- **Key symbols/config:** Properties (`AutoTransition`, obsolete `Priority`, `Timeline`), clip signals (`clip-added/removed`), class vfunc hooks (`object_added/removed`), clip add/remove/query APIs, active-for-track control, extractable/meta-container APIs, ABI fields (`min_nle_priority`, `max_nle_priority`).
- **Dependencies & integration:** Inherits `InitiallyUnowned`; integrates `Clip`, `Track`, `Timeline`, `Asset`; duplicates large `IMetaContainer` and `IExtractable` bindings.
- **Risks/study notes:** Mix of legacy and current APIs; extensive generated meta duplication increases maintenance/debug noise; ownership of returned clip lists needs attention.

### FILE: `.../LayerAddedHandler.cs`
- **Purpose:** Signal delegate + args for layer-added events.
- **Key symbols/config:** `LayerAddedArgs.Layer`.
- **Dependencies & integration:** Used by timeline/project-level signals.
- **Risks/study notes:** Minimal wrapper.

### FILE: `.../LayerRemovedHandler.cs`
- **Purpose:** Signal delegate + args for layer removal events.
- **Key symbols/config:** `LayerRemovedArgs.Layer`.
- **Dependencies & integration:** Timeline/project signal plumbing.
- **Risks/study notes:** Same positional arg assumptions.

### FILE: `.../LoadSerializedInfoHandler.cs`
- **Purpose:** Signal delegate + args for serialized discoverer info load request.
- **Key symbols/config:** `LoadSerializedInfoArgs.Uri`.
- **Dependencies & integration:** Used by `DiscovererManager.LoadSerializedInfo`.
- **Risks/study notes:** Handler returns value via virtual override mechanism in manager, not via args object.

### FILE: `.../LoadedHandler.cs`
- **Purpose:** Signal delegate + args for timeline loaded event.
- **Key symbols/config:** `LoadedArgs.Timeline`.
- **Dependencies & integration:** Formatter/timeline lifecycle events.
- **Risks/study notes:** Straight signal wrapper.

### FILE: `.../LoadingHandler.cs`
- **Purpose:** Signal delegate + args for timeline loading-in-progress event.
- **Key symbols/config:** `LoadingArgs.Timeline`.
- **Dependencies & integration:** Complements `LoadedHandler`/error-loading signals.
- **Risks/study notes:** No extra metadata beyond timeline reference.

