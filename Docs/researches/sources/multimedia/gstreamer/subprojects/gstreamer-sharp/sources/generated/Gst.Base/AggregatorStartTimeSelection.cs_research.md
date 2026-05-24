# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/AggregatorStartTimeSelection.cs

Source group: `group-025185-7e0f62dbf7de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/Adapter.cs`
- **Purpose:** Managed wrapper for `GstAdapter` queue-like byte aggregation utilities in `gstbase`.
- **Important symbols/config:** `Adapter` ctor (`gst_adapter_new`), availability (`Available`, `AvailableFast`), data extraction (`CopyBytes`, `GetBuffer*`, `TakeBuffer*`, `GetList`/`TakeList`), timestamp/discont helpers (`PrevPts`, `PrevDts`, `*AtDiscont`), scan helpers (`MaskedScanUint32*`), mutation (`Push`, `Flush`, `Clear`, `Unmap`).
- **Dependencies:** `gstbase-1.0-0.dll`, `GLib.Object`, `GLib.Opaque`, `GLib.Marshaller`, `Gst.Buffer`, `Gst.BufferList`, `Gst.Structure`.
- **Integration role:** Low-level buffering primitive used by parsers/demux-like logic to accumulate partial input and emit aligned chunks.
- **Risks:** Ownership toggling (`buf.Owned = false`) is easy to misuse; pointer-to-`long` conversion in `MaskedScanUint32*` is platform-sensitive; `GetList`/`TakeList` marshalling correctness depends on native list lifetime.
- **Study notes:** Compare `Get*` vs `Take*` semantics carefully (peek vs consume); verify when `Unmap` is required in native API usage.

## `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/Aggregator.cs`
- **Purpose:** Binding for `GstAggregator`, the base class for multi-input synchronization/mixing elements.
- **Important symbols/config:** Properties (`EmitSignals`, `Latency`, `MinUpstreamLatency`, `StartTime`, `StartTimeSelection`, `ForceLive`, `IgnoreInactivePads`), `Srcpad` field access, large virtual method surface (`OnAggregate`, `OnSinkEvent`, `OnSrcQuery`, `OnUpdateSrcCaps`, allocation/caps negotiation hooks), signal `samples-selected`, helpers (`FinishBuffer*`, `PeekNextSample`, `SetLatency`, `SrcCaps`, `UpdateSegment`).
- **Dependencies:** `Gst.Element` inheritance, `AggregatorPad`, `Gst.Query/Event/Caps/Segment/Sample/Buffer/List`, GLib signal/virtual override infrastructure, ABI field maps.
- **Integration role:** Main extension point for custom aggregators; mediates pad event/query flow, caps negotiation, output timing, and output buffer finalization.
- **Risks:** Very high ABI-coupling via `class_abi` offsets; many null-sensitive paths call `.Owned` before null checks in some methods; virtual-to-native callback plumbing can break on signature/ownership mismatch.
- **Study notes:** Focus first on lifecycle callbacks (`Start/Stop/Aggregate`) and caps/allocation callbacks, then event/query hooks.

## `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/AggregatorPad.cs`
- **Purpose:** Wrapper for `GstAggregatorPad`, per-input pad state/queue handling for `Aggregator`.
- **Important symbols/config:** Queue-level properties (`CurrentLevelBuffers/Bytes/Time`, `EmitSignals`), `Segment` field access, signal `buffer-consumed`, virtual hooks (`OnFlush`, `OnSkipBuffer`), operations (`DropBuffer`, `HasBuffer`, `IsEos`, `IsInactive`, `PeekBuffer`, `PopBuffer`).
- **Dependencies:** `Gst.Pad` base class, `Gst.Buffer`, `Aggregator`, GLib signal/ABI support.
- **Integration role:** Per-pad control point used by aggregator subclasses to inspect/consume/drop pending buffers and react to pad-level flushing/skip decisions.
- **Risks:** ABI alignment struct for `segment` is fragile across native layout changes; buffer ownership semantics from `Peek`/`Pop` need strict handling.
- **Study notes:** Trace interaction with `Aggregator.OnPeekNextSample` and `OnProposeAllocation` for end-to-end pad behavior.

## `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/AggregatorStartTimeSelection.cs`
- **Purpose:** Enum binding for aggregator start-time policy.
- **Important symbols/config:** `AggregatorStartTimeSelection` values: `Zero`, `First`, `Set`, `Now`; GType bridge via `gst_aggregator_start_time_selection_get_type`.
- **Dependencies:** GLib type system, `gstbase-1.0-0.dll`.
- **Integration role:** Used by `Aggregator.StartTimeSelection` property to control output timeline origin behavior.
- **Risks:** Minimal; correctness depends on enum value parity with native constants.
- **Study notes:** Check how each policy affects latency and clock sync in aggregator subclasses.

## `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/BaseParse.cs`
- **Purpose:** Binding for `GstBaseParse`, base class for frame-based parser elements.
- **Important symbols/config:** Properties (`DisableClip`, `DisablePassthrough`), exposed fields (`Sinkpad`, `Srcpad`, `Flags`, `Segment`), parser virtuals (`OnHandleFrame`, `OnSetSinkCaps`, `OnDetect`, `OnPrePushFrame`, event/query/convert hooks), helper API (`FinishFrame`, `PushFrame`, `Drain`, `SetFrameRate`, `SetDuration`, `MinFrameSize`, `Passthrough`, `InferTs`, `PtsInterpolation`, `AddIndexEntry`, `MergeTags`).
- **Dependencies:** `Gst.Element`, `BaseParseFrame`, `BaseParseFrameFlags`, `Gst.Buffer/Caps/Event/Query/TagList/Segment/Format`.
- **Integration role:** Primary subclassing surface for codec/container parsers that transform byte streams into timestamped frames.
- **Risks:** Heavy marshal/unmarshal of `BaseParseFrame` structs and manual native allocations; virtual callbacks depend on ABI offsets; behavior bugs likely if frame size/skip logic is wrong.
- **Study notes:** Understand `OnHandleFrame` contract + `FinishFrame`/`PushFrame` interplay before touching parser implementations.

