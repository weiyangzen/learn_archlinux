# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/Gst.AppSharp.AppSinkProposeAllocationCallbackNative.cs

Source group: `group-025182-bb28a44436f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/AppLeakyType.cs`
- Purpose: exposes GStreamer app queue leak policy as a managed enum.
- Important symbols/config: `AppLeakyType` (`None`, `Upstream`, `Downstream`), `AppLeakyTypeGType`, `[GLib.GType]`.
- Dependencies: `gstapp-1.0-0.dll`, `GLib.GType`.
- Integration role: shared property type used by `AppSink.LeakyType` and `AppSrc.LeakyType`.
- Risks: enum/native ABI mismatch would silently map to wrong behavior.
- Study notes: generated type-mapping shim; do not hand-edit.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/AppSink.cs`
- Purpose: main managed wrapper for `GstAppSink`, including properties, pull APIs, and signal/virtual-method bridging.
- Important symbols/config: properties like `Caps`, `EmitSignals`, `LeakyType`, `Max*`, `WaitOnEos`; methods `PullSample/TryPullSample`, `PullObject`; events `NewSample`, `NewPreroll`, `TryPull*`, `ProposeAllocation`; ABI maps `class_abi`/`abi_info`.
- Dependencies: `Gst.Base.BaseSink`, `Gst.IURIHandler`, `GLib` signal/value machinery, `gstapp-1.0-0.dll`, `gstreamer-1.0-0.dll`.
- Integration role: core consumer-side app integration point for pulling buffers/samples from pipeline into C# code.
- Risks: callback lifetime/GC issues, ownership flags around `Opaque` objects, unsafe vfunc pointer offsets (`class_abi`) are ABI-fragile.
- Study notes: distinguish “signal events” vs direct pull methods; check ownership (`OwnedCopy`, `GetOpaque(..., true/false)`) when debugging leaks/crashes.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/AppSinkCallbacks.cs`
- Purpose: managed struct mirror of native `GstAppSinkCallbacks`.
- Important symbols/config: function pointer fields `_eos`, `_new_preroll`, `_new_sample`, `_new_event`, `_propose_allocation`, reserved padding.
- Dependencies: `System.Runtime.InteropServices`, GLib pointer type semantics.
- Integration role: lower-level callback bundle representation (parallel to simple-callback wrapper path).
- Risks: equality/hash ignore reserved fields and assume raw pointer identity; misuse can hide callback differences.
- Study notes: mostly interop storage, not high-level API surface.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/AppSinkEosCallback.cs`
- Purpose: delegate type for AppSink EOS callback.
- Important symbols/config: `delegate void AppSinkEosCallback(AppSink appsink)`.
- Dependencies: `Gst.App.AppSink`.
- Integration role: used by simple callback setter/wrappers.
- Risks: callback exceptions propagate through wrapper policy.
- Study notes: signature mirrors native callback semantics without user-data arg.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/AppSinkNewEventCallback.cs`
- Purpose: delegate type for “new event” callback decision.
- Important symbols/config: `delegate bool AppSinkNewEventCallback(AppSink appsink)`.
- Dependencies: `Gst.App.AppSink`.
- Integration role: plugged into `AppSinkSimpleCallbacks.NewEvent`.
- Risks: boolean return affects pipeline behavior; wrong return can drop/accept unexpectedly.
- Study notes: treat as control-path callback, not notification only.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/AppSinkNewPrerollCallback.cs`
- Purpose: delegate for preroll callback.
- Important symbols/config: returns `Gst.FlowReturn`.
- Dependencies: `Gst.FlowReturn`, `AppSink`.
- Integration role: drives preroll flow control when using callbacks.
- Risks: incorrect `FlowReturn` can stall or error stream.
- Study notes: semantics align with GStreamer flow contract.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/AppSinkNewSampleCallback.cs`
- Purpose: delegate for new-sample callback.
- Important symbols/config: returns `Gst.FlowReturn`.
- Dependencies: `Gst.FlowReturn`, `AppSink`.
- Integration role: callback-based sample handling path.
- Risks: return misuse affects backpressure and downstream state.
- Study notes: compare with event-based `NewSample` signal flow.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/AppSinkProposeAllocationCallback.cs`
- Purpose: delegate for allocation-query negotiation.
- Important symbols/config: `bool AppSinkProposeAllocationCallback(AppSink, Gst.Query)`.
- Dependencies: `Gst.Query`.
- Integration role: callback hook to influence buffer allocation strategy.
- Risks: bad query handling can degrade performance or break negotiation.
- Study notes: this is an advanced optimization/control hook.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/AppSinkSimpleCallbacks.cs`
- Purpose: high-level managed API to create/ref/unref/set native app sink simple callbacks.
- Important symbols/config: `New()`, `Ref()`, `Unref()`, setters `Eos/NewEvent/NewPreroll/NewSample/ProposeAllocation`.
- Dependencies: `gstapp-1.0-0.dll`, `Gst.AppSharp.*Wrapper` types, `GCHandle`, `GLib.DestroyNotify`.
- Integration role: ergonomic callback registration alternative to virtual overrides/signals.
- Risks: GCHandle lifecycle and destroy-notify correctness are critical; struct copy semantics can confuse ownership.
- Study notes: watch pattern of marshalling struct to temporary native memory then `ReadNative` back.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/AppSrc.cs`
- Purpose: main managed wrapper for `GstAppSrc`, including push APIs, flow control, and signal/vfunc bridge.
- Important symbols/config: properties `Caps`, `Block`, `Format`, `IsLive`, `LeakyType`, `StreamType`, queue/latency fields; methods `PushBuffer/PushSample/PushBufferList`, `EndOfStream`, `SetLatency`; events `NeedData`, `EnoughData`, `SeekData`, push-related signals; ABI maps.
- Dependencies: `Gst.Base.BaseSrc`, `Gst.IURIHandler`, `GLib`, `gstapp-1.0-0.dll`, `gstreamer-1.0-0.dll`.
- Integration role: core producer-side entry point to feed app-generated data into a GStreamer pipeline.
- Risks: ownership toggles (`buffer.Owned = false`) can cause leaks/UAF if misunderstood; unsafe vfunc offsets ABI-sensitive; callback exceptions may terminate flow.
- Study notes: understand backpressure loop (`NeedData`/`EnoughData`) and flow return handling first.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/AppSrcCallbacks.cs`
- Purpose: managed struct mirror of native `GstAppSrcCallbacks`.
- Important symbols/config: pointer fields `_need_data`, `_enough_data`, `_seek_data`, reserved slots.
- Dependencies: interop marshaling APIs.
- Integration role: low-level callback table representation.
- Risks: pointer identity equality only; no safety around invalid function pointers.
- Study notes: mainly ABI container, less used directly in high-level C#.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/AppSrcEnoughDataCallback.cs`
- Purpose: delegate definition for enough-data notification.
- Important symbols/config: `void AppSrcEnoughDataCallback(AppSrc appsrc)`.
- Dependencies: `AppSrc`.
- Integration role: used in simple callback registration.
- Risks: slow handlers can block data path.
- Study notes: event means producer should pause pushing.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/AppSrcNeedDataCallback.cs`
- Purpose: delegate for need-data requests.
- Important symbols/config: includes requested `uint length`.
- Dependencies: `AppSrc`.
- Integration role: primary producer trigger in callback mode.
- Risks: ignoring `length` may hurt throughput/latency tuning.
- Study notes: invoked under pressure; keep handler lightweight.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/AppSrcSeekDataCallback.cs`
- Purpose: delegate for random/seekable source reposition requests.
- Important symbols/config: returns `bool`, takes `ulong offset`.
- Dependencies: `AppSrc`.
- Integration role: required for seekable/random-access appsrc behaviors.
- Risks: wrong return/offset handling breaks seeking semantics.
- Study notes: pair with `StreamType`/`Format` configuration.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/AppSrcSimpleCallbacks.cs`
- Purpose: managed helper for appsrc simple callback object lifecycle and callback setters.
- Important symbols/config: `New/Ref/Unref`, setters `EnoughData`, `NeedData`, `SeekData`.
- Dependencies: `gstapp-1.0-0.dll`, `Gst.AppSharp.*Wrapper`, `GCHandle`, `DestroyNotify`.
- Integration role: callback-based producer control without subclassing.
- Risks: same lifetime hazards as app sink simple callbacks; struct marshalling copies may surprise.
- Study notes: verify callback persistence and cleanup in long-running pipelines.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/AppStreamType.cs`
- Purpose: managed enum for appsrc stream capability semantics.
- Important symbols/config: `Stream`, `Seekable`, `RandomAccess`; GType accessor.
- Dependencies: `gstapp-1.0-0.dll`, GLib type system.
- Integration role: used by `AppSrc.StreamType` property.
- Risks: wrong type selection impacts seek handling expectations.
- Study notes: fundamental for matching source capabilities to pipeline behavior.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/Constants.cs`
- Purpose: placeholder partial class for constants in this namespace.
- Important symbols/config: currently empty `Constants`.
- Dependencies: none beyond namespace scaffolding.
- Integration role: extension point for generated/handwritten constants.
- Risks: none currently.
- Study notes: treat as generator artifact placeholder.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/EndOfStreamEventHandler.cs`
- Purpose: signal delegate + args class for appsrc end-of-stream signal event model.
- Important symbols/config: `EndOfStreamEventHandler`, empty `EndOfStreamEventArgs`.
- Dependencies: `GLib.SignalArgs`.
- Integration role: typed event API layer over GLib signals.
- Risks: no payload in args; context must come from sender state.
- Study notes: separate from `AppSrc.EndOfStream()` method call.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/Global.cs`
- Purpose: placeholder partial class for namespace-level global helpers.
- Important symbols/config: empty `Global`.
- Dependencies: none meaningful here.
- Integration role: generated extension hook.
- Risks: none in current form.
- Study notes: no runtime behavior in this file.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/Gst.AppSharp.AppSinkEosCallbackNative.cs`
- Purpose: native delegate + invoker/wrapper translating between unmanaged EOS callback and managed delegate.
- Important symbols/config: `AppSinkEosCallbackNative`, `Invoker.Handler`, `Wrapper.NativeCallback`, `PersistUntilCalled`.
- Dependencies: `GCHandle`, `GLib.ExceptionManager`, `DestroyNotify`.
- Integration role: core marshalling glue used by `AppSinkSimpleCallbacks`.
- Risks: finalizer-based notify timing is nondeterministic; release-on-call logic sensitive.
- Study notes: wrapper target lookup (`native.Target`) assumes generated delegate ownership path.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/Gst.AppSharp.AppSinkNewEventCallbackNative.cs`
- Purpose: interop glue for bool-returning app sink new-event callback.
- Important symbols/config: `AppSinkNewEventCallbackNative`, wrapper with exception-to-false fallback.
- Dependencies: same GLib/GCHandle interop stack.
- Integration role: bridges managed decision callback into native callback table.
- Risks: exceptions convert to `false`, potentially changing pipeline behavior silently.
- Study notes: bool return path merits focused debugging when events are unexpectedly rejected.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/Gst.AppSharp.AppSinkNewPrerollCallbackNative.cs`
- Purpose: interop wrapper for `FlowReturn` preroll callback.
- Important symbols/config: native int delegate, cast to/from `Gst.FlowReturn`.
- Dependencies: GLib exception manager; GCHandle.
- Integration role: callback marshalling for preroll flow control.
- Risks: exception path rethrows after `RaiseUnhandledException(true)` (fatal semantics).
- Study notes: numeric enum cast correctness is critical across ABI boundaries.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/Gst.AppSharp.AppSinkNewSampleCallbackNative.cs`
- Purpose: interop glue for sample callback with `FlowReturn`.
- Important symbols/config: same pattern as preroll wrapper.
- Dependencies: GLib/GCHandle interop primitives.
- Integration role: enables managed new-sample callback in native callback table.
- Risks: callback lifetime and fatal exception handling.
- Study notes: behavior mirrors preroll wrapper; audit together.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/Gst.AppSharp.AppSinkProposeAllocationCallbackNative.cs`
- Purpose: interop bridge for propose-allocation callback carrying `Gst.Query`.
- Important symbols/config: native signature with `query` pointer and bool result; query marshalled via `GLib.Opaque.GetOpaque(..., false)`.
- Dependencies: query type marshaling, GLib exception handling.
- Integration role: connects managed allocation decision logic to native appsink.
- Risks: wrong query ownership mode can cause misuse; exception fallback returns `false`.
- Study notes: this path is negotiation-sensitive, so failures may appear as perf regressions rather than crashes.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/Gst.AppSharp.AppSrcEnoughDataCallbackNative.cs`
- Purpose: interop wrapper for appsrc enough-data callback.
- Important symbols/config: `AppSrcEnoughDataCallbackNative`, invoker/wrapper lifecycle methods.
- Dependencies: GCHandle, GLib exception manager.
- Integration role: used by `AppSrcSimpleCallbacks.EnoughData`.
- Risks: callback release timing and exception swallowing may hide handler bugs.
- Study notes: enough-data is a backpressure signal; handler reliability matters.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/Gst.AppSharp.AppSrcNeedDataCallbackNative.cs`
- Purpose: interop glue for need-data callback with requested length.
- Important symbols/config: native signature includes `uint length`.
- Dependencies: same callback wrapper infrastructure.
- Integration role: central producer trigger bridge for appsrc callback mode.
- Risks: length mishandling in managed handler can produce unstable throughput.
- Study notes: inspect this path first for starvation/overproduction issues.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/Gst.AppSharp.AppSrcSeekDataCallbackNative.cs`
- Purpose: interop wrapper for appsrc seek callback.
- Important symbols/config: bool-returning native delegate with `ulong offset`.
- Dependencies: GLib exception handling, GCHandle.
- Integration role: enables managed seek support in callback mode.
- Risks: exceptions become `false`, causing seek failures that may look like unsupported seeking.
- Study notes: tie behavior to `AppSrc.StreamType` and upstream pipeline seek requests.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/NeedDataHandler.cs`
- Purpose: typed signal handler API for `need-data` signal.
- Important symbols/config: `NeedDataHandler`, `NeedDataArgs.Length` from `Args[0]`.
- Dependencies: `GLib.SignalArgs`.
- Integration role: event-based alternative to simple callbacks/vfunc override.
- Risks: positional `Args[]` casting can break if signal signature changes.
- Study notes: lightweight generated adapter; data extraction is index-based.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/NewPrerollHandler.cs`
- Purpose: typed signal handler for `new-preroll`.
- Important symbols/config: `NewPrerollHandler`, empty `NewPrerollArgs`.
- Dependencies: `GLib.SignalArgs`.
- Integration role: event hook for appsink preroll notification.
- Risks: lacks payload, so state must be pulled separately.
- Study notes: often paired with `PullPreroll()`.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/NewSampleHandler.cs`
- Purpose: typed signal handler for `new-sample`.
- Important symbols/config: `NewSampleHandler`, empty args type.
- Dependencies: GLib signal framework.
- Integration role: event-side notification when sample available.
- Risks: handler must still pull sample explicitly; forgetting causes queue growth.
- Study notes: coordinate with `EmitSignals` and max-queue settings.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/NewSerializedEventHandler.cs`
- Purpose: typed handler for `new-serialized-event` signal.
- Important symbols/config: delegate + empty args class.
- Dependencies: GLib signal system.
- Integration role: notification hook for serialized downstream events at appsink.
- Risks: no direct payload in args; required object retrieval occurs elsewhere.
- Study notes: advanced/event-level integration point.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/ProposeAllocationHandler.cs`
- Purpose: typed signal handler wrapper for `propose-allocation`.
- Important symbols/config: `ProposeAllocationArgs.Query` from `Args[0]`.
- Dependencies: `Gst.Query`, `GLib.SignalArgs`.
- Integration role: event-oriented access to allocation negotiation.
- Risks: query cast/index assumptions; mishandled query impacts memory strategy.
- Study notes: useful for instrumentation/custom alloc paths.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/PushBufferEventHandler.cs`
- Purpose: typed handler for appsrc `push-buffer` action signal path.
- Important symbols/config: `PushBufferEventArgs.Buffer`.
- Dependencies: `Gst.Buffer`, GLib signal args.
- Integration role: event API around push-buffer signal invocation/handling.
- Risks: buffer ownership/lifetime must be understood externally.
- Study notes: complements direct `AppSrc.PushBuffer()` method.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/PushBufferListEventHandler.cs`
- Purpose: typed handler for `push-buffer-list`.
- Important symbols/config: `PushBufferListEventArgs.BufferList`.
- Dependencies: `Gst.BufferList`.
- Integration role: signal-level interface for batch push path.
- Risks: buffer-list ownership semantics external to this adapter.
- Study notes: helps higher throughput patterns compared to single buffer push.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/PushSampleEventHandler.cs`
- Purpose: typed handler for `push-sample`.
- Important symbols/config: `PushSampleEventArgs.Sample`.
- Dependencies: `Gst.Sample`.
- Integration role: signal wrapper for sample-based appsrc input.
- Risks: sample/caps/timestamps consistency required but not validated here.
- Study notes: convenient when application naturally produces `Gst.Sample`.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/SeekDataHandler.cs`
- Purpose: typed handler for `seek-data` signal.
- Important symbols/config: `SeekDataArgs.Offset`.
- Dependencies: GLib signal args.
- Integration role: event-model callback for seek requests on appsrc.
- Risks: offset extraction is positional cast; errors propagate as broken seeking.
- Study notes: pair with seekable stream-type config.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/TryPullObjectEventHandler.cs`
- Purpose: typed handler for `try-pull-object` signal.
- Important symbols/config: timeout argument from `Args[0]`.
- Dependencies: GLib signal args.
- Integration role: event bridge for timed pull-object path on appsink.
- Risks: timeout unit/semantics must be known by caller; no strong typing beyond `ulong`.
- Study notes: complements direct `TryPullObject(timeout)` API.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/TryPullPrerollEventHandler.cs`
- Purpose: typed handler for `try-pull-preroll` signal.
- Important symbols/config: `TryPullPrerollEventArgs.Timeout`.
- Dependencies: GLib signal args.
- Integration role: signal-level timed preroll pull interface.
- Risks: missing payload beyond timeout; actual sample retrieval is elsewhere.
- Study notes: mirrors direct timed pull method behavior.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.App/TryPullSampleEventHandler.cs`
- Purpose: typed handler for `try-pull-sample` signal.
- Important symbols/config: `TryPullSampleEventArgs.Timeout`.
- Dependencies: GLib signal args.
- Integration role: event adapter for timed sample pull signal.
- Risks: timeout misuse can create blocking/perf issues.
- Study notes: often easier to reason about direct `TryPullSample()` than signal form for app logic.

