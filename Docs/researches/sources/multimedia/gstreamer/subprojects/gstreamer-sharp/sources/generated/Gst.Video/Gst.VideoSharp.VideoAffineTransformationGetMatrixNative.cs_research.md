# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/Gst.VideoSharp.VideoAffineTransformationGetMatrixNative.cs

Source group: `group-025198-f4e65f8b3170`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/AncillaryMeta.cs`
- **Purpose:** C# struct binding for `GstAncillaryMeta` (video ancillary data metadata attached to `Gst.Buffer`).
- **Important symbols/configuration:** `AncillaryMeta` fields (`Field`, `Line`, `DID`, `DataCount`, `Checksum`), `Info` (`gst_ancillary_meta_get_info`), `New(IntPtr)`.
- **Dependencies:** `Gst.Meta`, `Gst.MetaInfo`, `AncillaryMetaField`, `Marshal.PtrToStructure`, `gstvideo-1.0-0.dll`.
- **Integration role:** Used by higher-level APIs (notably `Global.BufferAddAncillaryMeta`) to add/read ANC payload metadata in video pipelines.
- **Risks:** `Data` declared with `SizeConst=0` (flexible native payload not safely represented as fixed managed array); `Equals`/`GetHashCode` on arrays are reference-based, not content-based.
- **Study notes:** Verify native `GstAncillaryMeta` layout and expected data ownership before relying on `Data` field contents.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/AncillaryMetaField.cs`
- **Purpose:** Enum binding for ANC field selector (progressive/interlaced-first/interlaced-second).
- **Important symbols/configuration:** `AncillaryMetaField`, `AncillaryMetaFieldGType`, `gst_ancillary_meta_field_get_type`.
- **Dependencies:** GLib GType system, `gstvideo-1.0-0.dll`.
- **Integration role:** Typed interpretation of `AncillaryMeta.Field`.
- **Risks:** Numeric values are protocol/ABI-sensitive.
- **Study notes:** Cross-check against installed GStreamer headers if interlace handling logic is critical.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/ColorBalanceAdapter.cs`
- **Purpose:** GInterface adapter exposing `GstColorBalance` to managed code and implementors.
- **Important symbols/configuration:** `GstColorBalanceInterface` vfunc table, callbacks (`ListChannels_cb`, `SetValue_cb`, `GetValue_cb`, `GetBalanceType_cb`), signal `value-changed`, wrapper methods `GetValue/ListChannels/SetValue`.
- **Dependencies:** `GLib.GInterfaceAdapter`, `IColorBalance`, `IColorBalanceImplementor`, `Gst.Video.ColorBalanceChannel`, native `gst_color_balance_*`.
- **Integration role:** Bridges managed implementations and native callers for color controls in sinks/elements.
- **Risks:** Interface init via fixed `class_offset = 2 * IntPtr.Size` is ABI-fragile; callback exception behavior can terminate flow; list marshaling allocates twice in `ListChannels_cb`.
- **Study notes:** Review ownership/lifetime semantics of channel lists and signal handlers when debugging leaks/crashes.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/ColorBalanceChannel.cs`
- **Purpose:** Managed wrapper for `GstColorBalanceChannel` object and class virtual signal behavior.
- **Important symbols/configuration:** Properties via ABI offsets (`Label`, `MinValue`, `MaxValue`), `ValueChanged` signal and override path, `abi_info`/`class_abi`.
- **Dependencies:** `GLib.Object`, ABI field offset helpers, native `gst_color_balance_channel_get_type`.
- **Integration role:** Represents per-channel controls used by `IColorBalance`.
- **Risks:** Direct field-offset reads are sensitive to ABI drift; override wiring with unmanaged function pointers can break with incompatible class layouts.
- **Study notes:** Treat this as low-level binding glue; validate against exact GStreamer version.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/ColorBalanceType.cs`
- **Purpose:** Enum binding for color balance implementation type (`Hardware`, `Software`).
- **Important symbols/configuration:** `ColorBalanceType`, `ColorBalanceTypeGType`.
- **Dependencies:** GLib GType registration.
- **Integration role:** Returned by `ColorBalanceAdapter.BalanceType`.
- **Risks:** None beyond version enum drift.
- **Study notes:** Useful for capability/UX decisions around controllability.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/Constants.cs`
- **Purpose:** Constant string/int mirror of many `gst-video` macros/options/features.
- **Important symbols/configuration:** Buffer pool options, caps features, colorimetry strings, converter option keys, format lists, dimension/range constants.
- **Dependencies:** None runtime besides consumer code.
- **Integration role:** Avoids magic strings for caps/structure/config manipulation.
- **Risks:** Constants can become stale across GStreamer upgrades; typo-risk in generated long format strings propagates silently.
- **Study notes:** Prefer these constants over hand-typed keys in application code.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/Global.cs`
- **Purpose:** Large static P/Invoke surface for free functions in `gstvideo`.
- **Important symbols/configuration:** Metadata add/get functions, navigation event/query/message builders/parsers, video format/color/HDR helpers, conversion helpers, DMA-DRM helpers, frame map utilities.
- **Dependencies:** Heavy use of `Gst.*`, `GLib.Marshaller`, wrapper delegates in `Gst.VideoSharp`, `gstvideo-1.0-0.dll`.
- **Integration role:** Central entrypoint for functional APIs not tied to single object classes.
- **Risks:** Ownership flags (`Owned = false`) and manual alloc/free patterns are error-prone; some signatures marshal scalar where native may expect pointer/buffer in other APIs; very broad surface increases maintenance risk.
- **Study notes:** When debugging interop issues, start by validating each method’s native signature against headers and checking ownership transitions.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/Gst.VideoSharp.VideoAffineTransformationGetMatrixNative.cs`
- **Purpose:** Native/managed delegate bridge for `VideoAffineTransformationGetMatrix` callbacks.
- **Important symbols/configuration:** `VideoAffineTransformationGetMatrixNative`, invoker/wrapper, `PersistUntilCalled`.
- **Dependencies:** `Gst.Video.VideoAffineTransformationMeta`, GCHandle lifetime management.
- **Integration role:** Enables passing managed matrix-callbacks to native side.
- **Risks:** Delegate uses `float matrix` scalar, which may be suspicious if native expects matrix buffer/array; callback lifetime depends on explicit persistence.
- **Study notes:** Verify callback signature against C API before production use.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/Gst.VideoSharp.VideoConvertSampleCallbackNative.cs`
- **Purpose:** Bridge for async sample conversion completion callbacks.
- **Important symbols/configuration:** `VideoConvertSampleCallbackNative(sample,error,user_data)`, wrapper maps sample to `Gst.Sample`.
- **Dependencies:** `Gst.Sample`, `GLib.Opaque.GetOpaque`, GCHandle release strategy.
- **Integration role:** Used by `Global.VideoConvertSampleAsync`.
- **Risks:** Error is passed as raw `IntPtr`; caller must decode correctly; lifetime leaks possible if callback not triggered.
- **Study notes:** Confirm async completion always fires or ensure cleanup path.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/Gst.VideoSharp.VideoFormatPackNative.cs`
- **Purpose:** Bridge for custom pixel pack callbacks.
- **Important symbols/configuration:** `VideoFormatPackNative`, invoker/wrapper.
- **Dependencies:** `VideoFormatInfo`, `VideoPackFlags`, `VideoChromaSite`.
- **Integration role:** Supports custom packing hooks in format handling.
- **Risks:** Invoker passes `__data` into native callback argument slot named `data` (potential mismatch); pointer-heavy callback contracts are fragile.
- **Study notes:** Recheck generated parameter mapping before using custom packers.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/Gst.VideoSharp.VideoFormatUnpackNative.cs`
- **Purpose:** Bridge for custom pixel unpack callbacks.
- **Important symbols/configuration:** `VideoFormatUnpackNative`, invoker/wrapper.
- **Dependencies:** Same interop stack as pack bridge.
- **Integration role:** Complements pack callbacks for unpack path.
- **Risks:** Similar potential arg-mapping issue (`__data` substitution) and pointer contract fragility.
- **Study notes:** Validate with native test callback to ensure arg routing is correct.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/Gst.VideoSharp.VideoGLTextureUploadNative.cs`
- **Purpose:** Bridge for GL texture upload callback metadata.
- **Important symbols/configuration:** `VideoGLTextureUploadNative`, wrapper invoking managed delegate with `VideoGLTextureUploadMeta`.
- **Dependencies:** `Gst.Video.VideoGLTextureUploadMeta`, GCHandle pinning pattern.
- **Integration role:** Used when attaching GL texture upload meta via `Global.BufferAddVideoGlTextureUploadMeta`.
- **Risks:** Callback lifetime/pinning errors can crash under async GL usage.
- **Study notes:** Ensure managed delegate persistence for delayed native invocation.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/IColorBalance.cs`
- **Purpose:** Managed interface contracts for color balance consumer and implementor sides.
- **Important symbols/configuration:** `IColorBalance`, `IColorBalanceImplementor`, `ValueChangedEvent`, `BalanceType`, `ListChannels/GetValue/SetValue`.
- **Dependencies:** `GLib.IWrapper`, `ColorBalanceAdapter`.
- **Integration role:** Type-safe API boundary for color control on elements.
- **Risks:** Implementors must also be `GLib.Object` (enforced by adapter).
- **Study notes:** Use implementor interface only when creating custom GObject-based elements.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/INavigation.cs`
- **Purpose:** Navigation control interface contracts.
- **Important symbols/configuration:** command/key/mouse/touch send methods; implementor requires `SendEvent` and `SendEventSimple`.
- **Dependencies:** `NavigationAdapter`, `Gst.Structure`, `Gst.Event`.
- **Integration role:** Unified API for DVD/menu/UI-like interaction with video elements.
- **Risks:** Stringly-typed event names in `SendKeyEvent`/`SendMouseEvent`.
- **Study notes:** Prefer enum-backed builder helpers where available.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/IVideoDirection.cs`
- **Purpose:** Interface for `video-direction` property access.
- **Important symbols/configuration:** `VideoDirection` get/set, GLib property annotation in implementor.
- **Dependencies:** `VideoDirectionAdapter`, `VideoOrientationMethod`.
- **Integration role:** Exposes orientation direction controls through GInterface.
- **Risks:** Property availability depends on underlying element implementation.
- **Study notes:** Check for property support at runtime on target element.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/IVideoOrientation.cs`
- **Purpose:** Interface for flip/center orientation controls.
- **Important symbols/configuration:** `Get/SetHflip`, `Get/SetVflip`, `Get/SetHcenter`, `Get/SetVcenter`.
- **Dependencies:** `VideoOrientationAdapter`.
- **Integration role:** Enables camera/sink orientation adjustment in pipeline components.
- **Risks:** Methods return bool for support/success; callers must check.
- **Study notes:** Treat methods as capability probes, not guaranteed operations.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/IVideoOverlay.cs`
- **Purpose:** Overlay/window-handle interface contracts.
- **Important symbols/configuration:** `WindowHandle` setter, `SetRenderRectangle`, `Expose`, `HandleEvents`, `PrepareWindowHandle`.
- **Dependencies:** `VideoOverlayAdapter`.
- **Integration role:** Bridge between rendering sinks and application window systems.
- **Risks:** Platform-specific handle semantics; invalid handle can fail silently/crash native side.
- **Study notes:** Use alongside prepare-window-handle message flow.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/NavigationAdapter.cs`
- **Purpose:** GInterface adapter and utility surface for `GstNavigation`.
- **Important symbols/configuration:** vfunc init (`SendEvent`, `SendEventSimple`), many static event/query/message helper wrappers, instance send methods.
- **Dependencies:** `INavigation`, `INavigationImplementor`, native `gst_navigation_*`.
- **Integration role:** Core interop layer for navigation commands and parsed input events.
- **Risks:** Duplicates much of `Global` navigation API (maintenance duplication); ownership toggles (`evnt.Owned = false`) require care.
- **Study notes:** Decide one API style (`Global` vs adapter static helpers) for consistency in consuming code.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/NavigationCommand.cs`
- **Purpose:** Enum for navigation commands (menus/arrows/activate/angles).
- **Important symbols/configuration:** `NavigationCommand` values and GType helper.
- **Dependencies:** GLib enum type.
- **Integration role:** Used in send/query APIs.
- **Risks:** None beyond enum version drift.
- **Study notes:** Numeric gaps are intentional and protocol-driven.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/NavigationEventType.cs`
- **Purpose:** Enum for parsed navigation event kinds.
- **Important symbols/configuration:** key/mouse/touch/command variants.
- **Dependencies:** GType helper.
- **Integration role:** Returned by event type parsing helpers.
- **Risks:** Touch/mouse feature presence depends on backend.
- **Study notes:** Useful for switch-based event dispatch.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/NavigationMessageType.cs`
- **Purpose:** Enum for navigation bus message categories.
- **Important symbols/configuration:** `MouseOver`, `CommandsChanged`, `AnglesChanged`, `Event`.
- **Dependencies:** GType helper.
- **Integration role:** Used when parsing navigation messages from bus.
- **Risks:** Message payload parsing must match type.
- **Study notes:** Always branch by type before parse.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/NavigationModifierType.cs`
- **Purpose:** Bitmask enum for keyboard/mouse modifiers in navigation events.
- **Important symbols/configuration:** `[Flags]`, mask constants including `Super/Hyper/Meta`.
- **Dependencies:** GType helper.
- **Integration role:** Passed into and parsed from key/mouse/touch creation APIs.
- **Risks:** Composite values can be backend-dependent.
- **Study notes:** Treat as bitfield; use bitwise checks.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/NavigationQueryType.cs`
- **Purpose:** Enum for navigation query categories (`Commands`, `Angles`).
- **Important symbols/configuration:** simple GType-bound enum.
- **Dependencies:** GType helper.
- **Integration role:** Interprets query objects in navigation negotiation.
- **Risks:** None significant.
- **Study notes:** Usually paired with parse/set command/angle helpers.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/ValueChangedEventHandler.cs`
- **Purpose:** Delegate and signal args for color-balance `value-changed` event carrying channel + value.
- **Important symbols/configuration:** `ValueChangedEventHandler`, `ValueChangedEventArgs.Channel/Value`.
- **Dependencies:** `GLib.SignalArgs`, `ColorBalanceChannel`.
- **Integration role:** Event model for `ColorBalanceAdapter`.
- **Risks:** Args array indexing assumes fixed signal signature.
- **Study notes:** Bind handler only on objects implementing color balance interface.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/ValueChangedHandler.cs`
- **Purpose:** Delegate and args for `ColorBalanceChannel`-level `value-changed`.
- **Important symbols/configuration:** `ValueChangedArgs.Value` at `Args[0]`.
- **Dependencies:** `GLib.SignalArgs`.
- **Integration role:** Lower-level per-channel signal path.
- **Risks:** Same signal-indexing fragility.
- **Study notes:** Distinct from interface-level event that includes channel object.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoAFDMeta.cs`
- **Purpose:** Binding for Active Format Description metadata.
- **Important symbols/configuration:** `Field`, `Spec`, `Afd`, `Info`, `New(IntPtr)`.
- **Dependencies:** `Gst.Meta`, `VideoAFDSpec`, `VideoAFDValue`.
- **Integration role:** Attached to buffers to signal active image format/aspect hints.
- **Risks:** Value-type copies may mislead users expecting live link to native meta.
- **Study notes:** Use with `Global.BufferAddVideoAfdMeta`.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoAFDSpec.cs`
- **Purpose:** Enum for AFD specification source.
- **Important symbols/configuration:** `DvbEtsi`, `AtscA53`, `SmpteSt20161`.
- **Dependencies:** GType helper.
- **Integration role:** Qualifies interpretation of AFD value.
- **Risks:** Standards-specific semantics.
- **Study notes:** Pair with broadcaster/stream standard.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoAFDValue.cs`
- **Purpose:** Enum for encoded AFD meaning codes.
- **Important symbols/configuration:** many aspect/layout codes with generated identifier-safe names.
- **Dependencies:** GType helper.
- **Integration role:** Carries active format meaning in `VideoAFDMeta`.
- **Risks:** Generated enum names are awkward; mapping mistakes likely in app logic.
- **Study notes:** Keep a reference table mapping enum members to human-readable semantics.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoAffineTransformationGetMatrix.cs`
- **Purpose:** Managed delegate type for affine matrix retrieval callback.
- **Important symbols/configuration:** `VideoAffineTransformationGetMatrix(Gst.Video.VideoAffineTransformationMeta meta, float matrix)`.
- **Dependencies:** `VideoAffineTransformationMeta`.
- **Integration role:** Public managed signature paired with native wrapper class.
- **Risks:** Scalar `float matrix` shape looks suspicious for matrix APIs.
- **Study notes:** Confirm intended argument form before implementation.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoAffineTransformationMeta.cs`
- **Purpose:** Binding for affine transformation metadata containing 4x4 matrix.
- **Important symbols/configuration:** `Matrix[16]`, `ApplyMatrix`, `Info`.
- **Dependencies:** `Gst.Meta`, native `gst_video_affine_transformation_meta_apply_matrix`.
- **Integration role:** Carries frame transform metadata in processing chains.
- **Risks:** `Equals` on `Matrix` is reference-based; `ApplyMatrix` operates on marshaled copy then writes back struct value, not live native meta pointer.
- **Study notes:** Good for value snapshot manipulation; confirm expectations when mutating attached metadata.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoAggregator.cs`
- **Purpose:** Managed subclass binding for `GstVideoAggregator`.
- **Important symbols/configuration:** virtual hooks (`OnUpdateCaps`, `OnAggregateFrames`, `OnCreateOutputBuffer`, `OnFindBestFormat`), properties (`ForceLive`, `Info`), `ExecutionTaskPool`.
- **Dependencies:** `Gst.Base.Aggregator`, `Gst.Caps`, `Gst.Buffer`, ABI/class ABI offset metadata.
- **Integration role:** Base for compositing/mixing elements in managed plugins.
- **Risks:** Class-vfunc pointer overrides are ABI-sensitive; some callback signatures with `outbuffer` may hide pointer-level semantics.
- **Study notes:** Subclass only with strong ABI/version alignment and thorough native-equivalent tests.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoAggregatorConvertPad.cs`
- **Purpose:** Binding for converter-capable aggregator pad subclass.
- **Important symbols/configuration:** `ConverterConfig` property, `OnCreateConversionInfo`, `UpdateConversionInfo()`.
- **Dependencies:** `VideoAggregatorPad`, `VideoInfo`, `Gst.Structure`.
- **Integration role:** Per-pad conversion negotiation/control in video aggregation.
- **Risks:** Override mechanics rely on class ABI offsets; config ownership semantics can be subtle.
- **Study notes:** Inspect negotiated `VideoInfo` when debugging format conversion mismatches.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoAggregatorPad.cs`
- **Purpose:** Binding for aggregator input pad with frame preparation hooks.
- **Important symbols/configuration:** properties (`MaxLastBufferRepeat`, `RepeatAfterEos`, `Zorder`), frame lifecycle hooks (`PrepareFrame*`, `CleanFrame`), `CurrentBuffer`, `PreparedFrame`, `NeedsAlpha`.
- **Dependencies:** `Gst.Base.AggregatorPad`, `VideoAggregator`, `VideoFrame`, class ABI plumbing.
- **Integration role:** Fine-grained per-pad frame preparation/composition behavior.
- **Risks:** Hook signatures pass structs/pointers through marshalling frequently; easy to break with incorrect lifetime assumptions.
- **Study notes:** Use hook sequence tracing (`start -> prepare -> finish -> clean`) for debugging pad behavior.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoAggregatorParallelConvertPad.cs`
- **Purpose:** Specialized convert pad binding for parallel conversion.
- **Important symbols/configuration:** minimal type wrapper and GType retrieval.
- **Dependencies:** `VideoAggregatorConvertPad`.
- **Integration role:** Type marker for parallel conversion-capable pad behavior.
- **Risks:** Mostly inherits risk profile from parent pad classes.
- **Study notes:** Check whether underlying plugin actually instantiates this subtype in your pipeline.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoAlignment.cs`
- **Purpose:** Struct binding for padding/stride alignment requirements.
- **Important symbols/configuration:** `Padding*`, `StrideAlign[4]`, `Reset()`.
- **Dependencies:** `gst_video_alignment_reset`.
- **Integration role:** Used with buffer pool config alignment APIs.
- **Risks:** Array equality/hash semantics are reference-based; value-type mutation through marshaled copy pattern.
- **Study notes:** Pair with `Global.BufferPoolConfigGet/SetVideoAlignment`.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoAlphaMode.cs`
- **Purpose:** Enum for alpha handling mode in conversion.
- **Important symbols/configuration:** `Copy`, `Set`, `Mult`.
- **Dependencies:** GType helper.
- **Integration role:** Used in converter config (`Constants.VIDEO_CONVERTER_OPT_ALPHA_MODE`).
- **Risks:** Behavior depends on converter path and format.
- **Study notes:** Validate output premultiplication expectations.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoAncillary.cs`
- **Purpose:** Value struct for ANC packet payload representation.
- **Important symbols/configuration:** `DID`, `SDIDBlockNumber`, `DataCount`, fixed `Data[256]`.
- **Dependencies:** marshalling only.
- **Integration role:** Data container likely used by ANC parsing/metadata utilities.
- **Risks:** `DataCount` must be honored manually; array equality/hash reference-based.
- **Study notes:** Use `DataCount` instead of full 256-byte array length.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoAncillaryDID.cs`
- **Purpose:** Enum for standard 8-bit ANC DID ranges/codes.
- **Important symbols/configuration:** audio data ranges, camera position, error detection.
- **Dependencies:** GType helper.
- **Integration role:** Semantic decoding of ANC DID byte.
- **Risks:** Range members require manual range checks in consumers.
- **Study notes:** Useful for packet classification before payload decode.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoAncillaryDID16.cs`
- **Purpose:** Enum for combined 16-bit DID/SDID identifiers.
- **Important symbols/configuration:** `S20163AfdBar`, `S334Eia708`, `S334Eia608`.
- **Dependencies:** GType helper; native symbol is generated as `gst_video_ancillary_di_d16_get_type`.
- **Integration role:** Simplifies mapping for known ANC payload types.
- **Risks:** Odd native symbol spelling suggests generator naming quirk; confirm linkage on target platform.
- **Study notes:** Prefer this enum when both DID+SDID are needed as one key.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoBarMeta.cs`
- **Purpose:** Binding for bar/letterbox metadata.
- **Important symbols/configuration:** `Field`, `IsLetterbox`, `BarData1`, `BarData2`, `Info`.
- **Dependencies:** `Gst.Meta`.
- **Integration role:** Signals bar data to downstream components.
- **Risks:** Interpretation of `BarData*` is format/spec dependent.
- **Study notes:** Pair with spec docs to decode numeric payload meaning.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoBufferFlags.cs`
- **Purpose:** Buffer-level video flags enum.
- **Important symbols/configuration:** interlace/TFF/RFF/field/bundle flags, `[Flags]`.
- **Dependencies:** GType helper.
- **Integration role:** Encodes per-buffer presentation/structure properties.
- **Risks:** Some values overlap by design (`Onefield`/`BottomField`); requires careful bit logic.
- **Study notes:** Use helper predicates in higher-level code to avoid bitmask mistakes.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoBufferPool.cs`
- **Purpose:** Wrapper for `gst_video_buffer_pool_new` and type info.
- **Important symbols/configuration:** constructor invoking native pool creation, `GType`.
- **Dependencies:** `Gst.BufferPool`.
- **Integration role:** Video-specific buffer pool allocation in managed pipelines.
- **Risks:** Subclass creation path differs when derived types are involved.
- **Study notes:** Use when needing video alignment/options on pool config.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoCaptionMeta.cs`
- **Purpose:** Binding for caption metadata attached to buffers.
- **Important symbols/configuration:** `CaptionType`, `Data` (size 0 marshal), `Size` via `UIntPtr`, `Info`.
- **Dependencies:** `VideoCaptionType`, `Gst.Meta`.
- **Integration role:** Carries CEA-608/708 payloads through pipeline.
- **Risks:** Flexible `Data` array marshaling is not robust; must trust `Size`.
- **Study notes:** Prefer add/read via dedicated `Global` methods for safer path.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoCaptionType.cs`
- **Purpose:** Enum of caption payload formats.
- **Important symbols/configuration:** `Cea608Raw`, `Cea608S3341a`, `Cea708Raw`, `Cea708Cdp`.
- **Dependencies:** GType helper.
- **Integration role:** Used in caption meta and caps conversion helpers.
- **Risks:** Mismatched type vs payload bytes causes decode failures.
- **Study notes:** Convert to/from caps via `Global.VideoCaptionTypeFromCaps/ToCaps`.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoChromaFlags.cs`
- **Purpose:** Chroma handling flags.
- **Important symbols/configuration:** `Interlaced`.
- **Dependencies:** GType helper.
- **Integration role:** Used in chroma processing contexts.
- **Risks:** Limited flags currently; code should tolerate future additions.
- **Study notes:** Treat as extensible bitmask.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoChromaMethod.cs`
- **Purpose:** Chroma resampling method enum.
- **Important symbols/configuration:** `Nearest`, `Linear`.
- **Dependencies:** GType helper.
- **Integration role:** Converter/scaler configuration.
- **Risks:** Quality/performance tradeoffs not encoded beyond enum.
- **Study notes:** Benchmark per workload and format.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoChromaMode.cs`
- **Purpose:** Chroma conversion mode enum.
- **Important symbols/configuration:** `Full`, `UpsampleOnly`, `DownsampleOnly`, `None`.
- **Dependencies:** GType helper.
- **Integration role:** Option key target for converter config.
- **Risks:** Wrong mode can silently degrade color.
- **Study notes:** Confirm negotiated input/output subsampling before choosing mode.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoChromaResample.cs`
- **Purpose:** Opaque wrapper for chroma resampler object lifetime and info query.
- **Important symbols/configuration:** `GetInfo(out n_lines, out offset)`, `Free`.
- **Dependencies:** `GLib.Opaque`, native free function.
- **Integration role:** Low-level resample helper object in chroma operations.
- **Risks:** Manual lifetime management if detached from wrapper ownership.
- **Study notes:** Avoid holding stale handles after dispose.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoChromaSite.cs`
- **Purpose:** Bitflag enum for chroma siting positions.
- **Important symbols/configuration:** aliases (`None/Jpeg`, `HCosited/Mpeg2`, etc.), combined values (`Cosited`, `Dv`).
- **Dependencies:** GType helper.
- **Integration role:** Guides pack/unpack and conversion behavior.
- **Risks:** Alias values can confuse equality checks and logging.
- **Study notes:** Normalize to canonical names in app-level diagnostics.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoCodecAlphaMeta.cs`
- **Purpose:** Binding for codec alpha side-data metadata.
- **Important symbols/configuration:** `Buffer` property backing pointer `_buffer`, `Info`.
- **Dependencies:** `Gst.Buffer`, `Gst.Meta`.
- **Integration role:** Associates alpha buffer with primary coded video buffer.
- **Risks:** Ownership/refcount semantics of embedded buffer are critical.
- **Study notes:** Validate downstream elements preserve this meta when needed.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoCodecFrame.cs`
- **Purpose:** Value-struct binding for codec frame state and buffers.
- **Important symbols/configuration:** timestamps (`Dts/Pts/Duration`), `InputBuffer/OutputBuffer`, `Ref/Unref`, `SetUserData`, GType conversion operators.
- **Dependencies:** `Gst.Buffer`, `GLib.DestroyNotify`, native refcount functions.
- **Integration role:** Decoder/encoder frame bookkeeping bridge.
- **Risks:** Represented as C# struct; methods marshal temporary copies, which can be dangerous for true pointer-identity/refcount objects; many internal fields inaccessible.
- **Study notes:** Treat as low-level interop artifact; prefer higher-level codec element APIs where possible.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoCodecFrameFlags.cs`
- **Purpose:** Flags for codec frame processing state.
- **Important symbols/configuration:** `DecodeOnly`, `SyncPoint`, `ForceKeyframe`, `Corrupted`.
- **Dependencies:** GType helper.
- **Integration role:** Frame control/status in codec workflows.
- **Risks:** Misinterpreting `ForceKeyframeHeaders` behavior may affect stream compliance.
- **Study notes:** Use in tandem with force-key-unit events.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoCodecState.cs`
- **Purpose:** Value-struct binding for codec state (info/caps/codec_data/HDR metadata).
- **Important symbols/configuration:** `Info`, `Caps`, `CodecData`, `AllocationCaps`, `Ref/Unref`, `mastering_display_info`, `content_light_level`.
- **Dependencies:** `Gst.Caps`, `Gst.Buffer`, HDR-related structs.
- **Integration role:** Negotiated state exchange for codec elements.
- **Risks:** Same struct/refcount caveat as `VideoCodecFrame`; embedded pointer fields and ref lifetimes are easy to misuse.
- **Study notes:** Verify that managed copies are not treated as authoritative mutable native state.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoColorMatrix.cs`
- **Purpose:** Enum for YUV/RGB color matrix standards.
- **Important symbols/configuration:** `Bt709`, `Bt601`, `Bt2020`, etc.
- **Dependencies:** GType helper.
- **Integration role:** Part of `VideoColorimetry`.
- **Risks:** Wrong matrix leads to visible color shifts.
- **Study notes:** Align with stream signaling and primaries/transfer.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoColorPrimaries.cs`
- **Purpose:** Enum for color primaries standards.
- **Important symbols/configuration:** `Bt709`, `Bt2020`, `Adobergb`, SMPTE variants.
- **Dependencies:** GType helper.
- **Integration role:** Used in colorimetry and HDR metadata pathways.
- **Risks:** Primaries mismatch breaks color reproduction.
- **Study notes:** Map carefully when converting between standards/ISO codes.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoColorPrimariesInfo.cs`
- **Purpose:** Struct describing primaries chromaticity coordinates.
- **Important symbols/configuration:** white point and RGB xy coordinates.
- **Dependencies:** `VideoColorPrimaries`.
- **Integration role:** Returned by color primaries info queries for advanced color math.
- **Risks:** Floating-point comparisons should use tolerance, not raw equality.
- **Study notes:** Useful for calibration/ICC-like transformations.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoColorRange.cs`
- **Purpose:** Enum for luma/chroma numeric range.
- **Important symbols/configuration:** full-range (`0-255`) and limited-range (`16-235`) encoded as generated identifiers.
- **Dependencies:** GType helper.
- **Integration role:** Part of colorimetry and range-offset calculations.
- **Risks:** Generated enum names (`_00255`, `_1616235`) are non-ergonomic and can hurt readability.
- **Study notes:** Wrap with app-friendly naming if used often.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoColorVolumeTransformation.cs`
- **Purpose:** Large struct for HDR10+ dynamic metadata window/tone-mapping parameters.
- **Important symbols/configuration:** window geometry, maxscl/distributions, bezier anchors, saturation mapping flags.
- **Dependencies:** none beyond marshalling.
- **Integration role:** Data container for per-scene HDR color volume transform info.
- **Risks:** Numerous fixed arrays and byte/ushort fields are easy to mis-handle; equality/hash use reference-based array semantics.
- **Study notes:** Prefer parser helpers that populate this struct from bitstream payloads.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoColorimetry.cs`
- **Purpose:** Struct binding for colorimetry tuple plus conversion/comparison helpers.
- **Important symbols/configuration:** `Range/Matrix/Transfer/Primaries`, methods `FromString`, `IsEqual`, `IsEquivalent`, `Matches`, `ToString`.
- **Dependencies:** native `gst_video_colorimetry_*`, string marshalling.
- **Integration role:** Core color descriptor for caps negotiation and conversion.
- **Risks:** Methods operate by marshalling struct copies; callers may assume direct native mutation semantics.
- **Study notes:** Great candidate for round-trip tests (`FromString` -> `ToString`) across known profiles.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoContentLightLevel.cs`
- **Purpose:** Struct for HDR content light metadata with caps/string utilities.
- **Important symbols/configuration:** `MaxContentLightLevel`, `MaxFrameAverageLightLevel`, methods `AddToCaps`, `FromCaps`, `FromString`, `Init`, `IsEqual`, `ToString`.
- **Dependencies:** `Gst.Caps`, native `gst_video_content_light_level_*`.
- **Integration role:** HDR signaling in stream metadata and caps.
- **Risks:** Copy-marshalling mutation pattern; requires correct caps context.
- **Study notes:** Validate parsed values against known HDR mastering metadata samples.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoConvertSampleCallback.cs`
- **Purpose:** Public managed delegate for async sample conversion completion.
- **Important symbols/configuration:** `(Gst.Sample sample, IntPtr error)`.
- **Dependencies:** `Gst.Sample`.
- **Integration role:** Consumed by `Global.VideoConvertSampleAsync`.
- **Risks:** Raw error pointer requires caller-side exception translation discipline.
- **Study notes:** Wrap callback with utility that maps `IntPtr` to `GLib.GException` consistently.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoConverter.cs`
- **Purpose:** Opaque wrapper for `GstVideoConverter` object operations.
- **Important symbols/configuration:** `Frame`, `FrameFinish`, `Config`, `InInfo`, `OutInfo`, `SetConfig`, `TransformMetas`, `Free`.
- **Dependencies:** `VideoFrame`, `VideoInfo`, `Gst.Structure`, `Gst.Buffer`, `GLib.Opaque`.
- **Integration role:** Programmatic color/format/scale conversion engine in managed code.
- **Risks:** Frame methods marshal structs each call; config ownership (`config.Owned = false`) can surprise callers.
- **Study notes:** Inspect `Config` + `Constants.VIDEO_CONVERTER_OPT_*` to tune quality/perf behavior.

