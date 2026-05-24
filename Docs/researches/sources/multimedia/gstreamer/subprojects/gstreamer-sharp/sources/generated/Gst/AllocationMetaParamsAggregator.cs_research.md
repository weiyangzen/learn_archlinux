# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/AllocationMetaParamsAggregator.cs

Source group: `group-025176-e6ab94cbc2bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `AllocationMetaParamsAggregator.cs`
- **Purpose:** Defines a managed delegate signature for aggregating allocation metadata parameter `Structure` objects.
- **Key symbols/config:** `AllocationMetaParamsAggregator(Gst.Structure aggregated_params, Gst.Structure params0, Gst.Structure params1) -> bool`.
- **Dependencies:** `Gst.Structure`, `System`.
- **Integration role:** Callback contract used by generated interop wrappers where native GStreamer expects a meta-params merge function.
- **Risks/study notes:** Delegate lifetime and marshaling behavior are handled elsewhere; this file is only the type contract.

### `AllocationParams.cs`
- **Purpose:** Managed struct wrapper for GStreamer allocation parameters used when creating/allocating memory.
- **Key symbols/config:** Fields `Flags`, `Align`, `Prefix`, `Padding`; factory `New(IntPtr)`; `Init()`; `GType`; `Zero`; boxed conversions via `GLib.Value`.
- **Dependencies:** `gstreamer-1.0-0.dll` (`gst_allocation_params_*`), `GLib`, `Marshal`.
- **Integration role:** Shared by `Allocator`, `Buffer`, and `BufferPool` APIs to negotiate allocation behavior.
- **Risks/study notes:** Uses `UIntPtr`↔`ulong` conversions (platform-width sensitive) and temporary unmanaged allocations in `Init()`; correctness depends on native ABI matching generated layout.

### `Allocator.cs`
- **Purpose:** Full managed binding for `GstAllocator` object, including virtual method override plumbing and public allocator API.
- **Key symbols/config:** Properties for ABI fields (`MemType`, `MemMap*` delegates), virtuals (`OnAlloc`, `OnFree`), static registry methods (`Find`, `Register`, `SetDefault`), direct calls (`Alloc`, `Free`), `class_abi` and `abi_info`.
- **Dependencies:** `Gst.Object`, `Gst.Memory`, `AllocationParams`, `GLib.AbiStruct`, `Marshal`, `gstreamer-1.0-0.dll`.
- **Integration role:** Core memory-allocation abstraction used by buffer creation and buffer pools; bridge point for custom allocators in C#.
- **Risks/study notes:** Heavy unsafe pointer/offset access and ownership toggling (`Owned`, `OwnedCopy`) create high lifetime/ABI-fragility risk; virtual callback wiring is sensitive to exact class layout.

### `AllocatorFlags.cs`
- **Purpose:** Flag enum for allocator capabilities/behavior.
- **Key symbols/config:** `CustomAlloc`, `NoCopy`, `Last`; GType resolver `gst_allocator_flags_get_type`.
- **Dependencies:** `GLib.GType`, native `gstreamer-1.0-0.dll`.
- **Integration role:** Used in allocation/memory feature configuration paths.
- **Risks/study notes:** Values must stay aligned with native headers; auto-generated enum is low logic risk but ABI drift risk exists.

### `Application.cs`
- **Purpose:** Provides static process-level GStreamer version queries.
- **Key symbols/config:** `Version(out major, out minor, out micro, out nano)`, `VersionString()`.
- **Dependencies:** `gst_version`, `gst_version_string`, `GLib.Marshaller`.
- **Integration role:** Used for runtime introspection/diagnostics and compatibility checks.
- **Risks/study notes:** Minimal; `VersionString` assumes native returns heap memory compatible with `PtrToStringGFree`.

### `AtomicQueue.cs`
- **Purpose:** Opaque wrapper over `GstAtomicQueue` lock-free queue.
- **Key symbols/config:** `Length`, `Peek`, `Pop`, `Push`, constructor with `initial_size`, ref/unref overrides.
- **Dependencies:** `GLib.Opaque`, native `gst_atomic_queue_*`.
- **Integration role:** Utility queue type for low-level threaded data passing in GStreamer internals/plugins.
- **Risks/study notes:** Data payload is raw `IntPtr` (no type safety); ownership discipline for queued pointers is external.

### `Bin.cs`
- **Purpose:** Large binding for `GstBin` container element: child management, iteration, ChildProxy behavior, and virtual signal hooks.
- **Key symbols/config:** Properties (`AsyncHandling`, `MessageForward`, internal ABI fields), child ops (`Add`, `Remove`, `GetByName*`, iterators), latency/state helpers, many virtual callbacks (`OnAddElement`, `OnHandleMessage`, etc.), ChildProxy APIs/signals.
- **Dependencies:** `Gst.Element`, `Gst.IChildProxy`, `Gst.Bus`, `Gst.Iterator`, `GLib`, `gstreamer-1.0-0.dll`, unsafe ABI offset access.
- **Integration role:** Central graph-composition object for pipelines/subgraphs; exposes both high-level methods and low-level class virtual dispatch bridging.
- **Risks/study notes:** Very high complexity: callback override wiring, ownership toggles, and direct struct-field peeks can break with ABI changes; consumers should prefer public methods/properties over internal ABI fields when possible.

### `BinFlags.cs`
- **Purpose:** Flag enum for `GstBin`.
- **Key symbols/config:** `NoResync`, `StreamsAware`, `Last`.
- **Dependencies:** `gst_bin_flags_get_type`.
- **Integration role:** Used when inspecting/configuring bin behavior at flag level.
- **Risks/study notes:** Straight enum mapping; ensure flag meaning matches runtime GStreamer version.

### `Bitmask.cs`
- **Purpose:** Opaque wrapper type for `GstBitmask`.
- **Key symbols/config:** `GType`, `IntPtr` constructor, empty ABI field set.
- **Dependencies:** `GLib.Opaque`, `gst_bitmask_get_type`.
- **Integration role:** Placeholder for passing/holding native bitmask objects in typed APIs.
- **Risks/study notes:** No behavior exposed here; functionality likely implemented elsewhere or via generic value handling.

### `Buffer.cs`
- **Purpose:** Comprehensive managed wrapper for `GstBuffer` data unit operations (memory blocks, metadata, timestamps, resizing/copying, mapping).
- **Key symbols/config:** Timing/offset fields (`Pts`, `Dts`, `Duration`, `Offset`, `OffsetEnd`), memory ops (`AppendMemory`, `GetMemory*`, `Replace*`, `Map/Unmap`), meta ops (`AddMeta`, `GetMeta`, `RemoveMeta`), constructors (`new_allocate`, wrapped bytes/full), flags APIs.
- **Dependencies:** `Gst.MiniObject`, `Gst.Memory`, `Gst.Meta`, `Gst.MapInfo`, `Gst.Caps`, `Allocator`, `Marshal`, `GLib.Opaque`, native `gst_buffer_*`.
- **Integration role:** Core payload object in almost all streaming paths; bridges C# code to buffer/memory/meta operations.
- **Risks/study notes:** Highest lifetime risk area: many methods set `Owned=false` before passing pointers; map/unmap correctness depends on `MapInfo` lifecycle; some constructor signatures (`new_memdup` with `IntPtr[]`) deserve verification against native expectations.

### `BufferCopyFlags.cs`
- **Purpose:** Enum for selective buffer-copy behavior.
- **Key symbols/config:** `Flags`, `Timestamps`, `Meta`, `Memory`, `Merge`, `Deep`.
- **Dependencies:** `gst_buffer_copy_flags_get_type`.
- **Integration role:** Used by `Buffer.CopyInto`/`CopyRegion`.
- **Risks/study notes:** Semantic correctness is controlled by native API; wrapper is straightforward.

### `BufferFlags.cs`
- **Purpose:** Enum for runtime buffer state/semantics markers.
- **Key symbols/config:** `Live`, `Discont`, `Corrupted`, `DeltaUnit`, `NonDroppable`, etc.
- **Dependencies:** `gst_buffer_flags_get_type`.
- **Integration role:** Read/set/unset in buffer processing paths and QoS decisions.
- **Risks/study notes:** Misinterpreting flags can cause pipeline behavior bugs; wrapper itself is simple.

### `BufferForeachMetaFunc.cs`
- **Purpose:** Delegate type for iterating/modifying metadata entries.
- **Key symbols/config:** `bool BufferForeachMetaFunc(Gst.Buffer buffer, ref Gst.Meta meta)`.
- **Dependencies:** `Gst.Buffer`, `Gst.Meta`.
- **Integration role:** Callback contract for meta iteration APIs.
- **Risks/study notes:** `ref Gst.Meta` implies mutability and marshaling sensitivity.

### `BufferList.cs`
- **Purpose:** Wrapper for `GstBufferList` batch container.
- **Key symbols/config:** list operations (`Length`, `Get`, `Insert`, `Remove`, `MakeWritable`, `CopyDeep`), callback iteration (`Foreach`), atomic pointer replace/take helpers.
- **Dependencies:** `GLib.Opaque`, `Gst.Buffer`, delegate wrappers in `GstSharp`, native `gst_buffer_list_*`.
- **Integration role:** Enables batched buffer transport/processing where one buffer is insufficient.
- **Risks/study notes:** `Replace`/`Take` mutate by-ref handles and ownership, so caller must track old/new references carefully.

### `BufferListFunc.cs`
- **Purpose:** Delegate for `BufferList.Foreach`.
- **Key symbols/config:** `bool BufferListFunc(ref Gst.Buffer buffer, uint idx)`.
- **Dependencies:** `Gst.Buffer`.
- **Integration role:** Provides per-entry callback for in-place traversal.
- **Risks/study notes:** `ref` buffer can rebind entries; callback side effects should be controlled.

### `BufferPool.cs`
- **Purpose:** Full binding for `GstBufferPool`, including virtual class methods and configuration helpers.
- **Key symbols/config:** Pool lifecycle (`SetActive`, `IsActive`, `AcquireBuffer`, `ReleaseBuffer`, `Flushing`), config static helpers (`ConfigSetParams`, `ConfigSetAllocator`, option add/check), virtual overrides (`OnStart`, `OnAcquireBuffer`, `OnReleaseBuffer`, etc.), ABI layout structs.
- **Dependencies:** `Gst.Object`, `Gst.Structure`, `Gst.Buffer`, `AllocationParams`, `BufferPoolAcquireParams`, `FlowReturn`, `GLib.AbiStruct`, native `gst_buffer_pool_*`.
- **Integration role:** Negotiates and reuses buffers between elements for performance and memory control.
- **Risks/study notes:** Virtual callback and ownership mechanics are complex; config `Structure` ownership is toggled frequently; incorrect config/activation ordering can cause runtime flow errors.

### `BufferPoolAcquireFlags.cs`
- **Purpose:** Enum controlling buffer-pool acquire behavior.
- **Key symbols/config:** `KeyUnit`, `Dontwait`, `Discont`, `Last`.
- **Dependencies:** `gst_buffer_pool_acquire_flags_get_type`.
- **Integration role:** Used in `BufferPoolAcquireParams`.
- **Risks/study notes:** `Dontwait` semantics affect blocking behavior and error handling.

### `BufferPoolAcquireParams.cs`
- **Purpose:** Struct passed to `AcquireBuffer` with segment-like request details.
- **Key symbols/config:** `Format`, `Start`, `Stop`, `Flags`, `Zero`, `New(IntPtr)`.
- **Dependencies:** `Gst.Format`, `BufferPoolAcquireFlags`.
- **Integration role:** Optional per-acquire hints for pool implementations.
- **Risks/study notes:** Pointer GType placeholder (`GLib.GType.Pointer`) indicates opaque native treatment; must match native struct layout.

### `BufferingMode.cs`
- **Purpose:** Enum for buffering strategy modes.
- **Key symbols/config:** `Stream`, `Download`, `Timeshift`, `Live`.
- **Dependencies:** `gst_buffering_mode_get_type`.
- **Integration role:** Typically interpreted from messages/queries around buffering status.
- **Risks/study notes:** No local logic risk.

### `Bus.cs`
- **Purpose:** Binding for `GstBus` message transport and watch/sync handling.
- **Key symbols/config:** Signals (`message`, `sync-message`), watch APIs (`AddSignalWatch`, `AddWatchFull`, `CreateWatch`), polling/pop APIs (`Poll`, `Pop`, `TimedPopFiltered`), posting (`Post`), sync handler property.
- **Dependencies:** `Gst.Object`, `Gst.Message`, `GLib.Source`, `GLib.PollFD`, delegate wrappers (`BusFunc`, `BusSyncHandler`), native `gst_bus_*`.
- **Integration role:** Main control/event channel for pipeline state/errors/EOS and cross-thread communication.
- **Risks/study notes:** Callback GCHandle management is critical; mixed sync/async message handling can deadlock if misused in app code.

### `BusFlags.cs`
- **Purpose:** Enum for bus state flags.
- **Key symbols/config:** `Flushing`, `FlagLast`.
- **Dependencies:** `gst_bus_flags_get_type`.
- **Integration role:** Flag-level inspection/config semantics for bus behavior.
- **Risks/study notes:** Simple mapping.

### `BusFunc.cs`
- **Purpose:** Delegate for bus watch callbacks.
- **Key symbols/config:** `bool BusFunc(Gst.Bus bus, Gst.Message message)`.
- **Dependencies:** `Gst.Bus`, `Gst.Message`.
- **Integration role:** Used by `AddWatchFull`.
- **Risks/study notes:** Return value controls watch continuation; misuse can silently stop watch.

### `BusSyncHandler.cs`
- **Purpose:** Delegate for synchronous bus message handling.
- **Key symbols/config:** `BusSyncReply BusSyncHandler(Gst.Bus bus, Gst.Message message)`.
- **Dependencies:** `BusSyncReply`.
- **Integration role:** Set via `Bus.SyncHandler` for immediate per-message decisions.
- **Risks/study notes:** Runs in producer thread context; heavy work here can stall pipeline threads.

### `BusSyncReply.cs`
- **Purpose:** Enum for sync handler decisions.
- **Key symbols/config:** `Drop`, `Pass`, `Async`.
- **Dependencies:** `gst_bus_sync_reply_get_type`.
- **Integration role:** Output contract for `BusSyncHandler`.
- **Risks/study notes:** Choosing wrong reply affects delivery and can break message flow expectations.

### `ByteArrayInterface.cs`
- **Purpose:** Struct wrapper for byte-array interface shape used by some native APIs.
- **Key symbols/config:** `Data`, `Len`, private `_resize` callback pointer, reserved fields.
- **Dependencies:** `Marshal`, pointer-size aware `UIntPtr`.
- **Integration role:** Acts as ABI-compatible carrier when native expects this struct.
- **Risks/study notes:** `Data` as single `byte` field likely represents first byte of native array; consumers need caution because this is not a safe managed array abstraction.

### `CallAsyncFunc.cs`
- **Purpose:** Simple no-arg async callback delegate.
- **Key symbols/config:** `delegate void CallAsyncFunc();`
- **Dependencies:** `System`.
- **Integration role:** General callback contract for async invocation points.
- **Risks/study notes:** Lifetime/threading semantics come from caller API, not this type.

### `Caps.cs`
- **Purpose:** Major binding for `GstCaps` capability negotiation and transformation.
- **Key symbols/config:** Construction (`new empty`, `new any`, `FromString`), set operations (`Intersect*`, `Merge*`, `Subtract`), normalization/fixation (`Fixate`, `Simplify`, `Normalize`), structure/features access and mutation, callbacks (`Foreach`, `MapInPlace`), serialization.
- **Dependencies:** `Gst.MiniObject`, `Gst.Structure`, `Gst.CapsFeatures`, `Gst.IdStr`, `GLib.Value`, native `gst_caps_*`.
- **Integration role:** Central media-type negotiation object used between pads/elements.
- **Risks/study notes:** Ownership toggling for appended/merged structures can surprise callers; callbacks and writable-state transitions should be validated in multithreaded use.

### `CapsFeatures.cs`
- **Purpose:** Struct-like wrapper for feature sets attached to caps structures.
- **Key symbols/config:** Constructors (`NewAny`, `NewEmpty`, `NewSingle*`), mutators (`Add*`, `Remove*`), queries (`Contains*`, `GetNth*`, `IsAny`, `Size`), string conversions.
- **Dependencies:** `Marshal`, `Gst.IdStr`, `GLib.Value`, native `gst_caps_features_*`.
- **Integration role:** Expresses memory/domain features (e.g., system memory) in caps negotiation.
- **Risks/study notes:** Implemented as struct with repeated marshal-copy-update (`ReadNative`), so mutation semantics are subtle; `Equals` always true (no field comparison), which is a correctness caveat for managed equality use.

### `CapsFilterMapFunc.cs`
- **Purpose:** Delegate for filtering/mapping caps entries.
- **Key symbols/config:** `bool CapsFilterMapFunc(Gst.CapsFeatures features, Gst.Structure structure)`.
- **Dependencies:** `CapsFeatures`, `Structure`.
- **Integration role:** Used by `Caps.FilterAndMapInPlace`.
- **Risks/study notes:** Callback mutability expectations should be validated in caller context.

### `CapsFlags.cs`
- **Purpose:** Enum for caps flags.
- **Key symbols/config:** `Any`.
- **Dependencies:** `gst_caps_flags_get_type`.
- **Integration role:** Internal/state flag interpretation for caps objects.
- **Risks/study notes:** Minimal wrapper logic.

### `CapsForeachFunc.cs`
- **Purpose:** Delegate for caps traversal.
- **Key symbols/config:** `bool CapsForeachFunc(Gst.CapsFeatures features, Gst.Structure structure)`.
- **Dependencies:** `CapsFeatures`, `Structure`.
- **Integration role:** Used by `Caps.Foreach`.
- **Risks/study notes:** Return value controls iteration continuation.

### `CapsIntersectMode.cs`
- **Purpose:** Enum controlling caps intersection algorithm.
- **Key symbols/config:** `ZigZag`, `First`.
- **Dependencies:** `gst_caps_intersect_mode_get_type`.
- **Integration role:** Passed to `Caps.IntersectFull`.
- **Risks/study notes:** Mode choice can affect negotiation result ordering.

### `CapsMapFunc.cs`
- **Purpose:** Delegate for in-place caps mapping.
- **Key symbols/config:** `bool CapsMapFunc(Gst.CapsFeatures features, Gst.Structure structure)`.
- **Dependencies:** `CapsFeatures`, `Structure`.
- **Integration role:** Used in `Caps.MapInPlace`.
- **Risks/study notes:** In-place mutations require care with writability and shared references.

### `ChildAddedEventHandler.cs`
- **Purpose:** Signal delegate and args for `child-added` events.
- **Key symbols/config:** `ChildAddedEventHandler`, `ChildAddedEventArgs.Object`, `Name`.
- **Dependencies:** `GLib.SignalArgs`.
- **Integration role:** Event surface for `Bin`/`ChildProxy` notifications.
- **Risks/study notes:** Args indexing assumes stable signal parameter order.

### `ChildProxyAdapter.cs`
- **Purpose:** Adapter implementing `Gst.IChildProxy` via `GLib.GInterfaceAdapter`, with native interface vtable init and forwarding.
- **Key symbols/config:** Native iface struct `GstChildProxyInterface`, init hook `Initialize`, callbacks `GetChildByName_cb`, `GetChildByIndex_cb`, `GetChildrenCount_cb`, `GetObject` helpers, signal event wiring.
- **Dependencies:** `GLib.GInterfaceAdapter`, `IChildProxyImplementor`, `GLib.Object`, native `gst_child_proxy_*`.
- **Integration role:** Bridge allowing managed objects to satisfy native `GstChildProxy` interface contracts.
- **Risks/study notes:** Interface init uses fixed `class_offset`; ABI/layout assumptions are critical. Implementor must be `GLib.Object` or adapter throws.

### `ChildRemovedEventHandler.cs`
- **Purpose:** Signal delegate and args for `child-removed`.
- **Key symbols/config:** `ChildRemovedEventHandler`, `ChildRemovedEventArgs.Object`, `Name`.
- **Dependencies:** `GLib.SignalArgs`.
- **Integration role:** Complements child-added events for lifecycle tracking.
- **Risks/study notes:** Same signal-arg indexing caveat as child-added.

### `Clock.cs`
- **Purpose:** Extensive binding for `GstClock`: properties, calibration/time APIs, clock IDs, sync/wait behavior, and subclass virtuals.
- **Key symbols/config:** Properties (`Timeout`, `WindowSize`, `WindowThreshold`, `Time`, `Resolution`, `Master`, `IsSynced`), ID helpers (`IdWait`, `IdWaitAsync`, `IdUnschedule`), virtuals (`OnWait`, `OnWaitAsync`, `OnGetInternalTime`, etc.), calibration APIs (`SetCalibration`, `GetCalibration`).
- **Dependencies:** `Gst.Object`, `Gst.ClockEntry`, `ClockReturn`, `ClockCallback`, `GLib`, native `gst_clock_*`.
- **Integration role:** Timing authority for synchronization across pipeline elements.
- **Risks/study notes:** Sync/wait callbacks can run on critical timing paths; naming oddity `is_synced(bool)` (method casing/style) is generated and may confuse API consumers.

### `ClockCallback.cs`
- **Purpose:** Delegate for asynchronous clock ID callbacks.
- **Key symbols/config:** `bool ClockCallback(Gst.Clock clock, ulong time, IntPtr id)`.
- **Dependencies:** `Gst.Clock`.
- **Integration role:** Used by `Clock.IdWaitAsync`.
- **Risks/study notes:** `id` is raw pointer; caller must avoid use-after-unref.

### `ClockEntry.cs`
- **Purpose:** Opaque-ish wrapper exposing ABI fields of native `GstClockEntry`.
- **Key symbols/config:** `Refcount` plus ABI map for `clock`, `type`, `time`, `interval`, `status`, callback/userdata fields, flags.
- **Dependencies:** `GLib.Opaque`, `ClockEntryType`, `ClockReturn`, `Marshal.OffsetOf`.
- **Integration role:** Represents scheduled clock events used by clock wait APIs and virtual methods.
- **Risks/study notes:** Direct field access to internal native struct is highly ABI-sensitive; should be treated as low-level/internal.

### `ClockEntryType.cs`
- **Purpose:** Enum for clock entry kind.
- **Key symbols/config:** `Single`, `Periodic`.
- **Dependencies:** `gst_clock_entry_type_get_type`.
- **Integration role:** Used in `ClockEntry` interpretation and scheduling logic.
- **Risks/study notes:** Low risk mapping.

### `ClockFlags.cs`
- **Purpose:** Enum declaring clock capabilities.
- **Key symbols/config:** `CanDoSingleSync`, `CanSetResolution`, `NeedsStartupSync`, etc.
- **Dependencies:** `gst_clock_flags_get_type`.
- **Integration role:** Capability checks for clock implementations and pipeline decisions.
- **Risks/study notes:** Correct interpretation required for custom clock subclass behavior.

### `ClockReturn.cs`
- **Purpose:** Return codes for clock operations.
- **Key symbols/config:** `Ok`, `Early`, `Unscheduled`, `Busy`, `Error`, `Done`, etc.
- **Dependencies:** `gst_clock_return_get_type`.
- **Integration role:** Standard result contract across wait/scheduling APIs.
- **Risks/study notes:** Distinguishing `Unscheduled` vs `Busy` vs `Error` is important in control flow.

### `ClockType.cs`
- **Purpose:** Enum for clock source type.
- **Key symbols/config:** `Realtime`, `Monotonic`, `Other`, `Tai`.
- **Dependencies:** `gst_clock_type_get_type`.
- **Integration role:** Helps interpret time base characteristics.
- **Risks/study notes:** Type selection impacts drift/adjustment expectations.

### `Constants.cs`
- **Purpose:** Generated constant table mirroring many GStreamer macros/string literals/version numbers.
- **Key symbols/config:** Memory/caps constants (`ALLOCATOR_SYSMEM`, `CAPS_FEATURE_MEMORY_SYSTEM_MEMORY`), timing (`SECOND`, `MSECOND`, `CLOCK_TIME_NONE`), tag keys (`TAG_*`), element class strings, version constants (`VERSION_MAJOR/MINOR/MICRO/NANO`).
- **Dependencies:** None beyond `System`; values originate from generator/native headers.
- **Integration role:** Central static literals for API calls, metadata tags, formatting, and feature naming.
- **Risks/study notes:** Runtime library version may differ from generated constants; prefer runtime `Application.Version()` when compatibility matters.