## `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/BaseParseFrame.cs`
- **Purpose:** Managed struct representation of `GstBaseParseFrame`.
- **Important symbols/config:** Fields `Buffer`, `OutBuffer`, `Flags`, `Offset`, `Overhead`, internal `size`, reserved slots, `_private_flags`; constructors `New(IntPtr)`/`New(buffer, flags, overhead)`, `Init()`, GLib value boxing.
- **Dependencies:** `Gst.Buffer`, `GLib.Opaque`, native functions `gst_base_parse_frame_*`.
- **Integration role:** Data carrier passed through `BaseParse` frame callbacks and helper methods.
- **Risks:** `Equals`/`GetHashCode` call `Buffer.Equals`/`GetHashCode` without null guards (null-ref risk); struct copy semantics can hide ownership/lifetime issues for embedded pointers.
- **Study notes:** Treat as interop struct, not general-purpose value object; avoid relying on equality/hash semantics in managed collections.

## `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/BaseParseFrameFlags.cs`
- **Purpose:** Flags enum for parser frame handling decisions.
- **Important symbols/config:** `NewFrame`, `NoFrame`, `Clip`, `Drop`, `Queue` (`uint` bit flags).
- **Dependencies:** Used by `BaseParseFrame` and parser logic.
- **Integration role:** Encodes parser decisions/control flow for frame lifecycle.
- **Risks:** Low; wrong flag combinations can still produce subtle parser behavior issues.
- **Study notes:** Map each flag to native parser state transitions when debugging parser output anomalies.

## `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/BaseSink.cs`
- **Purpose:** Binding for `GstBaseSink`, base class for terminal rendering/output elements.
- **Important symbols/config:** Runtime properties (`Sync`, `Async`, `Qos`, `MaxLateness`, `RenderDelay`, `ProcessingDeadline`, `ThrottleTime`, `TsOffset`, `Blocksize`, `LastSample`, etc.), exposed internal fields (`Sinkpad`, `PadMode`, preroll state flags/locks, `Segment`), virtuals for caps/events/queries/start-stop/unlock/preroll/render (buffer and buffer-list variants), helper APIs (`Wait`, `WaitClock`, `WaitPreroll`, `DoPreroll`, latency query, toggles for async/qos/last-sample).
- **Dependencies:** `Gst.Element`, `Gst.Buffer/List/Sample/Caps/Event/Query/ClockReturn`, GLib mutex/cond types, ABI field maps.
- **Integration role:** Core subclass point for audio/video/network sinks, coordinating scheduling, clock sync, preroll, and render path.
- **Risks:** Deep ABI layout dependency for many internal-state getters; thread-related fields (`preroll_lock`, `preroll_cond`) expose low-level state that can be misused; ownership toggles on buffers/lists require discipline.
- **Study notes:** Start with timing path (`GetTimes` + `Wait*` + `Render`) and state lifecycle (`Start/Stop/Unlock`) for debugging sink stalls.

## `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/BaseSrc.cs`
- **Purpose:** Binding for `GstBaseSrc`, base class for source elements producing buffers.
- **Important symbols/config:** Source properties (`AutomaticEos`, `Blocksize`, `DoTimestamp`, `NumBuffers`, `Typefind`, `Live`, `Async`, `Format`, `DynamicSize`), exposed internal fields (`Srcpad`, live locks/conds, segment state, pending seek), virtuals for caps negotiation, seek handling, allocation/creation/fill, query/event, lifecycle and unlock, helper APIs (`SetCaps`, `NewSegment`, `PushSegment`, `StartWait/StartComplete`, `SubmitBufferList`, latency query).
- **Dependencies:** `Gst.Element`, `Gst.Buffer/List/Caps/Event/Query/Segment/Allocator/BufferPool`, GLib threading primitives, ABI metadata.
- **Integration role:** Main extension surface for file/network/device sources, including push/pull mode behavior and seekable/random-access handling.
- **Risks:** Interop ownership and out/ref buffer marshaling in `Create/Alloc/Fill`; internal field exposure tightly coupled to native layout; deprecated API (`NewSeamlessSegment`) still present.
- **Study notes:** For subclass behavior, prioritize `OnCreate`/`OnAlloc`/`OnFill` contract and seek path (`PrepareSeekSegment` + `DoSeek`).

## `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Base/BaseSrcFlags.cs`
- **Purpose:** Flags enum for `BaseSrc` state bits.
- **Important symbols/config:** `Starting`, `Started`, `Last` bit values.
- **Dependencies:** Associated with base source state/flags (likely via element flags handling).
- **Integration role:** Represents source lifecycle status bits in low-level state handling.
- **Risks:** Low in wrapper itself; semantic misuse possible if interpreted as generic app-level states.
- **Study notes:** Use alongside `BaseSrc` lifecycle callbacks/state fields when inspecting startup races.

