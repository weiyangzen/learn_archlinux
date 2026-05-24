# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/StructureFilterMapIdStrFunc.cs

Source group: `group-025180-8975b4ef18c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/.../Gst/Plugin.cs`
- **Purpose:** Managed wrapper for `GstPlugin` lifecycle, metadata, loading, static registration, and dependency/status reporting.
- **Important symbols/config:** `LoadByName`, `LoadFile` (throws `GLib.GException`), `RegisterStatic*`, `AddDependency*`, `CacheData`, metadata getters (`Description`, `Version`, etc.), `IsLoaded`, `Load`.
- **Dependencies/integration:** Heavy P/Invoke to `gstreamer-1.0-0.dll`; uses `GLib.Marshaller`, `GstSharp.*Wrapper` delegates, `Gst.Structure`; consumed by `Registry` and feature APIs.
- **Risks/study notes:** Ownership transfer is subtle (`Owned=false` before native calls). Static registration callbacks rely on wrapper lifetimes. Generated ABI placeholders imply version-coupling risk.

### `sources/.../Gst/PluginAPIFlags.cs`
- **Purpose:** Flags enum for plugin API exposure semantics.
- **Important symbols/config:** `PluginAPIFlags.Members`; `PluginAPIFlagsGType` resolving `gst_plugin_api_flags_get_type`.
- **Dependencies/integration:** GLib GType registration for enum interop.
- **Risks/study notes:** Minimal surface; correctness depends on native enum stability.

### `sources/.../Gst/PluginAddedHandler.cs`
- **Purpose:** Signal delegate/args for registry “plugin-added”.
- **Important symbols/config:** `PluginAddedHandler`, `PluginAddedArgs.Plugin => Args[0]`.
- **Dependencies/integration:** Used by `Registry.PluginAdded` event plumbing.
- **Risks/study notes:** Assumes `Args[0]` type fidelity from signal marshalling.

### `sources/.../Gst/PluginDependencyFlags.cs`
- **Purpose:** Flags controlling plugin dependency scanning behavior.
- **Important symbols/config:** `Recurse`, `PathsAreDefaultOnly`, `FileNameIsSuffix/Prefix`, `PathsAreRelativeToExe`.
- **Dependencies/integration:** Passed by `Plugin.AddDependency*`.
- **Risks/study notes:** Flag combinations affect plugin discovery breadth and path semantics.

### `sources/.../Gst/PluginDesc.cs`
- **Purpose:** Managed struct mirror of native plugin descriptor metadata.
- **Important symbols/config:** version/name/license fields, `_plugin_init` native delegate bridge, `New(IntPtr)`, equality/hash.
- **Dependencies/integration:** Uses `GstSharp.PluginInitFuncWrapper`; likely used when defining static plugins.
- **Risks/study notes:** `Equals/GetHashCode` call `.Equals` on nullable refs and delegate; potential `NullReferenceException`.

### `sources/.../Gst/PluginError.cs`
- **Purpose:** Enum for plugin loading/validation error classes.
- **Important symbols/config:** `Module`, `Dependencies`, `NameMismatch`.
- **Dependencies/integration:** GType-backed error domain mapping.
- **Risks/study notes:** Low complexity; used for error categorization only.

### `sources/.../Gst/PluginFeature.cs`
- **Purpose:** Wrapper for `GstPluginFeature` introspection, ranking, version checks, lazy loading.
- **Important symbols/config:** `ListCopy/Free/Debug`, `RankCompareFunc`, `CheckVersion`, `Plugin`, `PluginName`, `Rank`, `Load`.
- **Dependencies/integration:** Interacts with `Registry` feature lists/filters and plugin resolution.
- **Risks/study notes:** List ownership/marshalling is easy to misuse; rank mutation can alter element selection behavior.

### `sources/.../Gst/PluginFeatureFilter.cs`
- **Purpose:** Managed predicate delegate for feature filtering.
- **Important symbols/config:** `delegate bool PluginFeatureFilter(Gst.PluginFeature feature)`.
- **Dependencies/integration:** Used by `Registry.FeatureFilter`.
- **Risks/study notes:** Callback exceptions/lifetime are bridged via wrapper code elsewhere.

