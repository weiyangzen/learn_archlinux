# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadStickyEventsForeachFunction.cs

Source group: `group-025179-ea531ab0e280`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/Iterator.cs`
- **Purpose/role:** Managed wrapper for `GstIterator` (iteration, folding, foreach, push/resync, lifecycle) and bridge to `IEnumerable`.
- **Key symbols/deps:** `CopyFunc/NextFunc/Item/ResyncFunc/FreeFunc`, `Pushed`, `Type`, `Lock`, `Cookie`; P/Invoke to `gst_iterator_*`; heavy use of `GLib.Opaque`, `GLib.AbiStruct`, `Marshal`.
- **Risks/study notes:** ABI-offset dependence is fragile across native ABI changes; delegate lifetime and ownership semantics are easy to get wrong; file is generated, so manual edits are not durable.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/IteratorCopyFunction.cs`
- **Purpose/role:** Callback contract for custom iterator copy behavior.
- **Key symbols/deps:** `delegate void IteratorCopyFunction(Gst.Iterator it, Gst.Iterator copy)`.
- **Risks/study notes:** Signature must match native wrapper expectations exactly; verify wrapper pinning/lifetime in `GstSharp.*Wrapper`.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/IteratorFoldFunction.cs`
- **Purpose/role:** Fold/reduce callback for iterator traversal.
- **Key symbols/deps:** `delegate bool IteratorFoldFunction(GLib.Value item, GLib.Value _ret)`.
- **Risks/study notes:** `GLib.Value` marshaling and mutability of `_ret` are key; confirm bool return semantics (continue/stop) against native API usage.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/IteratorForeachFunction.cs`
- **Purpose/role:** Per-item iteration callback used by `Iterator.Foreach`.
- **Key symbols/deps:** `delegate void IteratorForeachFunction(GLib.Value item)`.
- **Risks/study notes:** Item boxing/unboxing cost and value type correctness matter; callback exceptions crossing native boundary are risky.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/IteratorFreeFunction.cs`
- **Purpose/role:** Custom iterator cleanup callback.
- **Key symbols/deps:** `delegate void IteratorFreeFunction(Gst.Iterator it)`.
- **Risks/study notes:** Double-free or premature cleanup risk if ownership conventions are misunderstood.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/IteratorItem.cs`
- **Purpose/role:** Managed enum for iterator item filter/action results.
- **Key symbols/deps:** `IteratorItem { Skip, Pass, End }`, `gst_iterator_item_get_type()`.
- **Risks/study notes:** Enum numeric values must stay aligned with native constants.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/IteratorItemFunction.cs`
- **Purpose/role:** Callback for item-level iterator decision logic.
- **Key symbols/deps:** `delegate Gst.IteratorItem IteratorItemFunction(Gst.Iterator it, GLib.Value item)`.
- **Risks/study notes:** Return value drives iteration control; incorrect mapping can silently change traversal behavior.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/IteratorNextFunction.cs`
- **Purpose/role:** Callback signature for producing next iterator item.
- **Key symbols/deps:** `delegate Gst.IteratorResult IteratorNextFunction(Gst.Iterator it, GLib.Value _result)`.
- **Risks/study notes:** `_result` output semantics and `IteratorResult` handling are central to correctness.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/IteratorResult.cs`
- **Purpose/role:** Result/status enum for iterator operations.
- **Key symbols/deps:** `Done/Ok/Resync/Error`, `gst_iterator_result_get_type()`.
- **Risks/study notes:** Consumers must explicitly handle `Resync` and `Error`, not just `Ok/Done`.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/IteratorResyncFunction.cs`
- **Purpose/role:** Callback contract to resync iterator state.
- **Key symbols/deps:** `delegate void IteratorResyncFunction(Gst.Iterator it)`.
- **Risks/study notes:** Needed for concurrent/modifiable collections; omission can cause stale traversal state.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/LibraryError.cs`
- **Purpose/role:** Enum for GStreamer library-level error categories.
- **Key symbols/deps:** `Failed, Init, Shutdown, Encode, ...`, `gst_library_error_get_type()`.
- **Risks/study notes:** Useful for error-domain decoding; numeric alignment with native error codes is required.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/LinkedHandler.cs`
- **Purpose/role:** Signal delegate/args for pad `linked` events.
- **Key symbols/deps:** `LinkedHandler`, `LinkedArgs.Peer`.
- **Risks/study notes:** Assumes signal arg index contract (`Args[0]`); mismatch would break runtime casting.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/LockFlags.cs`
- **Purpose/role:** Flags for `MiniObject.Lock/Unlock`.
- **Key symbols/deps:** `Read`, `Write`, `Exclusive`, `Last`, native GType.
- **Risks/study notes:** Wrong lock mode can deadlock or violate thread-safety assumptions.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/LogContext.cs`
- **Purpose/role:** Opaque wrapper for GStreamer log context object.
- **Key symbols/deps:** `Reset()`, `gst_log_context_free`.
- **Risks/study notes:** Minimal surface here; lifecycle (`Free`) is the important part.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/LogContextBuilder.cs`
- **Purpose/role:** Opaque type placeholder for log-context builder integration.
- **Key symbols/deps:** Constructor from raw pointer; empty ABI.
- **Risks/study notes:** No managed operations exposed; integration relies on other APIs creating/consuming it.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/LogContextFlags.cs`
- **Purpose/role:** Flags controlling log context behavior.
- **Key symbols/deps:** `None`, `Throttle`.
- **Risks/study notes:** Useful for log-rate control; verify support in deployed native version.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/LogContextHashFlags.cs`
- **Purpose/role:** Flags controlling log-context hash key construction.
- **Key symbols/deps:** `IgnoreObject/Format/File`, `UseLineNumber`, `UseStringArgs`.
- **Risks/study notes:** Affects deduplication/throttling granularity; wrong combination may over/under-coalesce logs.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/LogFunction.cs`
- **Purpose/role:** Callback signature for debug/log sink handlers.
- **Key symbols/deps:** Category, level, file/function/line, object, message parameters.
- **Risks/study notes:** High-frequency path; callback should be lightweight and exception-safe.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/MapFlags.cs`
- **Purpose/role:** Buffer/memory mapping mode flags.
- **Key symbols/deps:** `Read`, `Write`, `RefMemory`, `FlagLast`.
- **Risks/study notes:** `Write` requires writable memory; misuse can cause runtime map failures.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/MapInfo.cs`
- **Purpose/role:** Managed struct mirror of `GstMapInfo`.
- **Key symbols/deps:** `Memory`, `Flags`, `_data`, `Size/Maxsize`, `UserData`; `Init()`/`Clear()`.
- **Risks/study notes:** No safe accessor for `_data` here; equality/hash use array references (not deep compare), which can be misleading.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/Memory.cs`
- **Purpose/role:** Core wrapper for `GstMemory` allocation, mapping, sharing, copy/resize/writability.
- **Key symbols/deps:** `Map/Unmap`, `MakeMapped`, `MakeWritable`, `Share`, `Copy`, `IsType`, `IsSpan`; inherits `MiniObject`.
- **Risks/study notes:** Mapping lifecycle discipline is critical; marshaling in `new_wrapped` uses managed `IntPtr[]` and should be reviewed for contiguous byte-data expectations.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/MemoryCopyFunction.cs`
- **Purpose/role:** Delegate for custom memory copy implementation.
- **Key symbols/deps:** `delegate Gst.Memory MemoryCopyFunction(Gst.Memory mem, long offset, long size)`.
- **Risks/study notes:** Offset/size bounds and ownership on returned memory must be correct.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/MemoryFlags.cs`
- **Purpose/role:** Metadata flags describing memory properties.
- **Key symbols/deps:** `Readonly`, `NoShare`, `NotMappable`, etc.
- **Risks/study notes:** Drives allowed operations; callers should branch behavior based on flags.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/MemoryIsSpanFunction.cs`
- **Purpose/role:** Delegate to test if two memories are contiguous span.
- **Key symbols/deps:** `bool MemoryIsSpanFunction(Gst.Memory mem1, Gst.Memory mem2, ulong offset)`.
- **Risks/study notes:** Offset interpretation must match native contract.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/MemoryMapFullFunction.cs`
- **Purpose/role:** Full map callback signature with `MapInfo`.
- **Key symbols/deps:** Returns raw pointer for mapped region.
- **Risks/study notes:** Pointer safety and `maxsize` semantics are critical.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/MemoryMapFunction.cs`
- **Purpose/role:** Basic map callback signature without full `MapInfo` roundtrip.
- **Key symbols/deps:** `IntPtr MemoryMapFunction(Gst.Memory mem, ulong maxsize, Gst.MapFlags flags)`.
- **Risks/study notes:** Must respect map flags and return stable pointer for mapping duration.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/MemoryShareFunction.cs`
- **Purpose/role:** Delegate for creating sub-memory views.
- **Key symbols/deps:** `Gst.Memory MemoryShareFunction(...)`.
- **Risks/study notes:** Returned object must maintain parent lifetime/linkage correctly.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/MemoryUnmapFullFunction.cs`
- **Purpose/role:** Full unmap callback with `MapInfo`.
- **Key symbols/deps:** `void MemoryUnmapFullFunction(Gst.Memory mem, Gst.MapInfo info)`.
- **Risks/study notes:** Must pair with matching map implementation to avoid leaks/corruption.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/MemoryUnmapFunction.cs`
- **Purpose/role:** Simplified unmap callback.
- **Key symbols/deps:** `void MemoryUnmapFunction(Gst.Memory mem)`.
- **Risks/study notes:** Too little context for complex map backends; prefer full variant when needed.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/Message.cs`
- **Purpose/role:** Large wrapper around `GstMessage` creation, parsing, mutation, and metadata access.
- **Key symbols/deps:** `Type`, `Seqnum`, `Details`, dozens of `Parse*` and `New*` helpers, `MakeWritable`, `Take`; inherits `MiniObject`.
- **Risks/study notes:** Ownership toggles (`Owned=false`) and pointer/string marshaling dominate correctness risk; this file is a central integration point for bus/message handling.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/MessageHandler.cs`
- **Purpose/role:** Signal delegate/args for bus/object message emissions.
- **Key symbols/deps:** `MessageHandler`, `MessageArgs.Message`.
- **Risks/study notes:** Signal arg index dependence (`Args[0]`) should match native signal definitions.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/MessageType.cs`
- **Purpose/role:** Bitflag enum for all message categories.
- **Key symbols/deps:** Core types (`Error`, `Eos`, `StateChanged`) plus extended high-bit values (`DeviceAdded`, `Redirect`, etc.), `Any`.
- **Risks/study notes:** Mixed flags and extended constants require careful filtering logic (not all values are simple powers of two in extended range).

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/Meta.cs`
- **Purpose/role:** Struct-level API for buffer metadata operations and meta-type registration/serialization.
- **Key symbols/deps:** `Seqnum`, `Serialize/Deserialize`, `ApiTypeRegister/HasTag/...`, `RegisterCustom`.
- **Risks/study notes:** Many APIs pass struct copies via temporary unmanaged memory; callback lifetime (`GCHandle`) and custom meta registration paths deserve focused review.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/MetaClearFunction.cs`
- **Purpose/role:** Delegate for custom meta clear/reset.
- **Key symbols/deps:** `void MetaClearFunction(Gst.Buffer buffer, Gst.Meta meta)`.
- **Risks/study notes:** Clear must be idempotent and consistent with free/init callbacks.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/MetaDeserializeFunction.cs`
- **Purpose/role:** Delegate for reconstructing meta from serialized data.
- **Key symbols/deps:** Signature includes `info`, `buffer`, data byte/size/version.
- **Risks/study notes:** The generated signature uses `byte data` (not `byte[]/IntPtr`), which is suspicious and worth validating against native ABI.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/MetaFactory.cs`
- **Purpose/role:** Plugin feature wrapper for loading/registering meta factories.
- **Key symbols/deps:** `Load(factoryname)`, `Register(plugin, meta_info)`, inherits `PluginFeature`.
- **Risks/study notes:** Registration order and plugin lifetime matter; failure paths should be logged clearly upstream.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/MetaFlags.cs`
- **Purpose/role:** Flags describing meta state.
- **Key symbols/deps:** `Readonly`, `Pooled`, `Locked`.
- **Risks/study notes:** Consumers should branch behavior on readonly/locked before mutation.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/MetaFreeFunction.cs`
- **Purpose/role:** Delegate for meta cleanup logic.
- **Key symbols/deps:** `void MetaFreeFunction(Gst.Meta meta, Gst.Buffer buffer)`.
- **Risks/study notes:** Must coordinate with allocator and pooling semantics to prevent leaks/double frees.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/MetaInfo.cs`
- **Purpose/role:** Struct mirror for meta type descriptor (API/type/size/callback function pointers).
- **Key symbols/deps:** `InitFunc`, `FreeFunc`, `TransformFunc`, `SerializeFunc`, `DeserializeFunc`, `ClearFunc`; `IsCustom`, `Register()`.
- **Risks/study notes:** Function-pointer conversions are a high-risk interop area; equality/hash on delegate wrappers may be brittle.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/MetaInitFunction.cs`
- **Purpose/role:** Delegate for initializing meta instances on buffers.
- **Key symbols/deps:** `bool MetaInitFunction(Gst.Meta meta, IntPtr parms, Gst.Buffer buffer)`.
- **Risks/study notes:** `parms` interpretation is API-specific; wrong casting can corrupt metadata state.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/MetaSerializeFunction.cs`
- **Purpose/role:** Delegate for serializing metadata with version output.
- **Key symbols/deps:** `bool MetaSerializeFunction(..., Gst.ByteArrayInterface data, out byte version)`.
- **Risks/study notes:** Versioning strategy must be stable for compatibility with deserialize implementations.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/MetaTransformCopy.cs`
- **Purpose/role:** Struct for transform-copy region options.
- **Key symbols/deps:** `Region`, `Offset`, `Size`.
- **Risks/study notes:** Region slicing rules should align with buffer bounds and partial-copy semantics.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/MetaTransformFunction.cs`
- **Purpose/role:** Delegate for metadata transform during buffer operations.
- **Key symbols/deps:** `bool MetaTransformFunction(transbuf, meta, buffer, type, data)`.
- **Risks/study notes:** Must honor transform type and avoid mutating source metadata incorrectly.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/MiniObject.cs`
- **Purpose/role:** Base wrapper for non-`GObject` refcounted primitives (buffers, messages, memory, etc.).
- **Key symbols/deps:** fields (`Type`, `Refcount`, `Flags`, callbacks), lock/qdata API, `IsWritable`.
- **Risks/study notes:** Central concurrency/ownership substrate; incorrect lock/qdata usage can destabilize many derived types.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/MiniObjectCopyFunction.cs`
- **Purpose/role:** Delegate for miniobject copy callback.
- **Key symbols/deps:** `Gst.MiniObject MiniObjectCopyFunction(Gst.MiniObject obj)`.
- **Risks/study notes:** Return ownership and deep/shallow copy expectations must match native behavior.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/MiniObjectDisposeFunction.cs`
- **Purpose/role:** Delegate for dispose stage before final free.
- **Key symbols/deps:** `bool MiniObjectDisposeFunction(Gst.MiniObject obj)`.
- **Risks/study notes:** Return value influences destruction pipeline; mistakes can leak or double-release resources.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/MiniObjectFlags.cs`
- **Purpose/role:** Flags for miniobject core behavior.
- **Key symbols/deps:** `Lockable`, `LockReadonly`, `MayBeLeaked`.
- **Risks/study notes:** Mostly low-level; used by debugging/leak diagnostics and lock behavior.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/MiniObjectFreeFunction.cs`
- **Purpose/role:** Finalizer callback delegate for miniobjects.
- **Key symbols/deps:** `void MiniObjectFreeFunction(Gst.MiniObject obj)`.
- **Risks/study notes:** Must only free once and after dispose path is complete.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/MiniObjectNotify.cs`
- **Purpose/role:** Notify callback signature for miniobject events.
- **Key symbols/deps:** `void MiniObjectNotify(Gst.MiniObject obj)`.
- **Risks/study notes:** Callback lifetime and thread context should be checked in registrations.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/Object.cs`
- **Purpose/role:** Managed wrapper for `GstObject` hierarchy (naming, parenting, control bindings, deep-notify).
- **Key symbols/deps:** properties `Name/Parent/ControlRate`, methods for parent/ancestor/ref/unref, async call, deep-notify signal override.
- **Risks/study notes:** Mixes GObject and Gst ownership APIs (`Ref/Unref`, property setters); signal override ABI and function-pointer patching are high-sensitivity.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/ObjectCallAsyncFunc.cs`
- **Purpose/role:** Delegate for `Object.CallAsync`.
- **Key symbols/deps:** `void ObjectCallAsyncFunc(Gst.Object _object)`.
- **Risks/study notes:** Async callback executes in GStreamer-managed context; thread safety required.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/ObjectFlags.cs`
- **Purpose/role:** Flags for `GstObject` lifecycle state.
- **Key symbols/deps:** `MayBeLeaked`, `Constructed`, `Last`.
- **Risks/study notes:** Useful for low-level diagnostics, less for normal app logic.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/Pad.cs`
- **Purpose/role:** Very large wrapper for `GstPad` creation, linking, probing, events, queries, scheduling/task control, and callback registration.
- **Key symbols/deps:** `Link/Unlink`, `Push/PullRange/Chain`, `Query*`, `AddProbe/RemoveProbe`, `Set*FunctionFull` delegate hooks, `Linked/Unlinked` signals.
- **Risks/study notes:** Critical integration surface between elements; callback marshaling + ownership (`Owned=false`) + thread/task APIs create high complexity and regression risk.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadActivateFunction.cs`
- **Purpose/role:** Delegate for pad activation.
- **Key symbols/deps:** `bool PadActivateFunction(Gst.Pad pad, Gst.Object parent)`.
- **Risks/study notes:** Activation ordering errors can break streaming startup/shutdown.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadActivateModeFunction.cs`
- **Purpose/role:** Delegate for activating pad in specific mode (`Push/Pull`).
- **Key symbols/deps:** includes `PadMode mode`, `bool active`.
- **Risks/study notes:** Mode-specific logic must be correct for scheduling model.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadAddedHandler.cs`
- **Purpose/role:** Signal args/delegate for dynamic pad-added notifications.
- **Key symbols/deps:** `PadAddedArgs.NewPad`.
- **Risks/study notes:** Dynamic pad handling is timing-sensitive; consumers should link/configure quickly and safely.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadChainFunction.cs`
- **Purpose/role:** Delegate for downstream buffer chain processing.
- **Key symbols/deps:** returns `Gst.FlowReturn`.
- **Risks/study notes:** Must obey flow-return contract; wrong returns propagate pipeline failures.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadChainListFunction.cs`
- **Purpose/role:** Delegate for chained `BufferList` processing.
- **Key symbols/deps:** list-based alternative to single-buffer chain.
- **Risks/study notes:** Ensure consistency with single-buffer path and ownership of list elements.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadCreatedEventHandler.cs`
- **Purpose/role:** Delegate/args for pad-template `pad-created` signal.
- **Key symbols/deps:** `PadCreatedEventArgs.Pad`.
- **Risks/study notes:** Useful hook for post-creation customization; signal argument contract must remain stable.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadDirection.cs`
- **Purpose/role:** Enum for source/sink direction.
- **Key symbols/deps:** `Unknown`, `Src`, `Sink`.
- **Risks/study notes:** Fundamental for link validation and template matching.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadEventFullFunction.cs`
- **Purpose/role:** Delegate for event handling with `FlowReturn`.
- **Key symbols/deps:** richer than bool `PadEventFunction`.
- **Risks/study notes:** Choose correct callback type depending on native pad API expectations.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadEventFunction.cs`
- **Purpose/role:** Delegate for boolean event handling callbacks.
- **Key symbols/deps:** `bool PadEventFunction(...)`.
- **Risks/study notes:** Return `false` may drop/reject events; semantics must be intentional.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadFlags.cs`
- **Purpose/role:** Bitflags for pad runtime state/capability.
- **Key symbols/deps:** `Blocked`, `Flushing`, `NeedReconfigure`, `FixedCaps`, `Proxy*`, etc.
- **Risks/study notes:** Often inspected in low-level elements; misinterpreting flags can cause negotiation/control bugs.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadForwardFunction.cs`
- **Purpose/role:** Delegate for iterating/forwarding across pads.
- **Key symbols/deps:** `bool PadForwardFunction(Gst.Pad pad)`.
- **Risks/study notes:** Return controls traversal continuation; side effects should be minimal.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadGetRangeFunction.cs`
- **Purpose/role:** Delegate for pull-mode data retrieval.
- **Key symbols/deps:** offset/length plus output `Gst.Buffer`.
- **Risks/study notes:** Signature uses `Gst.Buffer buffer` (not `out/ref`), so generation should be validated for expected mutation semantics.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadIterIntLinkFunction.cs`
- **Purpose/role:** Delegate returning iterator over internal links.
- **Key symbols/deps:** `Gst.Iterator PadIterIntLinkFunction(...)`.
- **Risks/study notes:** Iterator ownership and resync behavior matter for dynamic topologies.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadLinkCheck.cs`
- **Purpose/role:** Flags controlling strictness of `Pad.LinkFull`.
- **Key symbols/deps:** `Hierarchy`, `TemplateCaps`, `Caps`, `Default`, `NoReconfigure`.
- **Risks/study notes:** Choosing `Nothing` vs `Default` changes safety checks materially.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadLinkFunction.cs`
- **Purpose/role:** Delegate for custom link behavior.
- **Key symbols/deps:** returns `PadLinkReturn`.
- **Risks/study notes:** Must enforce direction/hierarchy/caps checks consistent with GStreamer expectations.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadLinkReturn.cs`
- **Purpose/role:** Enum of pad linking outcomes.
- **Key symbols/deps:** failure codes (`WrongDirection`, `Noformat`, etc.) and `Ok`.
- **Risks/study notes:** Negative error codes provide actionable diagnostics; do not collapse to generic bool.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadMode.cs`
- **Purpose/role:** Scheduling mode enum for pads.
- **Key symbols/deps:** `None`, `Push`, `Pull`.
- **Risks/study notes:** Mode influences required callbacks (`chain` vs `getrange` paths).

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadPresence.cs`
- **Purpose/role:** Template-level availability enum.
- **Key symbols/deps:** `Always`, `Sometimes`, `Request`.
- **Risks/study notes:** Drives dynamic pad management and linking strategy.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadProbeCallback.cs`
- **Purpose/role:** Delegate for pad probe hooks.
- **Key symbols/deps:** returns `PadProbeReturn` with `PadProbeInfo`.
- **Risks/study notes:** Probe callbacks run in hot paths; blocking or throwing can stall pipeline.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadProbeInfo.cs`
- **Purpose/role:** Struct wrapper for probe context and mutable payload handles.
- **Key symbols/deps:** `Type`, `Id`, `Offset`, `Size`, properties for `Buffer`, `BufferList`, `Event`, `Query`, `FlowReturn`.
- **Risks/study notes:** Implementation repeatedly marshals struct copies; performance overhead and copy-vs-reference semantics should be understood before heavy probe use.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadProbeReturn.cs`
- **Purpose/role:** Probe decision enum.
- **Key symbols/deps:** `Drop`, `Ok`, `Remove`, `Pass`, `Handled`.
- **Risks/study notes:** Returning wrong code can accidentally remove probes or leak events/buffers.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadProbeType.cs`
- **Purpose/role:** Bitmask selecting probe trigger classes.
- **Key symbols/deps:** blocking/idle, buffer/event/query directions, push/pull scheduling masks.
- **Risks/study notes:** Composite constants (`DataDownstream`, `AllBoth`) can hide exact matching behavior; verify mask logic carefully.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadQueryFunction.cs`
- **Purpose/role:** Delegate for custom query handling.
- **Key symbols/deps:** `bool PadQueryFunction(Gst.Pad pad, Gst.Object parent, Gst.Query query)`.
- **Risks/study notes:** Query propagation fallback must be explicit (`QueryDefault`) when unhandled.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadRemovedHandler.cs`
- **Purpose/role:** Delegate/args for dynamic pad removal events.
- **Key symbols/deps:** `PadRemovedArgs.OldPad`.
- **Risks/study notes:** Cleanup order is important to avoid stale links/references.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadStickyEventsForeachFunction.cs`
- **Purpose/role:** Delegate for iterating sticky events with by-ref replacement.
- **Key symbols/deps:** `bool ... (Gst.Pad pad, ref Gst.Event evnt)`.
- **Risks/study notes:** Replacing events requires strict ownership discipline.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadTemplate.cs`
- **Purpose/role:** Wrapper for pad template creation/properties/signals and documentation caps.
- **Key symbols/deps:** constructors from name/static template/gtype, `Caps/Direction/Presence`, `PadCreatedEvent`, `DocumentationCaps`.
- **Risks/study notes:** Template correctness directly affects negotiation and dynamic pad creation; union ABI fields suggest version-sensitive layout.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadTemplateFlags.cs`
- **Purpose/role:** Flags enum for pad template extensions.
- **Key symbols/deps:** only `Last` marker currently exposed.
- **Risks/study notes:** Limited practical use in this wrapper; mostly ABI forward-compat marker.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PadUnlinkFunction.cs`
- **Purpose/role:** Delegate for custom unlink behavior.
- **Key symbols/deps:** `void PadUnlinkFunction(Gst.Pad pad, Gst.Object parent)`.
- **Risks/study notes:** Must leave pad state consistent for potential relink/reconfigure.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/ParamArray.cs`
- **Purpose/role:** Opaque wrapper exposing GType for `gst_param_spec_array`.
- **Key symbols/deps:** static `GType`.
- **Risks/study notes:** Thin type marker only; actual param-spec construction/manipulation lives elsewhere.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/ParamFraction.cs`
- **Purpose/role:** Opaque wrapper exposing GType for fraction param specs.
- **Key symbols/deps:** static `GType`.
- **Risks/study notes:** Similar to `ParamArray`; primarily for type-system interop.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/ParentBufferMeta.cs`
- **Purpose/role:** Struct wrapper for parent-buffer metadata.
- **Key symbols/deps:** embedded `Meta`, `Buffer`, static `Info` accessor.
- **Risks/study notes:** Keeps parent buffer alive through metadata linkage; misuse can create hidden retention chains.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/Parse.cs`
- **Purpose/role:** Static helpers for parsing pipeline/bin descriptions and launching elements.
- **Key symbols/deps:** `Launch`, `LaunchFull`, `Launchv`, `BinFromDescription*`, `ParseFlags`, `ParseContext`; throws `GLib.GException` on parse errors.
- **Risks/study notes:** User-supplied launch strings are a major failure point; always capture parse context and missing elements for diagnostics.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/ParseContext.cs`
- **Purpose/role:** Opaque parse context wrapper for detailed parse diagnostics.
- **Key symbols/deps:** `MissingElements`, `Copy()`, ctor/free functions.
- **Risks/study notes:** Useful companion for `Parse.LaunchFull`; ensure context lifetime spans parse call.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/ParseError.cs`
- **Purpose/role:** Enum of parse failure categories.
- **Key symbols/deps:** `Syntax`, `NoSuchElement`, `Link`, `DelayedLink`, etc.
- **Risks/study notes:** Helps map `GException` domain/code to actionable fix paths.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/ParseFlags.cs`
- **Purpose/role:** Flags controlling parser behavior.
- **Key symbols/deps:** `FatalErrors`, `NoSingleElementBins`, `PlaceInBin`.
- **Risks/study notes:** Flag choice changes parse tolerance and output structure materially.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/Pipeline.cs`
- **Purpose/role:** `GstPipeline` wrapper with clock/latency/control properties and helpers.
- **Key symbols/deps:** `AutoFlushBus`, `Delay`, `Latency`, `PipelineClock`, `UseClock`, `AutoClock`, `IsLive`; inherits `Bin`.
- **Risks/study notes:** Clock and latency configuration are central to A/V sync; mismatch can produce drift or startup delays.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/PipelineFlags.cs`
- **Purpose/role:** Pipeline-level flags enum.
- **Key symbols/deps:** `FixedClock`, `Last`.
- **Risks/study notes:** `FixedClock` affects clock selection strategy; ensure consistency with `Pipeline.UseClock/AutoClock`.

