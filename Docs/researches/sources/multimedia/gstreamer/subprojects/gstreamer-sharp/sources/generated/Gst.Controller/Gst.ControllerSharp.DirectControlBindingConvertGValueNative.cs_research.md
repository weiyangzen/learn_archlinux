# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Controller/Gst.ControllerSharp.DirectControlBindingConvertGValueNative.cs

Source group: `group-025187-81e4ea8f5cb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Controller/ARGBControlBinding.cs`
- **Purpose:** Managed wrapper for GStreamer `GstARGBControlBinding`, binding four control sources (A/R/G/B) to one object property.
- **Important symbols/config:** `gst_argb_control_binding_new`, properties `ControlSourceA/R/G/B`, static `GType`, `class_abi`, `abi_info`, alignment helper structs.
- **Dependencies:** `Gst.ControlBinding`, `Gst.Object`, `Gst.ControlSource`, `GLib.Value`, `GLib.Marshaller`, P/Invoke to `gstcontroller-1.0-0.dll`.
- **Integration role:** Used when color-channel control is needed via separate timed/control sources in managed code.
- **Risks:** Heavy ABI-offset reliance (`abi_info`/alignment structs) can break across native ABI drift; manual string allocation/free requires correct ownership; generated file should not be hand-edited.
- **Study notes:** Follows standard gstreamer-sharp constructor pattern (subclass path via `CreateNativeObject`, direct native creation otherwise).

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Controller/Constants.cs`
- **Purpose:** Placeholder partial class for controller constants.
- **Important symbols/config:** `public partial class Constants` with no members.
- **Dependencies:** Namespace/type scaffold only.
- **Integration role:** Extension point for generated/manual split constants.
- **Risks:** Assumptions about available constants here will fail; currently empty.
- **Study notes:** Presence suggests generator template output even when no constants exist.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Controller/ControlPoint.cs`
- **Purpose:** Managed struct mirror of timed control point (`timestamp`, `value`).
- **Important symbols/config:** fields `Timestamp`, `Value`; `Zero`; `New(IntPtr)` marshalling helper; `GType`; `Equals`/`GetHashCode`; explicit casts to/from `GLib.Value`.
- **Dependencies:** `System.Runtime.InteropServices`, `GLib.Value`, native `gst_control_point_get_type`.
- **Integration role:** Signal payload and list element type for timed-value control APIs.
- **Risks:** `Marshal.PtrToStructure` assumes native layout compatibility; value-type boxing/unboxing through `GLib.Value` may hide conversion issues.
- **Study notes:** Core DTO used by `TimedValueControlSource` signals and data operations.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Controller/DirectControlBinding.cs`
- **Purpose:** Wrapper for direct property control binding with a single control source.
- **Important symbols/config:** `gst_direct_control_binding_new`, `gst_direct_control_binding_new_absolute`, `NewAbsolute`, properties `Absolute` (read-only), `ControlSource`, complex `abi_info` including union `ABI`/`ABI.abi.want_absolute`.
- **Dependencies:** `Gst.ControlBinding`, `Gst.Object`, `Gst.ControlSource`, GLib marshalling, native `gstcontroller-1.0-0.dll`.
- **Integration role:** Primary binding type for mapping one control source to one controlled property, with optional “absolute” behavior.
- **Risks:** Union/offset ABI mapping is fragile across native version changes; constructor uses unmanaged string allocation/free; generated code regeneration overwrites edits.
- **Study notes:** Includes both object construction and native type metadata, plus lower-level ABI representation for reflection/introspection support.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Controller/DirectControlBindingConvertGValue.cs`
- **Purpose:** Delegate signature for managed conversion callback producing `GLib.Value`.
- **Important symbols/config:** `delegate void DirectControlBindingConvertGValue(DirectControlBinding self, double src_value, GLib.Value dest_value)`.
- **Dependencies:** `Gst.Controller.DirectControlBinding`, `GLib.Value`.
- **Integration role:** Callback contract used by wrapper/invoker bridge for native-managed conversion hooks.
- **Risks:** `GLib.Value` passed by value in signature may obscure mutation semantics.
- **Study notes:** Pairs with `...ConvertGValueNative.cs` interop glue.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Controller/DirectControlBindingConvertValue.cs`
- **Purpose:** Delegate signature for conversion callback writing to raw destination pointer.
- **Important symbols/config:** `delegate void DirectControlBindingConvertValue(DirectControlBinding self, double src_value, IntPtr dest_value)`.
- **Dependencies:** `Gst.Controller.DirectControlBinding`.
- **Integration role:** Lower-level conversion path for direct native memory writes.
- **Risks:** `IntPtr dest_value` requires strict native layout/ownership discipline.
- **Study notes:** Pairs with `...ConvertValueNative.cs` for trampoline management.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Controller/Global.cs`
- **Purpose:** Static wrapper exposing global controller utility function.
- **Important symbols/config:** `gst_timed_value_control_invalidate_cache`, `TimedValueControlInvalidateCache(TimedValueControlSource self)`.
- **Dependencies:** `Gst.Controller.TimedValueControlSource`, native controller DLL.
- **Integration role:** Lets managed callers invalidate timed-value cache after bulk edits or external mutation.
- **Risks:** Null `self` maps to `IntPtr.Zero`; native side behavior for null must be trusted.
- **Study notes:** Minimal but operationally important maintenance hook.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Controller/Gst.ControllerSharp.DirectControlBindingConvertGValueNative.cs`
- **Purpose:** Native/managed bridge for `DirectControlBindingConvertGValue`.
- **Important symbols/config:** unmanaged delegate `DirectControlBindingConvertGValueNative`; `Invoker` and `Wrapper` classes; finalizer-based `DestroyNotify`; `PersistUntilCalled`; exception routing via `GLib.ExceptionManager`.
- **Dependencies:** `System.Runtime.InteropServices`, `GCHandle`, `GLib.Object`, `GLib.Marshaller`, delegate file above.
- **Integration role:** Converts managed callback to native function pointer and vice versa for interop registration.
- **Risks:** Lifetime complexity (finalizer + optional GCHandle pinning); alloc/free of marshalled `GLib.Value` buffer must match expectations; callback exceptions are swallowed into GLib handler path.
- **Study notes:** Important reference for callback ownership semantics in generated bindings.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Controller/Gst.ControllerSharp.DirectControlBindingConvertValueNative.cs`
- **Purpose:** Bridge layer for pointer-based conversion delegate.
- **Important symbols/config:** `DirectControlBindingConvertValueNative`, corresponding `Invoker`/`Wrapper`, `PersistUntilCalled`, `GetManagedDelegate`.
- **Dependencies:** `System.Runtime.InteropServices`, `GLib.Object`, `GCHandle`.
- **Integration role:** Enables managed conversion callbacks to be invoked by native controller code.
- **Risks:** Raw pointer passing (`dest_value`) with no marshalling safety; lifecycle management errors can cause callback-after-free.
- **Study notes:** Similar structure to GValue bridge but without temporary structure allocation.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Controller/InterpolationControlSource.cs`
- **Purpose:** Wrapper for interpolation-based timed control source.
- **Important symbols/config:** `gst_interpolation_control_source_new`, property `Mode` (`InterpolationMode` enum), `GType`, `class_abi`, `abi_info`.
- **Dependencies:** Inherits `TimedValueControlSource`; uses enum `InterpolationMode`; native controller DLL.
- **Integration role:** Provides configurable interpolation behavior over timed control points.
- **Risks:** Enum/native value mismatch if native API evolves; ABI offset assumptions.
- **Study notes:** Key concrete timed control source for smooth parameter automation.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Controller/InterpolationMode.cs`
- **Purpose:** Managed enum for interpolation algorithms.
- **Important symbols/config:** `InterpolationMode` values `None`, `Linear`, `Cubic`, `CubicMonotonic`; `InterpolationModeGType`.
- **Dependencies:** `GLib.GType` mapping via native `gst_interpolation_mode_get_type`.
- **Integration role:** Consumed by `InterpolationControlSource.Mode`.
- **Risks:** Numeric values are ABI contract; changes upstream could alter behavior.
- **Study notes:** Straight enum binding; low complexity, high semantic importance.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Controller/LFOControlSource.cs`
- **Purpose:** Wrapper for low-frequency oscillator control source.
- **Important symbols/config:** constructor via `gst_lfo_control_source_new`; properties `Amplitude`, `Frequency`, `Offset`, `Timeshift`, `Waveform`; `GType`; ABI metadata.
- **Dependencies:** Inherits `Gst.ControlSource`; enum `LFOWaveform`; GLib property system; native DLL.
- **Integration role:** Generates periodic control values for animated/modulated parameter control.
- **Risks:** Property units/ranges not encoded here (must rely on native docs/runtime); ABI offset coupling.
- **Study notes:** Strong high-level API surface through properties; no explicit methods beyond ctor/type.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Controller/LFOWaveform.cs`
- **Purpose:** Enum binding for LFO waveform types.
- **Important symbols/config:** `LFOWaveform` values `Sine`, `Square`, `Saw`, `ReverseSaw`, `Triangle`; `LFOWaveformGType`.
- **Dependencies:** Native `gst_lfo_waveform_get_type`.
- **Integration role:** Used by `LFOControlSource.Waveform`.
- **Risks:** Behavior/shape semantics live in native library; managed side only encodes identifiers.
- **Study notes:** Simple mapping file; supports property serialization and type-safe selection.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Controller/ProxyControlBinding.cs`
- **Purpose:** Wrapper for proxy binding that mirrors another object’s property.
- **Important symbols/config:** `gst_proxy_control_binding_new`, ctor args `_object`, `property_name`, `ref_object`, `ref_property_name`; `GType`; `class_abi`/`abi_info`.
- **Dependencies:** `Gst.ControlBinding`, `Gst.Object`, GLib string marshalling, native DLL.
- **Integration role:** Enables linking one property’s control to another object/property without custom control source logic.
- **Risks:** String-based property names are runtime-validated only; reference object lifetime assumptions cross object boundaries.
- **Study notes:** No extra managed properties/methods beyond construction/type metadata.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Controller/TimedValueControlSource.cs`
- **Purpose:** Base managed wrapper for control sources backed by timestamped values, with mutation APIs and value-change signals.
- **Important symbols/config:** field accessors via ABI offsets (`Lock`, `Nvalues`, `ValidCache`); signals/events `ValueAdded/Changed/Removed`; virtual handlers `OnValueAdded/Changed/Removed`; methods `Set`, `SetFromList`, `Unset`, `UnsetAll`, `Count`, obsolete `All`; native type getter.
- **Dependencies:** Inherits `Gst.ControlSource`; uses `ControlPoint`, GLib signal infrastructure, `GLib.ValueArray`, native timed-value functions.
- **Integration role:** Central abstraction for automation curves and trigger-like sources; parent of interpolation/trigger sources.
- **Risks:** Unsafe pointer arithmetic for field access (`abi_info.GetFieldOffset`); obsolete `All` returns raw `GLib.List[]`; thread-safety concerns if callers ignore locking expectations.
- **Study notes:** This is the core file in this group; most other controller source classes are thin specializations over it.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Controller/TriggerControlSource.cs`
- **Purpose:** Wrapper for trigger-oriented timed control source.
- **Important symbols/config:** `gst_trigger_control_source_new`, property `Tolerance` (long), `GType`, ABI metadata.
- **Dependencies:** Inherits `TimedValueControlSource`; native controller DLL.
- **Integration role:** Specialized timed source likely used for threshold/tolerance-triggered value behavior.
- **Risks:** Exact `Tolerance` semantics not discoverable from binding alone; ABI coupling remains.
- **Study notes:** Lightweight specialization; behavior mostly defined natively.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Controller/ValueAddedHandler.cs`
- **Purpose:** Signal delegate and args wrapper for “value-added”.
- **Important symbols/config:** `ValueAddedHandler`, `ValueAddedArgs`, property `TimedValue => (ControlPoint)Args[0]`.
- **Dependencies:** `GLib.SignalArgs`, `ControlPoint`.
- **Integration role:** Event-consumption API for `TimedValueControlSource.ValueAdded`.
- **Risks:** Positional access `Args[0]` assumes stable signal argument order/type.
- **Study notes:** Generated signal arg classes are thin and repetitive by design.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Controller/ValueChangedHandler.cs`
- **Purpose:** Signal delegate/args for “value-changed”.
- **Important symbols/config:** `ValueChangedHandler`, `ValueChangedArgs.TimedValue`.
- **Dependencies:** `GLib.SignalArgs`, `ControlPoint`.
- **Integration role:** Event API for timed control point mutation notifications.
- **Risks:** Same positional argument fragility as other signal arg wrappers.
- **Study notes:** Mirrors `ValueAddedHandler` structure.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Controller/ValueRemovedHandler.cs`
- **Purpose:** Signal delegate/args for “value-removed”.
- **Important symbols/config:** `ValueRemovedHandler`, `ValueRemovedArgs.TimedValue`.
- **Dependencies:** `GLib.SignalArgs`, `ControlPoint`.
- **Integration role:** Event API for removal notifications from `TimedValueControlSource`.
- **Risks:** Runtime cast failure possible if signal marshalling contract changes.
- **Study notes:** Completes the timed-value signal triplet (`added/changed/removed`).