### `sources/.../Gst/PluginFilter.cs`
- **Purpose:** Managed predicate delegate for plugin filtering.
- **Important symbols/config:** `delegate bool PluginFilter(Gst.Plugin plugin)`.
- **Dependencies/integration:** Used by `Registry.PluginFilter`.
- **Risks/study notes:** Same callback lifetime/error caveats as other delegate bridges.

### `sources/.../Gst/PluginFlags.cs`
- **Purpose:** Plugin state flags.
- **Important symbols/config:** `Cached`, `Blacklisted`.
- **Dependencies/integration:** GType enum for native flag interop.
- **Risks/study notes:** Values are bit flags; callers should avoid treating as mutually exclusive.

### `sources/.../Gst/PluginInitFullFunc.cs`
- **Purpose:** Delegate signature for full static plugin init callback.
- **Important symbols/config:** `bool PluginInitFullFunc(Gst.Plugin plugin)`.
- **Dependencies/integration:** Used by `Plugin.RegisterStaticFull`.
- **Risks/study notes:** Callback must obey native expectations and thread safety.

### `sources/.../Gst/PluginInitFunc.cs`
- **Purpose:** Delegate signature for standard static plugin init.
- **Important symbols/config:** `bool PluginInitFunc(Gst.Plugin plugin)`.
- **Dependencies/integration:** Used by `Plugin.RegisterStatic`.
- **Risks/study notes:** Same lifetime/interop caveats as full init callback.

### `sources/.../Gst/Poll.cs`
- **Purpose:** Opaque wrapper around GStreamer poll abstraction for fd monitoring/control.
- **Important symbols/config:** fd add/remove/control methods, `Wait`, `SetControllable`, `Flushing`, control pipe read/write helpers.
- **Dependencies/integration:** Uses `Gst.PollFD` struct marshalling and `GLib.PollFD`; low-level IO integration for elements/tasks.
- **Risks/study notes:** Pass-by-value struct marshalling may hide state changes; fd lifecycle and threading correctness are caller-critical.

### `sources/.../Gst/PollFD.cs`
- **Purpose:** Struct mirror for polled file descriptor state.
- **Important symbols/config:** `Fd`, private `idx`, `Init()`.
- **Dependencies/integration:** Used by `Poll` methods.
- **Risks/study notes:** Private native-managed field (`idx`) means manual struct construction is unsafe without `Init()`.

### `sources/.../Gst/PresetAdapter.cs`
- **Purpose:** GInterface adapter implementing `IPreset` bridge between managed implementors and native `GstPreset`.
- **Important symbols/config:** callback delegates (`GetPresetNames`, `LoadPreset`, `SetMeta`, etc.), `Initialize` interface vtable patching, static helpers (`AppDir`, `SetAppDir`), instance preset operations.
- **Dependencies/integration:** Depends on `GLib.GInterfaceAdapter`, `IPresetImplementor`, and native `gst_preset_*`.
- **Risks/study notes:** Delegate/vtable wiring is fragile across ABI changes. Implementor must be `GLib.Object`. Exception paths escalate via `GLib.ExceptionManager`.

### `sources/.../Gst/ProgressType.cs`
- **Purpose:** Enum for progress event states.
- **Important symbols/config:** `Start`, `Continue`, `Complete`, `Canceled`, `Error`.
- **Dependencies/integration:** Used in progress message/query payloads.
- **Risks/study notes:** Straight mapping; semantics come from upstream GStreamer message contracts.

### `sources/.../Gst/Promise.cs`
- **Purpose:** Managed wrapper for `GstPromise` async synchronization primitive.
- **Important symbols/config:** `Wait`, `Reply`, `Interrupt`, `Expire`, `RetrieveReply`, constructors with optional change callback.
- **Dependencies/integration:** Inherits `MiniObject`; uses callback wrapper/GCHandle for change notifications.
- **Risks/study notes:** Ownership toggling (`Ref/Unref`) is critical. Callback GCHandle lifetime tied to native destroy notify path.

