# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/CustomMetaTransformFunction.cs

Source group: `group-025177-a6f71e9264b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/Context.cs`
- **Purpose:** Value-type wrapper over `GstContext*` for creating, querying, mutating, and refcounting GStreamer contexts.
- **Important symbols/config:** `Context.New(...)`, `ContextType`, `Structure`, `MakeWritable()`, `Ref()/Unref()`, `Replace(...)`, `IsPersistent`, `IsWritable`.
- **Dependencies:** `gstreamer-1.0-0.dll` P/Invoke; `GLib.Marshaller`, `GLib.Opaque`, `Gst.Structure`, `Gst.TaskPool`.
- **Integration role:** Used by elements/pipelines to propagate environment context (e.g., device/display/taskpool style context sharing).
- **Risks:** Heavy alloc/copy (`AllocHGlobal` + `StructureToPtr`) per call; `Equals(Context other)` always returns `true` (semantic bug for comparisons); manual ref/unref misuse can leak or over-release.
- **Study notes:** Treat as thin native bridge, not a safe immutable value object.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/ControlBinding.cs`
- **Purpose:** Managed wrapper for `GstControlBinding` (binding control sources to object properties over time).
- **Important symbols/config:** Properties `Name`, `Object`, `Disabled`, methods `SyncValues`, `GetValue`, `GetGValueArray`, virtual overrides `OnSyncValues`, `OnGetValue`, ABI maps `class_abi`/`abi_info`.
- **Dependencies:** `Gst.Object`, `GLib.Value`, unsafe ABI field offsets, delegate-to-function-pointer virtual dispatch.
- **Integration role:** Core control-plane bridge for automation/parameter interpolation on GStreamer objects.
- **Risks:** ABI-offset fragility across GStreamer versions/architectures; marshaling `GLib.Value` pointers requires strict ownership discipline.
- **Study notes:** Understand override path (`Override*` + class vfunc pointer patching) before subclassing.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/ControlBindingConvert.cs`
- **Purpose:** Delegate type for conversion callback between source double value and destination `GLib.Value`.
- **Important symbols/config:** `delegate void ControlBindingConvert(...)`.
- **Dependencies:** `Gst.ControlBinding`, `GLib.Value`.
- **Integration role:** Type-safe managed callback signature used by higher-level control APIs.
- **Risks:** `GLib.Value` passed as parameter may be mutable/ownership-sensitive.
- **Study notes:** Verify call-site expectations (in/out semantics) before implementing custom converters.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/ControlSource.cs`
- **Purpose:** Wrapper for `GstControlSource`, exposing value sampling callbacks and native getters.
- **Important symbols/config:** `GetValue`/`GetValueArray` delegate properties, `GetValueAt`, `GetValues`, ABI offset accessors.
- **Dependencies:** `Gst.Object`, `GstSharp.*Wrapper` delegate adapters, unsafe field-offset reads.
- **Integration role:** Feeds time-based scalar values to `ControlBinding`.
- **Risks:** Direct vfunc pointer extraction is ABI-sensitive; delegate wrapper mismatch can break runtime callback invocation.
- **Study notes:** Distinguish raw native function pointers from managed delegate wrappers.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/ControlSourceGetValue.cs`
- **Purpose:** Delegate contract for single-value control source sampling.
- **Important symbols/config:** `delegate bool ControlSourceGetValue(Gst.ControlSource self, ulong timestamp, double value);`
- **Dependencies:** `Gst.ControlSource`.
- **Integration role:** Callback signature for per-timestamp sample.
- **Risks:** Signature appears suspicious (`double value` not `out double`), likely generator quirk; verify against native ABI before use.
- **Study notes:** Treat as potentially incorrect binding surface until validated.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/ControlSourceGetValueArray.cs`
- **Purpose:** Delegate contract for batched control samples.
- **Important symbols/config:** `delegate bool ControlSourceGetValueArray(..., uint n_values, double values);`
- **Dependencies:** `Gst.ControlSource`.
- **Integration role:** Batch sampling callback shape.
- **Risks:** Parameter `double values` likely should represent array/pointer; high chance of unusable managed signature as-is.
- **Study notes:** Cross-check native `gst_control_source_get_value_array` signature before implementing.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/CoreError.cs`
- **Purpose:** Managed enum for core GStreamer error domain codes.
- **Important symbols/config:** `CoreError` enum values (`Failed`, `Negotiation`, `MissingPlugin`, etc.), `CoreErrorGType`.
- **Dependencies:** GType registration via `gst_core_error_get_type`.
- **Integration role:** Standardized error-code mapping for bus messages/exceptions.
- **Risks:** Version drift if native enum expands; generated enum may lag.
- **Study notes:** Use with domain checks to preserve error semantics.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/CustomMeta.cs`
- **Purpose:** Struct binding for custom metadata attached to buffers.
- **Important symbols/config:** Fields `Meta`, `Structure`; method `HasName`.
- **Dependencies:** `Gst.Meta`, `Gst.Structure`, `GLib.Opaque`.
- **Integration role:** Access/check custom meta payloads in plugins/elements.
- **Risks:** `Equals`/`GetHashCode` dereference `Structure` directly (possible null issues); by-value marshaling may hide pointer lifetime constraints.
- **Study notes:** Avoid long-lived caching of `Structure` without ownership clarity.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/CustomMetaTransformFunction.cs`
- **Purpose:** Delegate for transforming custom meta during buffer transforms.
- **Important symbols/config:** `delegate bool CustomMetaTransformFunction(...)`.
- **Dependencies:** `Gst.Buffer`, `Gst.CustomMeta`.
- **Integration role:** Hook used in metadata copy/transform paths.
- **Risks:** Native callback lifetime/threading constraints are not expressed in signature.
- **Study notes:** Ensure callback is pinned and re-entrant safe if used from native side.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/DateTime.cs`
- **Purpose:** Opaque wrapper for `GstDateTime` with rich constructors and component accessors.
- **Important symbols/config:** Component properties (`Year`, `Month`, `HasTime`, etc.), constructors (`new now/local/utc/iso8601/unix epoch`), conversion (`ToGDateTime`, `ToIso8601String`), ref/unref overrides.
- **Dependencies:** `GLib.Opaque`, `GLib.DateTime`, many `gst_date_time_*` APIs.
- **Integration role:** Tag/event metadata timestamps and timezone-aware date-time interop.
- **Risks:** Many overloaded constructors increase ambiguity; ownership managed by `Owned` flag can be misused in custom subclassing.
- **Study notes:** Prefer static factory methods where available for clarity.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/Debug.cs`
- **Purpose:** Static utility surface for GStreamer debug subsystem: logging hooks, thresholds, color modes, dot graph export, stack traces.
- **Important symbols/config:** `AddLogFunction`, `SetDefaultThreshold`, `SetThresholdFromString`, `BinToDotFile*`, `RingBufferLoggerGetLogs`, `Log*` variants.
- **Dependencies:** `GstSharp` callback wrappers, `Gst.DebugCategory/DebugMessage`, `GLib.Marshaller`.
- **Integration role:** Central diagnostics bridge for managed apps.
- **Risks:** Callback GCHandle lifetime concerns; many APIs allocate native strings/struct pointers per call; misuse can cause leaks or stale callbacks.
- **Study notes:** Pair add/remove log functions and avoid high-frequency heavy marshaling paths unless needed.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/DebugCategory.cs`
- **Purpose:** Struct representation of debug category metadata and threshold control.
- **Important symbols/config:** Fields `threshold/color/name/description`, methods `ResetThreshold`, obsolete `Free`.
- **Dependencies:** Native `gst_debug_category_*`.
- **Integration role:** Category-level log filtering/tuning.
- **Risks:** `name.Equals(...)` and `description.Equals(...)` in `Equals` can null-deref; explicit `Free()` obsolete and dangerous if ownership unclear.
- **Study notes:** Treat as mostly read-only metadata snapshot.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/DebugColorFlags.cs`
- **Purpose:** Flags enum for debug text foreground/background/style.
- **Important symbols/config:** `Fg*`, `Bg*`, `Bold`, `Underline`.
- **Dependencies:** GType getter.
- **Integration role:** Used with debug color-mode helpers.
- **Risks:** Bit values mix overlapping foreground/background spaces; combine carefully.
- **Study notes:** Prefer symbolic flags instead of raw ints for readability.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/DebugColorMode.cs`
- **Purpose:** Enum for debug colorization mode selection.
- **Important symbols/config:** `Off`, `On`, `Unix`.
- **Dependencies:** `gst_debug_color_mode_get_type`.
- **Integration role:** Consumed by `Debug.SetColorMode`.
- **Risks:** Platform-dependent rendering differences.
- **Study notes:** Pair with `IsColored()` checks for runtime behavior.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/DebugFuncPtr.cs`
- **Purpose:** Placeholder delegate type for bare debug function pointer.
- **Important symbols/config:** `delegate void DebugFuncPtr();`
- **Dependencies:** None beyond `System`.
- **Integration role:** Generic callback interop hook.
- **Risks:** No parameters/context, so limited direct utility.
- **Study notes:** Likely helper artifact from generator templates.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/DebugGraphDetails.cs`
- **Purpose:** Flags controlling detail level of pipeline DOT graph dumps.
- **Important symbols/config:** `MediaType`, `CapsDetails`, `States`, `FullParams`, `Verbose`.
- **Dependencies:** GType getter.
- **Integration role:** Used by `Debug.BinToDot*`.
- **Risks:** `Verbose = 0xFFFFFFFF` can produce very large outputs.
- **Study notes:** Start with `All` before `Verbose` in production diagnostics.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/DebugLevel.cs`
- **Purpose:** Enum for logging severity/verbosity.
- **Important symbols/config:** `None` through `Memdump`, plus `Count`.
- **Dependencies:** `gst_debug_level_get_type`.
- **Integration role:** Threshold APIs and message formatting.
- **Risks:** Nonlinear values (`Memdump=9`) matter if code assumes contiguous range.
- **Study notes:** Use enum names; avoid magic integers.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/DebugMessage.cs`
- **Purpose:** Opaque wrapper around debug message object.
- **Important symbols/config:** `Get()`, `Id`.
- **Dependencies:** `GLib.Opaque`, `gst_debug_message_get*`.
- **Integration role:** Message payload used in debug log callbacks.
- **Risks:** No explicit lifetime helpers here; ownership inherited from caller context.
- **Study notes:** Consume immediately in callbacks to avoid stale handles.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/DeepElementAddedHandler.cs`
- **Purpose:** Signal delegate/args for deep element-added notifications.
- **Important symbols/config:** `DeepElementAddedHandler`, args `SubBin`, `Element`.
- **Dependencies:** `GLib.SignalArgs`, `Gst.Bin`, `Gst.Element`.
- **Integration role:** Eventing for recursive pipeline topology changes.
- **Risks:** Casts rely on correct signal argument ordering/types.
- **Study notes:** Useful for dynamic pipelines and introspection tooling.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/DeepElementRemovedHandler.cs`
- **Purpose:** Signal delegate/args for deep element removal.
- **Important symbols/config:** `SubBin`, `Element`.
- **Dependencies:** Same signal infrastructure as added-handler.
- **Integration role:** Symmetric teardown observation hook.
- **Risks:** Same argument-order cast assumptions.
- **Study notes:** Pair with added-handler for consistent graph tracking.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/DeepNotifyHandler.cs`
- **Purpose:** Signal delegate/args for deep property notifications.
- **Important symbols/config:** `PropObject`, `Prop` (`IntPtr` pspec-like handle).
- **Dependencies:** `GLib.SignalArgs`.
- **Integration role:** Prop-change tracing across nested elements.
- **Risks:** `IntPtr Prop` requires manual interpretation of native type.
- **Study notes:** Often paired with property watch APIs on `Element`.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/Device.cs`
- **Purpose:** Wrapper for discoverable runtime devices and device-specific element creation/reconfiguration.
- **Important symbols/config:** Properties `Caps`, `DeviceClass`, `DisplayName`, `Properties`; signal `removed`; virtuals `OnCreateElement`, `OnReconfigureElement`; methods `HasClasses`, `CreateElement`, `ReconfigureElement`.
- **Dependencies:** `Gst.Object`, `Gst.Element`, `Gst.Structure`, ABI class vfunc wiring.
- **Integration role:** Bridge between discovery layer and concrete pipeline element instantiation.
- **Risks:** Vfunc pointer patching is ABI-sensitive; `removed` async signal requires robust lifecycle handling.
- **Study notes:** Good entry point for device-to-element orchestration.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/DeviceMonitor.cs`
- **Purpose:** High-level device discovery monitor with filters and bus integration.
- **Important symbols/config:** `AddFilter/RemoveFilter`, `Start/Stop`, `Devices`, `Providers`, `Bus`, `ShowAllDevices`.
- **Dependencies:** `Gst.Object`, `Gst.Caps`, `Gst.Bus`, `GLib` list/string marshaling.
- **Integration role:** Runtime hotplug device tracking in apps.
- **Risks:** Requires explicit `Stop()`; list conversions/ownership must be correct to avoid leaks.
- **Study notes:** Prefer bus-driven event handling over polling `Devices` repeatedly.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/DeviceProvider.cs`
- **Purpose:** Base/provider wrapper for emitting and managing devices.
- **Important symbols/config:** Signals `provider-hidden/unhidden`; virtuals `OnStart/OnStop`; methods `DeviceAdd/Remove/Changed`, `HideProvider/UnhideProvider`, `Start/Stop`, `CanMonitor`, `Register`.
- **Dependencies:** `Gst.Object`, `Gst.Device`, `Gst.Bus`, factory metadata APIs, ABI vfunc mapping.
- **Integration role:** Extensible backend layer feeding `DeviceMonitor`.
- **Risks:** Start/stop sequencing errors can desync provider state; signal callbacks involve string marshaling from native pointers.
- **Study notes:** Subclassing requires careful override of vfunc-backed methods.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/DeviceProviderFactory.cs`
- **Purpose:** Plugin-feature wrapper for device-provider factories and metadata queries.
- **Important symbols/config:** `Find`, `GetByName`, `ListGetDeviceProviders`, `Get()`, `DeviceProviderType`, `HasClasses*`, metadata accessors.
- **Dependencies:** `Gst.PluginFeature`, `GLib.Marshaller`.
- **Integration role:** Discovery/selection of available provider implementations.
- **Risks:** Factory lookup failures return null; class-string matching semantics are provider-specific.
- **Study notes:** Use rank + class filters to narrow provider candidates.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/DoLatencyHandler.cs`
- **Purpose:** Signal delegate for do-latency callbacks.
- **Important symbols/config:** Empty args class `DoLatencyArgs`.
- **Dependencies:** `GLib.SignalArgs`.
- **Integration role:** Notification hook for latency recalculation.
- **Risks:** No payload means caller must fetch state elsewhere.
- **Study notes:** Typically paired with explicit latency query/event handling.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/DynamicTypeFactory.cs`
- **Purpose:** Plugin-feature wrapper for runtime loading of dynamic types.
- **Important symbols/config:** `Load(factoryname) -> GLib.GType`.
- **Dependencies:** `Gst.PluginFeature`, native `gst_dynamic_type_factory_load`.
- **Integration role:** Runtime registration/resolution of plugin-defined types.
- **Risks:** Type load failures may be silent (`GType` zero-like outcomes).
- **Study notes:** Validate returned `GType` before use.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/Element.cs`
- **Purpose:** Core wrapper for `GstElement`, exposing state machine, pad management, linking, events/queries/messages, clock/bus/context, and subclass virtual methods.
- **Important symbols/config:** Extensive vfunc overrides (`set_state`, `change_state`, `send_event`, `query`, etc.); state/pad fields via ABI offsets; operational APIs (`Link*`, `Seek*`, `SetState`, `GetState`, `RequestPad*`, `PostMessage`, `GetContext*`).
- **Dependencies:** Almost all core types (`Pad`, `PadTemplate`, `Bus`, `Clock`, `Message`, `Event`, `Query`, `Context`, `Caps`), `GstSharp` wrappers, unsafe ABI layout metadata.
- **Integration role:** Primary abstraction used by every pipeline node and custom element implementation.
- **Risks:** Very high complexity surface; ownership toggles (`Owned=false` before send/post/new custom) are easy to misuse; many obsolete APIs still exposed; ABI field assumptions are version-sensitive.
- **Study notes:** Separate usage patterns into: runtime control (state/link/query) vs subclassing (override vfunc path).

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/ElementAddedHandler.cs`
- **Purpose:** Signal delegate/args for element-added notifications.
- **Important symbols/config:** `ElementAddedHandler`, args `Element`.
- **Dependencies:** `GLib.SignalArgs`.
- **Integration role:** Bin/pipeline topology change handling.
- **Risks:** Strongly-typed cast assumes correct signal payload type.
- **Study notes:** Pair with removal handler for consistency.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/ElementCallAsyncFunc.cs`
- **Purpose:** Delegate signature for legacy async element callback.
- **Important symbols/config:** `delegate void ElementCallAsyncFunc(Gst.Element element);`
- **Dependencies:** `Gst.Element`.
- **Integration role:** Consumed by obsolete `Element.CallAsync`.
- **Risks:** Obsolete path; callback lifecycle via GCHandle must be managed by wrapper.
- **Study notes:** Prefer modern task/thread primitives if available.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/ElementFactory.cs`
- **Purpose:** Factory/plugin-feature wrapper for discovering and instantiating elements.
- **Important symbols/config:** `Find`, `Make`, `MakeWithProperties`, `Create*`, `ListGetElements`, caps capability checks (`CanSink*/CanSrc*`), metadata/template accessors.
- **Dependencies:** `Gst.PluginFeature`, `Gst.Caps`, `GLib.Value` marshaling.
- **Integration role:** Canonical entry point for creating pipeline elements by factory name.
- **Risks:** Property array marshaling (`names`/`values` count alignment) can fail if mismatched; null returns common on missing plugins.
- **Study notes:** Prefer `MakeWithProperties`/`CreateWithProperties` for atomic setup.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/ElementFlags.cs`
- **Purpose:** Bit flags describing element traits and behavior.
- **Important symbols/config:** `LockedState`, `Sink`, `Source`, `ProvideClock`, `RequireClock`, etc.
- **Dependencies:** GType getter.
- **Integration role:** Metadata/behavior checks in pipeline logic.
- **Risks:** Flags are low-level; not all combinations meaningful.
- **Study notes:** Use with factory/type introspection rather than hardcoding assumptions.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/ElementForeachPadFunc.cs`
- **Purpose:** Delegate for iterating pads in `Foreach*Pad` APIs.
- **Important symbols/config:** `delegate bool ElementForeachPadFunc(Gst.Element element, Gst.Pad pad);`
- **Dependencies:** `Gst.Pad`.
- **Integration role:** Callback-driven pad traversal.
- **Risks:** Callback may run under internal locks depending on native implementation.
- **Study notes:** Keep callback fast and non-blocking.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/ElementRemovedHandler.cs`
- **Purpose:** Signal delegate/args for element removal.
- **Important symbols/config:** Args `Element`.
- **Dependencies:** `GLib.SignalArgs`.
- **Integration role:** Dynamic graph teardown handling.
- **Risks:** Event ordering with added/removed may race with user-side collections.
- **Study notes:** Use thread-safe bookkeeping in handlers.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/Event.cs`
- **Purpose:** Full wrapper for `GstEvent` miniobject: creation, parsing, mutation, and metadata access.
- **Important symbols/config:** `Type`, `Timestamp`, `Seqnum`, many `Parse*` methods (`Seek`, `Qos`, `Tag`, `Segment`, etc.), many `New*` constructors (`Eos`, `Seek`, `Caps`, `Custom`, etc.), `WritableStructure`.
- **Dependencies:** `Gst.MiniObject`, `Gst.Structure`, `Gst.Caps`, `Gst.Message`, `Gst.TagList`, `Gst.Stream*`, `GLib` marshaling.
- **Integration role:** Control-plane signaling between pipeline components (upstream/downstream/custom events).
- **Risks:** Large API with mixed ownership rules (`Owned` toggles, copied structs, pointer-returned opaque objects); easy to mis-handle writable vs non-writable events.
- **Study notes:** Pick event-specific parse/new methods instead of generic custom paths where possible.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/EventType.cs`
- **Purpose:** Enum of GStreamer event kinds (with encoded directional/serialization bits).
- **Important symbols/config:** Standard events (`FlushStart`, `StreamStart`, `Seek`, `Eos`) plus custom variants.
- **Dependencies:** `gst_event_type_get_type`.
- **Integration role:** Dispatch key for event parsing/handling logic.
- **Risks:** Numeric values are nontrivial encoded constants; avoid arithmetic assumptions.
- **Study notes:** Always branch by enum name, not hardcoded integers.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/EventTypeFlags.cs`
- **Purpose:** Flag bits describing event behavior (`Upstream`, `Downstream`, `Serialized`, `Sticky`).
- **Important symbols/config:** `EventTypeFlags` enum.
- **Dependencies:** GType getter.
- **Integration role:** Interpreting/constructing event flow semantics.
- **Risks:** Misinterpreting sticky/serialized flags can cause ordering bugs.
- **Study notes:** Pair with `EventType` when designing custom event handling.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/FeatureAddedHandler.cs`
- **Purpose:** Signal delegate/args for plugin feature addition notifications.
- **Important symbols/config:** Args `Feature` (`Gst.PluginFeature`).
- **Dependencies:** `GLib.SignalArgs`.
- **Integration role:** Runtime plugin/feature registry updates.
- **Risks:** Feature availability can change while pipelines are being built.
- **Study notes:** Re-resolve factories if handling dynamic plugin changes.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/FlagSet.cs`
- **Purpose:** Opaque wrapper for `GstFlagSet` and registration helper for flagset types.
- **Important symbols/config:** `GType`, `Register(flags_type)`.
- **Dependencies:** `GLib.Opaque`, native flagset APIs.
- **Integration role:** Supports typed flagset interop in metadata/properties.
- **Risks:** Sparse API surface means behavior is mostly native-defined and undocumented here.
- **Study notes:** Track where returned `GType` is consumed to understand utility.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/FlowReturn.cs`
- **Purpose:** Enum of buffer/data flow outcomes for pad chain functions.
- **Important symbols/config:** Negative error codes (`NotNegotiated`, `Flushing`, etc.) and positive custom success codes.
- **Dependencies:** `gst_flow_return_get_type`.
- **Integration role:** Primary return contract for data-path processing.
- **Risks:** Custom code ranges can conflict semantically across plugins.
- **Study notes:** Distinguish fatal errors from transient flow control statuses.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/Format.cs`
- **Purpose:** Enum of data formats used in seek/query APIs.
- **Important symbols/config:** `Time`, `Bytes`, `Buffers`, `Percent`, etc.
- **Dependencies:** `gst_format_get_type`.
- **Integration role:** Shared unit system across event/query/segment operations.
- **Risks:** Incorrect format pairing yields invalid seek/query conversions.
- **Study notes:** Normalize format choices early in pipeline control logic.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/FormatDefinition.cs`
- **Purpose:** Struct holding metadata for a format (`Value`, `Nick`, `Description`, `Quark`).
- **Important symbols/config:** Plain fields + `Equals/GetHashCode`.
- **Dependencies:** `Gst.Format`.
- **Integration role:** Human-readable format description bridge.
- **Risks:** `Nick/Description` null sensitivity in equality/hash operations.
- **Study notes:** Treat as descriptor object, not a control primitive.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/GapFlags.cs`
- **Purpose:** Flags associated with GAP events.
- **Important symbols/config:** `Data`.
- **Dependencies:** GType getter.
- **Integration role:** Used in `Event.ParseGapFlags` / `Event.GapFlags` setter.
- **Risks:** Minimal enum now; future expansion may require updated handling.
- **Study notes:** Ensure GAP semantics are honored in downstream timing logic.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst/GhostPad.cs`
- **Purpose:** Wrapper for `GstGhostPad` to expose internal pads on bins.
- **Important symbols/config:** Constructors for target/no-target/template variants; `Target` getter; `SetTarget`; static activation helpers.
- **Dependencies:** `Gst.ProxyPad`, `Gst.Pad`, `Gst.PadTemplate`, `Gst.Object`.
- **Integration role:** Key composition primitive for bin encapsulation and external linking.
- **Risks:** Changing targets at runtime can break negotiation/activation if sequencing is wrong; obsolete `Construct()` still exposed.
- **Study notes:** Prefer constructor variants that provide template/direction clarity for robust bin APIs.

