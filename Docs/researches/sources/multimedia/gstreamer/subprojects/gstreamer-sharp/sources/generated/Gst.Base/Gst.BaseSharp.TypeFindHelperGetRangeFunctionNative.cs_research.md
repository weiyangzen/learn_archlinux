# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/Gst.BaseSharp.TypeFindHelperGetRangeFunctionNative.cs

Source group: `group-025186-779a5eb25191`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/BaseTransform.cs`
- **Purpose:** Generated C# binding for `GstBaseTransform` (core transform base class), exposing properties/state fields, virtual method hooks, and native helper APIs.
- **Important symbols/config:** `Qos` property; pad/state fields (`Sinkpad`, `Srcpad`, `HaveSegment`, `Segment`, `QueuedBuf`); many overridable vfuncs (`OnTransformCaps`, `OnSetCaps`, `OnTransform`, `OnTransformIp`, allocation/event/query methods); `class_abi`/`abi_info` layout maps; P/Invoke calls like `gst_base_transform_set_*`, `reconfigure*`, `update_src_caps`.
- **Dependencies & integration role:** Depends on `Gst.Element`, `Gst.Caps/Buffer/Event/Query/Segment`, `GLib` marshalling, and `gstbase-1.0-0.dll`; this is the main extension point for managed transform elements in pipelines.
- **Risks:** ABI-offset fragility across native version mismatch; ownership toggles (`Owned = false`) can hide lifetime bugs; unmanaged callback exceptions escalate through `GLib.ExceptionManager`; auto-generated file (manual edits lost).
- **Study notes:** Trace one vfunc end-to-end (`Override*` → native callback → `On*`/`Internal*`) to understand subclassing and call-through behavior.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/BitReader.cs`
- **Purpose:** Value-type wrapper for native bitstream read helpers.
- **Important symbols/config:** `Data`, `Size`, cursor fields (`Byte`, `Bit`); methods `Init`, `GetBits*`, `PeekBits*`, `Skip`, `SetPos`, `SkipToByte`, `Remaining`, `Pos`, `Free`.
- **Dependencies & integration role:** P/Invoke into `gst_bit_reader_*`; intended for codec/parser bit-level extraction.
- **Risks:** Struct-by-value copies can desync cursor state if copied unintentionally; frequent `AllocHGlobal`/marshal churn; `Data.Equals` may null-ref if uninitialized.
- **Study notes:** Treat as mutable state machine; avoid extra copies and dispose/reset patterns carefully.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/BitWriter.cs`
- **Purpose:** Value-type wrapper for native bitstream writing APIs.
- **Important symbols/config:** Fields for bit buffer state (`Data`, `BitSize`, capacity/flags); methods `PutBits*`, `PutBytes`, `AlignBytes`, `SetPos`, `Remaining/Size`, buffer extraction (`FreeAndGetBuffer`, `ResetAndGetBuffer`).
- **Dependencies & integration role:** Uses `gst_bit_writer_*` in `gstbase`; used by muxers/parsers producing packed bitstreams.
- **Risks:** Struct copy semantics + ownership flags (`owned`, `auto_grow`) can be error-prone; manual lifetime methods (`Free`) required.
- **Study notes:** Prefer single mutable instance flow and explicit terminal operation (`Free*`/`Reset*`).

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/BufferConsumedHandler.cs`
- **Purpose:** Signal delegate and args wrapper for “buffer consumed” notifications.
- **Important symbols/config:** `BufferConsumedHandler`; `BufferConsumedArgs.Object` (first signal arg as `Gst.Buffer`).
- **Dependencies & integration role:** Integrates GLib signal emission with typed C# events.
- **Risks:** Assumes argument index/type correctness from native side.
- **Study notes:** Pair with emitter class signal docs to confirm ordering/ownership.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/ByteReader.cs`
- **Purpose:** Opaque wrapper for native `GstByteReader` state.
- **Important symbols/config:** Exposes mutable fields `Size` and `Byte`; ABI offsets for `data/size/byte`.
- **Dependencies & integration role:** Depends on `GLib.Opaque` + ABI mapping; used as parent/state for writer-related structs.
- **Risks:** Direct unsafe field writes; no bounds checks here.
- **Study notes:** Real read operations likely in sibling wrappers or native API not shown in this file.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/ByteWriter.cs`
- **Purpose:** Struct wrapper for native byte-level serialization helper.
- **Important symbols/config:** Parent `ByteReader`, alloc/ownership flags (`AllocSize`, `Fixed`, `Owned`), many `Put*` endian helpers, init/reset/free/buffer-return methods.
- **Dependencies & integration role:** Heavy `gst_byte_writer_*` P/Invoke; central utility for protocol/container payload assembly.
- **Risks:** Same struct-copy and lifetime hazards as bit writer; nullable parent in equality/hash can null-ref.
- **Study notes:** Validate expected endianness per call site and avoid copying writer structs.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/CollectData.cs`
- **Purpose:** Managed mirror of `GstCollectData` per-pad collection state.
- **Important symbols/config:** `Collect`, `Pad`, `Buffer`, `Pos`, `Segment`, internal `state` (`CollectPadsStateFlags`).
- **Dependencies & integration role:** Used by `CollectPads` APIs and callbacks for multi-pad synchronization.
- **Risks:** Holds raw pointers to mutable native state; equality/hash can null-ref on nullable fields.
- **Study notes:** Treat as transient snapshot when passed through marshalling helpers.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/CollectDataDestroyNotify.cs`
- **Purpose:** Delegate type for cleanup callback when collect-pad data is destroyed.
- **Important symbols/config:** `CollectDataDestroyNotify(Gst.Base.CollectData data)`.
- **Dependencies & integration role:** Consumed by `CollectPads.AddPad` and native wrapper glue.
- **Risks:** Callback lifetime/GC safety relies on wrapper persistence.
- **Study notes:** Check wrapper (`CollectDataDestroyNotifyWrapper`) for retain/release semantics.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/CollectPads.cs`
- **Purpose:** Binding for `GstCollectPads` aggregator utility (coordinate multiple sink pads).
- **Important symbols/config:** `AddPad/RemovePad`, `Peek/Pop/TakeBuffer/ReadBuffer`, `Start/Stop`, `SetWaiting`, `Available`, default event/query helpers, function setter properties (`BufferFunction`, `ClipFunction`, etc.), `Flushing`.
- **Dependencies & integration role:** Central integration class for `CollectData`, callback delegates, and native collectpads machinery.
- **Risks:** Repeated struct marshal copies; callback wrapper persistence varies (setters don’t call `PersistUntilCalled` here); ownership ambiguity on returned buffers.
- **Study notes:** Verify delegate lifetime handling in `Gst.BaseSharp.*Wrapper` path before long-running use.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/CollectPadsBufferFunction.cs`
- **Purpose:** Delegate signature for buffer handling callback in `CollectPads`.
- **Important symbols/config:** Returns `Gst.FlowReturn` with `(pads, data, buffer)`.
- **Dependencies & integration role:** Connected via `CollectPads.BufferFunction`.
- **Risks:** Flow return propagation affects upstream/downstream scheduling.
- **Study notes:** Ensure callback respects buffer ownership and non-blocking expectations.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/CollectPadsClipFunction.cs`
- **Purpose:** Delegate signature for clipping callback.
- **Important symbols/config:** `(pads, data, inbuffer, out outbuffer)` returning `FlowReturn`.
- **Dependencies & integration role:** Used via `CollectPads.ClipFunction`.
- **Risks:** Out-buffer ownership must be correct or leaks/use-after-free can occur.
- **Study notes:** Mirror native clip semantics (timestamp/segment clipping).

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/CollectPadsCompareFunction.cs`
- **Purpose:** Delegate for ordering/scheduling data among pads.
- **Important symbols/config:** Compares two `CollectData` + timestamps, returns `int`.
- **Dependencies & integration role:** Used by `CollectPads.CompareFunction`.
- **Risks:** Non-stable comparator logic can cause starvation/reordering.
- **Study notes:** Keep comparator deterministic and segment-aware.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/CollectPadsEventFunction.cs`
- **Purpose:** Delegate for per-pad event handling in collectpads context.
- **Important symbols/config:** `(pads, padData, event) -> bool`.
- **Dependencies & integration role:** Bound via `CollectPads.EventFunction`.
- **Risks:** Incorrect `bool` return can break event propagation.
- **Study notes:** Align returns with GStreamer event handling conventions.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/CollectPadsFlushFunction.cs`
- **Purpose:** Delegate for flush notifications.
- **Important symbols/config:** `(pads) -> void`.
- **Dependencies & integration role:** Assigned by `CollectPads.FlushFunction`.
- **Risks:** Must clear internal queues/state consistently.
- **Study notes:** Pair with `Flushing` property transitions.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/CollectPadsFunction.cs`
- **Purpose:** Main aggregate processing callback delegate.
- **Important symbols/config:** `(pads) -> Gst.FlowReturn`.
- **Dependencies & integration role:** Set through `CollectPads.Function`.
- **Risks:** Return code controls pipeline flow/stop behavior.
- **Study notes:** Treat as hot-path; avoid blocking.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/CollectPadsQueryFunction.cs`
- **Purpose:** Delegate for query handling in collectpads.
- **Important symbols/config:** `(pads, padData, query) -> bool`.
- **Dependencies & integration role:** Set by `CollectPads.QueryFunction`.
- **Risks:** Wrong handling can break negotiation/latency/position queries.
- **Study notes:** Start from `QueryDefault` behavior and override minimally.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/CollectPadsStateFlags.cs`
- **Purpose:** Enum of collect-pad per-stream state flags.
- **Important symbols/config:** `Eos`, `Flushing`, `NewSegment`, `Waiting`, `Locked`.
- **Dependencies & integration role:** Embedded in `CollectData.state`.
- **Risks:** Bitmask misinterpretation causes state machine bugs.
- **Study notes:** Map each flag to transition triggers in native collectpads docs.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/Constants.cs`
- **Purpose:** Generated constant exposure for base module.
- **Important symbols/config:** parse flags (`BASE_PARSE_FLAG_*`), base transform pad names (`sink`, `src`).
- **Dependencies & integration role:** Convenience constants used by wrappers/subclasses.
- **Risks:** Low; only version drift risk if native constants change.
- **Study notes:** Use constants instead of string literals for pad names.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/DataQueue.cs`
- **Purpose:** Binding for `GstDataQueue` object with level properties and `empty/full` signals.
- **Important symbols/config:** Read-only level properties (`current-level-*`), events `Empty`/`Full`, overridable handlers `OnEmpty`/`OnFull`, GType/ABI metadata.
- **Dependencies & integration role:** Depends on GLib object/signal system; used by buffering components for backpressure.
- **Risks:** Only partial API in this file (construction + signals/properties), so queue control likely elsewhere; signal callbacks can throw into GLib exception path.
- **Study notes:** Locate additional generated files/partials for enqueue/dequeue operations.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/DataQueueCheckFullFunction.cs`
- **Purpose:** Delegate to decide queue fullness policy.
- **Important symbols/config:** `(queue, visible, bytes, time, checkdata) -> bool`.
- **Dependencies & integration role:** Used with native callback wiring wrappers.
- **Risks:** Bad thresholds can deadlock or over-buffer.
- **Study notes:** Make policy monotonic and cheap.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/DataQueueEmptyCallback.cs`
- **Purpose:** Delegate for queue-empty callback.
- **Important symbols/config:** `(queue, checkdata) -> void`.
- **Dependencies & integration role:** Routed through `Gst.BaseSharp.DataQueueEmptyCallbackWrapper`.
- **Risks:** Callback thread context may not be UI/main thread.
- **Study notes:** Keep handler lightweight.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/DataQueueFullCallback.cs`
- **Purpose:** Delegate for queue-full callback.
- **Important symbols/config:** `(queue, checkdata) -> void`.
- **Dependencies & integration role:** Routed through corresponding native wrapper.
- **Risks:** If handler blocks, can amplify backpressure.
- **Study notes:** Use for signaling, not heavy work.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/DataQueueItem.cs`
- **Purpose:** Struct for queue item metadata and payload handle.
- **Important symbols/config:** `Object` (`Gst.MiniObject`), `Size`, `Duration`, `Visible`, `Destroy`.
- **Dependencies & integration role:** Fundamental unit inside `DataQueue`.
- **Risks:** Lifetime delegated via `Destroy`; nullable `Object` in equality/hash can null-ref.
- **Study notes:** Verify `Visible` semantics for buffering metrics.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/DataQueueSize.cs`
- **Purpose:** Simple aggregate size struct for queue accounting.
- **Important symbols/config:** `Visible`, `Bytes`, `Time`.
- **Dependencies & integration role:** Used in fullness checks/status reporting.
- **Risks:** Low; pure data container.
- **Study notes:** Match units (`Time` in ns per GStreamer conventions).

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/FlowCombiner.cs`
- **Purpose:** Wrapper for `GstFlowCombiner` helper (merge per-pad flow results).
- **Important symbols/config:** Lifecycle (`New`, `Ref`, `Unref`, `Clear`, `Reset`), pad registration (`AddPad`, `RemovePad`), updates (`UpdateFlow`, `UpdatePadFlow`), boxed `GLib.Value` conversions.
- **Dependencies & integration role:** Utility for multi-pad elements to produce consistent global `FlowReturn`.
- **Risks:** Struct representation of refcounted native object is unusual; accidental copies may cause ref/unref misuse.
- **Study notes:** Prefer single owner pattern; audit copy sites.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/Global.cs`
- **Purpose:** Static wrapper for typefinding helper functions.
- **Important symbols/config:** `TypeFindHelper*` overloads for pad/buffer/data/range/extension/caps; returns `Gst.Caps` + `TypeFindProbability`; factory listing.
- **Dependencies & integration role:** Bridges managed callers to native typefinding pipeline logic and optional user-supplied range callback.
- **Risks:** String marshalling and callback lifetime; overloads can hide `obj`/`parent` context usage.
- **Study notes:** Choose `_full` variants when `FlowReturn` diagnostics are needed.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/Gst.BaseSharp.CollectDataDestroyNotifyNative.cs`
- **Purpose:** Native delegate + invoker/wrapper glue for `CollectDataDestroyNotify`.
- **Important symbols/config:** `CollectDataDestroyNotifyNative`, invoker converts managed struct to native ptr, wrapper `PersistUntilCalled`.
- **Dependencies & integration role:** Used by `CollectPads.AddPad` destroy-notify interop.
- **Risks:** Missing persistence can GC delegate prematurely; finalizer-based notify path is nondeterministic.
- **Study notes:** Confirm every registration path pins wrapper when callback may occur later.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/Gst.BaseSharp.CollectPadsBufferFunctionNative.cs`
- **Purpose:** Interop glue for `CollectPadsBufferFunction`.
- **Important symbols/config:** native signature includes `user_data`; wrapper maps `IntPtr` to managed objects and converts `FlowReturn`.
- **Dependencies & integration role:** Called by `CollectPads.BufferFunction` setter.
- **Risks:** `buffer.Owned = false` in invoker path + wrapper using `GetOpaque(..., true)` can be ownership-sensitive.
- **Study notes:** Validate whether callback receives borrowed or owned buffer for each direction.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/Gst.BaseSharp.CollectPadsClipFunctionNative.cs`
- **Purpose:** Interop glue for clip callback with out-buffer.
- **Important symbols/config:** `CollectPadsClipFunctionNative(..., out IntPtr outbuffer, ...)`; wrapper marshals out buffer handle.
- **Dependencies & integration role:** Backs `CollectPads.ClipFunction`.
- **Risks:** In/out buffer lifetime correctness is critical.
- **Study notes:** Confirm out buffer refcount expectations before returning managed-created buffers.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/Gst.BaseSharp.CollectPadsCompareFunctionNative.cs`
- **Purpose:** Interop glue for comparator callback.
- **Important symbols/config:** marshals two `CollectData` structs and timestamps.
- **Dependencies & integration role:** Backs `CollectPads.CompareFunction`.
- **Risks:** Frequent marshal allocations in comparator hot path.
- **Study notes:** Keep comparator simple to limit interop overhead.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/Gst.BaseSharp.CollectPadsEventFunctionNative.cs`
- **Purpose:** Interop glue for event callback.
- **Important symbols/config:** bool-return native delegate; wrapper exception path returns `false` on handled exception.
- **Dependencies & integration role:** Used by `CollectPads.EventFunction`.
- **Risks:** Exception-to-false fallback may hide logic bugs and alter event flow.
- **Study notes:** Instrument callback failures if behavior seems inconsistent.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/Gst.BaseSharp.CollectPadsFlushFunctionNative.cs`
- **Purpose:** Interop glue for flush callback.
- **Important symbols/config:** void delegate with user data; wrapper supports `PersistUntilCalled`.
- **Dependencies & integration role:** Used by `CollectPads.FlushFunction`.
- **Risks:** Flush callback ordering with queue state changes can race.
- **Study notes:** Keep callback idempotent.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/Gst.BaseSharp.CollectPadsFunctionNative.cs`
- **Purpose:** Interop glue for main collectpads processing function.
- **Important symbols/config:** maps native int to `Gst.FlowReturn`.
- **Dependencies & integration role:** Used by `CollectPads.Function`.
- **Risks:** Exception path escalates via `RaiseUnhandledException(..., true)` (fatal semantics).
- **Study notes:** Avoid throwing from managed callback.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/Gst.BaseSharp.CollectPadsQueryFunctionNative.cs`
- **Purpose:** Interop glue for query callback.
- **Important symbols/config:** bool-return mapping; marshals `CollectData` + `Gst.Query`.
- **Dependencies & integration role:** Used by `CollectPads.QueryFunction`.
- **Risks:** Exception fallback returns `false`, potentially breaking negotiation.
- **Study notes:** Prefer explicit negative answers over exceptions.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/Gst.BaseSharp.DataQueueCheckFullFunctionNative.cs`
- **Purpose:** Interop glue for queue fullness policy callback.
- **Important symbols/config:** passes queue metrics + user data.
- **Dependencies & integration role:** Supports custom queue control logic.
- **Risks:** Managed callback exceptions collapse to `false`; may unintentionally disable full-state detection.
- **Study notes:** Add defensive checks in policy callback.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/Gst.BaseSharp.DataQueueEmptyCallbackNative.cs`
- **Purpose:** Interop glue for empty callback.
- **Important symbols/config:** native void delegate, wrapper with optional pinning.
- **Dependencies & integration role:** Connects native queue events to managed delegate.
- **Risks:** Silent exception swallowing via GLib handler can obscure issues.
- **Study notes:** Keep callback side effects observable (logging/metrics).

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/Gst.BaseSharp.DataQueueFullCallbackNative.cs`
- **Purpose:** Interop glue for full callback.
- **Important symbols/config:** mirror of empty callback wrapper for full condition.
- **Dependencies & integration role:** Completes queue pressure signal bridge.
- **Risks:** Same GC pinning and exception-visibility concerns.
- **Study notes:** Validate full/empty transition behavior under stress tests.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/Gst.BaseSharp.TypeFindHelperGetRangeFunctionNative.cs`
- **Purpose:** Interop glue for range-based typefind callback.
- **Important symbols/config:** callback signature `(obj,parent,offset,length,out buffer) -> FlowReturn`.
- **Dependencies & integration role:** Used by `Global.TypeFindHelperGetRange*`.
- **Risks:** Must return buffers with correct ownership/refcount; exceptions are treated as fatal.
- **Study notes:** Implement callback to avoid unnecessary allocations for many small range requests.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/PushSrc.cs`
- **Purpose:** Binding for `GstPushSrc` (push-mode source base class) with subclassable production hooks.
- **Important symbols/config:** overridable vfuncs `OnCreate(ref Buffer)`, `OnAlloc(out Buffer)`, `OnFill(Buffer)`; class ABI for vfunc pointers; `gst_push_src_get_type`.
- **Dependencies & integration role:** Inherits `BaseSrc`; key base for managed source elements that actively push buffers.
- **Risks:** Mixed ownership in `ref/out` buffer marshalling; vfunc override mistakes can stall source task.
- **Study notes:** Decide one production model (`Create` vs `Alloc`+`Fill`) and keep flow-return handling precise.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/QueueArray.cs`
- **Purpose:** Obsolete opaque wrapper for queue-array helper.
- **Important symbols/config:** only exposed method `PushTailStruct(IntPtr)`.
- **Dependencies & integration role:** Thin legacy interop to `gst_queue_array_push_tail_struct`.
- **Risks:** Minimal API surface and obsolescence suggest avoid new use.
- **Study notes:** Prefer modern queue abstractions (`DataQueue`, etc.).

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/SamplesSelectedHandler.cs`
- **Purpose:** Signal delegate/args wrapper for sample-selection notifications.
- **Important symbols/config:** args expose `Segment`, `Pts`, `Dts`, `Duration`, `Info`.
- **Dependencies & integration role:** Typed bridge from GLib signal args to managed event handlers.
- **Risks:** Relies on fixed positional argument mapping from native signal emission.
- **Study notes:** Confirm timestamp units and optionality of `Info` structure at call sites.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/TypeFindData.cs`
- **Purpose:** Opaque handle type for typefind data structures.
- **Important symbols/config:** constructor from raw pointer; empty ABI descriptor.
- **Dependencies & integration role:** Placeholder wrapper for APIs expecting `GstTypeFindData*`.
- **Risks:** No safe managed API around internals; direct handle misuse possible.
- **Study notes:** Use only through higher-level typefind helpers where possible.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/TypeFindHelperGetRangeFunction.cs`
- **Purpose:** Managed delegate signature for range-based typefinding callback.
- **Important symbols/config:** `(obj, parent, offset, length, out buffer) -> Gst.FlowReturn`.
- **Dependencies & integration role:** Consumed by `Global.TypeFindHelperGetRange*` and native wrapper glue.
- **Risks:** Callback performance and buffer ownership directly affect typefind reliability.
- **Study notes:** Ensure deterministic return codes (`Ok`, `Eos`, `Error`) aligned with requested ranges.