### `sources/.../Gst/PromiseChangeFunc.cs`
- **Purpose:** Delegate for promise state-change callback.
- **Important symbols/config:** `void PromiseChangeFunc(Gst.Promise promise)`.
- **Dependencies/integration:** Used by `Promise` callback constructor.
- **Risks/study notes:** Runs from native side; must be thread-safe and non-blocking.

### `sources/.../Gst/PromiseResult.cs`
- **Purpose:** Enum for promise terminal/pending state.
- **Important symbols/config:** `Pending`, `Interrupted`, `Replied`, `Expired`.
- **Dependencies/integration:** Returned by `Promise.Wait()`.
- **Risks/study notes:** Callers must branch correctly for interruption vs expiry.

### `sources/.../Gst/ProtectionMeta.cs`
- **Purpose:** Struct mirror for DRM/protection metadata attached to buffers.
- **Important symbols/config:** `Meta`, `Info` (`Gst.Structure` via `_info` ptr), equality/hash helpers.
- **Dependencies/integration:** Works with buffer metadata pipeline paths.
- **Risks/study notes:** `Info.Equals` in equality can throw on null; pointer-backed fields require careful lifetime handling.

### `sources/.../Gst/ProviderHiddenHandler.cs`
- **Purpose:** Signal delegate/args for “provider hidden” style events.
- **Important symbols/config:** `ProviderHiddenArgs.Object` from `Args[0]`.
- **Dependencies/integration:** Event plumbing in provider-related classes.
- **Risks/study notes:** Uses property name `Object`, which can be semantically ambiguous in C# code.

### `sources/.../Gst/ProviderUnhiddenHandler.cs`
- **Purpose:** Signal delegate/args for provider unhidden events.
- **Important symbols/config:** `ProviderUnhiddenArgs.Object`.
- **Dependencies/integration:** Complement to hidden-handler signals.
- **Risks/study notes:** Same `Args` index/type assumptions as other signal arg wrappers.

### `sources/.../Gst/ProxyPad.cs`
- **Purpose:** Wrapper for `GstProxyPad` default forwarding helpers and internal link access.
- **Important symbols/config:** static defaults (`ChainDefault`, `ChainListDefault`, `GetrangeDefault`, `IterateInternalLinksDefault`), `Internal` property.
- **Dependencies/integration:** Extends `Pad`; used in elements with proxied pad behavior (e.g., bins/ghosting internals).
- **Risks/study notes:** Explicit `Owned=false` on buffers/lists indicates transfer nuance; misuse can double-free or leak.

### `sources/.../Gst/QOSType.cs`
- **Purpose:** Enum for QoS event direction/type.
- **Important symbols/config:** `Overflow`, `Underflow`, `Throttle`.
- **Dependencies/integration:** Used in QoS messages/events.
- **Risks/study notes:** Simple mapping; meaning depends on scheduler/element implementation.

### `sources/.../Gst/Query.cs`
- **Purpose:** Large wrapper for `GstQuery` creation, parse/set APIs for many query types.
- **Important symbols/config:** `Type` field via ABI offset, constructors for specific query kinds, parse/set methods for allocation/buffering/caps/context/latency/uri/etc., writability helpers, `Take`.
- **Dependencies/integration:** Core control-plane type exchanged between pads/elements; depends on many Gst types (`Caps`, `Structure`, `Allocator`, `BufferPool`, `Context`).
- **Risks/study notes:** Most error-prone interop unit: heavy pointer marshalling, ownership toggles, many overloads. Some APIs obsolete; callers should prefer newer `id_str` and non-obsolete forms where available.

### `sources/.../Gst/QueryType.cs`
- **Purpose:** Numeric enum of registered query types.
- **Important symbols/config:** values for `Position`, `Duration`, `Allocation`, `Context`, etc.
- **Dependencies/integration:** Drives `Query.Type` dispatch and factory constructors.
- **Risks/study notes:** Non-trivial numeric constants must match native ABI exactly.

### `sources/.../Gst/QueryTypeFlags.cs`
- **Purpose:** Direction/serialization flags for query types.
- **Important symbols/config:** `Upstream`, `Downstream`, `Serialized`.
- **Dependencies/integration:** Used in query capability checks/registration logic.
- **Risks/study notes:** Bitmask semantics; combinability matters.

### `sources/.../Gst/Rank.cs`
- **Purpose:** Ranking priorities for plugin features.
- **Important symbols/config:** `None`, `Marginal`, `Secondary`, `Primary`.
- **Dependencies/integration:** Used with `PluginFeature.Rank`.
- **Risks/study notes:** Rank influences auto-plugging behavior globally.

### `sources/.../Gst/ReferenceTimestampMeta.cs`
- **Purpose:** Struct for reference timestamp metadata.
- **Important symbols/config:** `Reference` caps, `Timestamp`, `Duration`, optional `Info`.
- **Dependencies/integration:** Attached to buffers for timeline/reference synchronization.
- **Risks/study notes:** Pointer-backed fields and equality null-handling concerns similar to other meta structs.

### `sources/.../Gst/Registry.cs`
- **Purpose:** Wrapper for global plugin/feature registry with signals and lookup/filter APIs.
- **Important symbols/config:** events `PluginAdded`, `FeatureAdded`; singleton `Get`; scan/update/add/remove/find/filter/list methods; fork scanning controls.
- **Dependencies/integration:** Central integration point for plugin discovery and feature resolution.
- **Risks/study notes:** Signal override machinery is complex (vfunc chaining). Filter callbacks/lists involve ownership transfer and GC lifetime considerations.

### `sources/.../Gst/ResourceError.cs`
- **Purpose:** Enum for resource-layer errors (I/O, authorization, space, etc.).
- **Important symbols/config:** broad set from `Failed` to `NotAuthorized`.
- **Dependencies/integration:** Error domain mapping in messages and exceptions.
- **Risks/study notes:** `NumErrors` sentinel should not be treated as real error case.

### `sources/.../Gst/Sample.cs`
- **Purpose:** Wrapper for media sample bundle (`Buffer`, `Caps`, `Segment`, optional info structure).
- **Important symbols/config:** getters/setters, `IsWritable`, `MakeWritable`, constructor `gst_sample_new`.
- **Dependencies/integration:** Common in app sinks/sources and metadata transfer.
- **Risks/study notes:** Writable-copy semantics matter before mutation; `SetInfo` marks `info.Owned=false` (transfer nuance).

### `sources/.../Gst/SchedulingFlags.cs`
- **Purpose:** Flags describing scheduling constraints/capabilities.
- **Important symbols/config:** `Seekable`, `Sequential`, `BandwidthLimited`.
- **Dependencies/integration:** Queried/set through scheduling queries.
- **Risks/study notes:** Bitmask semantics influence pipeline negotiation and pull/push mode decisions.

### `sources/.../Gst/SearchMode.cs`
- **Purpose:** Enum for search direction semantics.
- **Important symbols/config:** `Exact`, `Before`, `After`.
- **Dependencies/integration:** Used by APIs requiring timestamp/index search behavior.
- **Risks/study notes:** Minimal wrapper; caller logic defines behavior impact.

### `sources/.../Gst/SeekFlags.cs`
- **Purpose:** Flags controlling seek behavior and trick modes.
- **Important symbols/config:** `Flush`, `Accurate`, `KeyUnit`, `Segment`, trickmode flags; aliases (`Skip` == `Trickmode`).
- **Dependencies/integration:** Used by segment seek APIs and events.
- **Risks/study notes:** Alias values can confuse equality/logging; combine flags intentionally.

### `sources/.../Gst/SeekType.cs`
- **Purpose:** Enum for seek endpoint interpretation.
- **Important symbols/config:** `None`, `Set`, `End`.
- **Dependencies/integration:** Used by `Segment.DoSeek` and seek events.
- **Risks/study notes:** Straight mapping; correctness depends on format/range consistency.

### `sources/.../Gst/Segment.cs`
- **Purpose:** Rich struct wrapper for playback segment math and conversions.
- **Important symbols/config:** fields (`Rate`, `Start`, `Stop`, `Time`, etc.), methods for seek/clip/time conversions, `Init`, `New`.
- **Dependencies/integration:** Core timing primitive across pads/events/queries/samples.
- **Risks/study notes:** Struct is copied/marshalled by value in every call; callers may miss mutation semantics. Equality/hash may NRE only if boxed refs existed (mostly value fields here).

### `sources/.../Gst/SegmentFlags.cs`
- **Purpose:** Segment state/behavior flags.
- **Important symbols/config:** `Reset`, `Segment`, trickmode-related bits; alias `Skip == Trickmode`.
- **Dependencies/integration:** Stored in `Segment.Flags`.
- **Risks/study notes:** Alias duplication requires careful interpretation in logs/debug output.

### `sources/.../Gst/SerializeFlags.cs`
- **Purpose:** Flags for structure serialization strictness/compat mode.
- **Important symbols/config:** `BackwardCompat`, `Strict`.
- **Dependencies/integration:** Used by `Structure.SerializeFull`.
- **Risks/study notes:** Strict mode may reject legacy/non-canonical values.

### `sources/.../Gst/SharedTaskPool.cs`
- **Purpose:** Wrapper for shared thread pool implementation (`GstTaskPool` subclass).
- **Important symbols/config:** constructor `gst_shared_task_pool_new`, `MaxThreads` property.
- **Dependencies/integration:** Used for task scheduling in threaded pipeline components.
- **Risks/study notes:** Thread-limit tuning impacts latency/throughput; ABI reserved fields show future-expansion sensitivity.

### `sources/.../Gst/StackTraceFlags.cs`
- **Purpose:** Flags controlling stack trace verbosity.
- **Important symbols/config:** `None`, `Full`.
- **Dependencies/integration:** Used where GStreamer exposes stack-trace formatting/collection options.
- **Risks/study notes:** Small enum; behavior defined by upstream diagnostics APIs.

### `sources/.../Gst/State.cs`
- **Purpose:** Pipeline/element runtime states.
- **Important symbols/config:** `Null`, `Ready`, `Paused`, `Playing`, plus `VoidPending`.
- **Dependencies/integration:** Central to state machine APIs/messages.
- **Risks/study notes:** `VoidPending` is transitional sentinel, not steady running state.

### `sources/.../Gst/StateChange.cs`
- **Purpose:** Encoded state transition enum.
- **Important symbols/config:** pairs like `NullToReady`, `PausedToPlaying`, etc.
- **Dependencies/integration:** Used in state-change notifications and internal transitions.
- **Risks/study notes:** Numeric encoding is non-linear; avoid arithmetic assumptions.

### `sources/.../Gst/StateChangeReturn.cs`
- **Purpose:** Result codes from state transitions.
- **Important symbols/config:** `Failure`, `Success`, `Async`, `NoPreroll`.
- **Dependencies/integration:** Consumed by element/pipeline state-change callers.
- **Risks/study notes:** `Async` requires follow-up wait/message handling.

### `sources/.../Gst/StaticCaps.cs`
- **Purpose:** Struct for compile-time/static caps descriptors and lazy conversion.
- **Important symbols/config:** `Caps` pointer, `String`, `Get()`, `Cleanup()`.
- **Dependencies/integration:** Used in pad template/static capability declarations.
- **Risks/study notes:** Cleanup/get mutate struct via native call; value-type copying can lead to stale clones.

### `sources/.../Gst/StaticPadTemplate.cs`
- **Purpose:** Struct wrapper for static pad template definitions.
- **Important symbols/config:** `NameTemplate`, `Direction`, `Presence`, `StaticCaps`, methods `Get()`, `Caps`.
- **Dependencies/integration:** Bridges static declarations into runtime `PadTemplate`.
- **Risks/study notes:** Value-type marshalling and internal pointers require avoiding accidental copies during mutation.

### `sources/.../Gst/Stream.cs`
- **Purpose:** Wrapper for `GstStream` metadata object.
- **Important symbols/config:** constructor with `stream_id/caps/type/flags`; properties `Caps`, `StreamFlags`, `StreamId`, `StreamType`, `Tags`; raw field accessor `StreamIdField`.
- **Dependencies/integration:** Used in stream discovery and `StreamCollection`.
- **Risks/study notes:** Has both property accessors and raw ABI field reader; raw field use is ABI-sensitive.

### `sources/.../Gst/StreamCollection.cs`
- **Purpose:** Container of discovered streams with notification signal.
- **Important symbols/config:** constructor with `upstream_id`, property `UpstreamId`, `AddStream`, `Size`, `GetStream`, `StreamNotify` signal and vfunc override.
- **Dependencies/integration:** Exchanged in discoverer/playback messaging to represent available tracks.
- **Risks/study notes:** Signal vfunc pointer patching is advanced/fragile. `AddStream` passes `OwnedHandle`, implying ownership transfer expectations.

### `sources/.../Gst/StreamError.cs`
- **Purpose:** Enum for stream-processing errors (decode/demux/format/decrypt, etc.).
- **Important symbols/config:** `Failed`..`NumErrors`.
- **Dependencies/integration:** Error-domain mapping for stream elements.
- **Risks/study notes:** `NumErrors` is sentinel; not a runtime error category.

### `sources/.../Gst/StreamFlags.cs`
- **Purpose:** Stream attribute flags.
- **Important symbols/config:** `Sparse`, `Select`, `Unselect`.
- **Dependencies/integration:** Used in `Stream.StreamFlags`.
- **Risks/study notes:** Flags can encode mutually influencing intents (select vs unselect).

### `sources/.../Gst/StreamNotifyHandler.cs`
- **Purpose:** Signal delegate/args for `StreamCollection.stream-notify`.
- **Important symbols/config:** `PropStream`, raw `IntPtr Prop`.
- **Dependencies/integration:** Used by `StreamCollection` event API.
- **Risks/study notes:** `Prop` is untyped pointer; caller must interpret with correct native metadata type.

### `sources/.../Gst/StreamStatusType.cs`
- **Purpose:** Enum for worker/task stream status transitions.
- **Important symbols/config:** `Create`, `Enter`, `Leave`, `Destroy`, `Start`, `Pause`, `Stop`.
- **Dependencies/integration:** Typically used in stream-status bus messages.
- **Risks/study notes:** Mixed lifecycle and run-state events; consumers should branch carefully.

### `sources/.../Gst/StreamType.cs`
- **Purpose:** Bit flags describing stream media type.
- **Important symbols/config:** `Audio`, `Video`, `Container`, `Text`, `Metadata`, `Unknown`.
- **Dependencies/integration:** Used by `Stream.StreamType`.
- **Risks/study notes:** Declared `[Flags]`; multiple types may be combined.

### `sources/.../Gst/Structure.cs`
- **Purpose:** Major wrapper for `GstStructure` typed key/value container.
- **Important symbols/config:** name/type fields, extensive `Get*`/`Set*`, id/id_str APIs, map/foreach/fixate/intersect/serialize, constructors from string/name/id.
- **Dependencies/integration:** Foundational metadata carrier across caps, events, queries, messages, tags, plugin cache data.
- **Risks/study notes:** Very high interop surface. Mixed old/new APIs (`id` obsolete, `id_str` preferred). Pointer/value marshalling and writable-state assumptions are frequent bug sources.

### `sources/.../Gst/StructureChangeType.cs`
- **Purpose:** Enum for link topology change actions.
- **Important symbols/config:** `Link`, `Unlink`.
- **Dependencies/integration:** Used in structure-change notifications/messages.
- **Risks/study notes:** Minimal.

### `sources/.../Gst/StructureFilterMapFunc.cs`
- **Purpose:** Delegate for filtering/mapping structure fields by numeric id.
- **Important symbols/config:** `bool StructureFilterMapFunc(uint field_id, GLib.Value value)`.
- **Dependencies/integration:** Used by obsolete `Structure.FilterAndMapInPlace`.
- **Risks/study notes:** Numeric field IDs are legacy; prefer `IdStr` variants.

### `sources/.../Gst/StructureFilterMapIdStrFunc.cs`
- **Purpose:** Delegate for filtering/mapping fields using `IdStr`.
- **Important symbols/config:** `bool ... (Gst.IdStr fieldname, GLib.Value value)`.
- **Dependencies/integration:** Used by `Structure.FilterAndMapInPlaceIdStr`.
- **Risks/study notes:** Safer modern alternative to numeric IDs.

### `sources/.../Gst/StructureForeachFunc.cs`
- **Purpose:** Delegate for iterating structure fields by numeric id.
- **Important symbols/config:** `bool StructureForeachFunc(uint field_id, GLib.Value value)`.
- **Dependencies/integration:** Used by obsolete foreach API.
- **Risks/study notes:** Legacy-style ID-based iteration.

### `sources/.../Gst/StructureForeachIdStrFunc.cs`
- **Purpose:** Delegate for iterating structure fields by `IdStr`.
- **Important symbols/config:** `bool ... (Gst.IdStr fieldname, GLib.Value value)`.
- **Dependencies/integration:** Used by `Structure.ForeachIdStr`.
- **Risks/study notes:** Preferred for modern bindings.

### `sources/.../Gst/StructureMapFunc.cs`
- **Purpose:** Delegate for in-place field map by numeric id.
- **Important symbols/config:** `bool StructureMapFunc(uint field_id, GLib.Value value)`.
- **Dependencies/integration:** Used by obsolete `MapInPlace`.
- **Risks/study notes:** Legacy API path.

### `sources/.../Gst/StructureMapIdStrFunc.cs`
- **Purpose:** Delegate for in-place field map by `IdStr`.
- **Important symbols/config:** `bool ... (Gst.IdStr fieldname, GLib.Value value)`.
- **Dependencies/integration:** Used by `MapInPlaceIdStr`.
- **Risks/study notes:** Best candidate for new code.

### `sources/.../Gst/SyncMessageHandler.cs`
- **Purpose:** Signal delegate/args for synchronous message callbacks.
- **Important symbols/config:** `SyncMessageArgs.Message`.
- **Dependencies/integration:** Bus/pipeline sync-message handling hooks.
- **Risks/study notes:** Sync callbacks may run on streaming threads; avoid blocking.

### `sources/.../Gst/SyncedHandler.cs`
- **Purpose:** Signal delegate/args exposing synced boolean state.
- **Important symbols/config:** `SyncedArgs.Synced`.
- **Dependencies/integration:** Used in sync-state notifications.
- **Risks/study notes:** Simple wrapper; semantics depend on emitting class.

### `sources/.../Gst/SystemClock.cs`
- **Purpose:** Wrapper for system clock implementation and default clock control.
- **Important symbols/config:** `ClockType` property, `Obtain()`, static setter `Default`.
- **Dependencies/integration:** Extends `Clock`; central timing source for pipelines.
- **Risks/study notes:** Replacing default clock is global and can affect all pipelines in process.

### `sources/.../Gst/Tag.cs`
- **Purpose:** Large static utility wrapper for tag metadata lookup, conversion, merge, and codec-specific parsing/serialization.
- **Important symbols/config:** tag introspection (`Exists`, `GetType`, `GetFlag`), list replace/take/copy, language/license helpers, ID3/Vorbis/EXIF/XMP conversions, image sample helpers.
- **Dependencies/integration:** Integrates `TagList`, `Buffer`, `Sample`, `GLib.Value`; bridges container/codec metadata ecosystems.
- **Risks/study notes:** Very broad API with many ownership conventions and encoding assumptions. Byte-array parsing APIs are failure-prone if data format assumptions are wrong.

### `sources/.../Gst/TagFlag.cs`
- **Purpose:** Enum classifying tag semantic level.
- **Important symbols/config:** `Meta`, `Encoded`, `Decoded`, `Undefined`, `Count`.
- **Dependencies/integration:** Returned by `Tag.GetFlag`.
- **Risks/study notes:** `Count` is enum bound/sentinel, not a semantic flag for data.

### `sources/.../Gst/TagForeachFunc.cs`
- **Purpose:** Delegate for iterating tags in a `TagList`.
- **Important symbols/config:** `void TagForeachFunc(Gst.TagList list, string tag)`.
- **Dependencies/integration:** Used by tag-list iteration APIs (elsewhere in bindings).
- **Risks/study notes:** Callback should avoid mutating collection unless native API explicitly allows it.

