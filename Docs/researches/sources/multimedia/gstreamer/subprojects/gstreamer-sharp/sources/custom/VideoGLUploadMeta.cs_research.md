# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/custom/VideoGLUploadMeta.cs

Source group: `group-025173-b6fd12b880b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `Adapter.cs`
- **Purpose:** Adds managed byte-copy helpers on top of `Gst.Base.Adapter` for pulling buffered data into C# arrays.
- **Important symbols/config:** `gst_adapter_copy`, `gst_adapter_map`, `Copy(int offset, int size)`, `Map()`.
- **Dependencies:** `gstbase-1.0-0.dll`, `System.Runtime.InteropServices.Marshal`, existing `Handle` from generated partial.
- **Integration role:** Convenience interop layer used by higher-level managed code to inspect adapter contents without manual pointer handling.
- **Risks:** `Copy()` allocates with `AllocHGlobal` but never frees; `Map()` calls `gst_adapter_map` but no matching unmap; `gst_adapter_copy` signature with `out IntPtr` looks suspicious vs native API expectations.
- **Study notes:** Verify native ownership/lifetime contracts and whether `Copy` should pass preallocated memory pointer by value, not `out`.

## `AppSink.cs`
- **Purpose:** Adds a simple constructor to instantiate `appsink` elements by name.
- **Important symbols/config:** `AppSink(string name)`, `ElementFactory.MakeRaw("appsink", name)`, `Raw`.
- **Dependencies:** `Gst.ElementFactory`, generated `AppSink` base constructor and raw-handle plumbing.
- **Integration role:** Reduces boilerplate when creating sink endpoints in managed pipelines.
- **Risks:** No null/error check if factory creation fails (`Raw == IntPtr.Zero` path deferred).
- **Study notes:** Confirm how generated base class handles null raw pointers and throws.

## `AppSrc.cs`
- **Purpose:** Adds a simple constructor to instantiate `appsrc` elements by name.
- **Important symbols/config:** `AppSrc(string name)`, `ElementFactory.MakeRaw("appsrc", name)`.
- **Dependencies:** `Gst.ElementFactory` and generated partial `AppSrc`.
- **Integration role:** Entry-point helper for pushing app-provided buffers into GStreamer pipelines.
- **Risks:** Same as `AppSink`: missing explicit failure handling on null raw element.
- **Study notes:** Check expected appsrc default properties in surrounding code (format, is-live, block, caps).

## `Application.cs`
- **Purpose:** Initializes GStreamer, checks minimum supported runtime version, and registers custom managed↔GType mappings.
- **Important symbols/config:** `MIN_GSTREAMER_MINOR = 14`, static GType registrations (`List`, `Fraction`, ranges, `DateTime`, `Promise`, WebRTC type), `Init`, `InitCheck`.
- **Dependencies:** `gstreamer-1.0-0.dll` (`gst_init`, `gst_init_check`), `GLib.Marshaller`, `Gst.Version`.
- **Integration role:** Global bootstrap path that must run before most other API usage.
- **Risks:** Version check happens after init call; `Init(ref string[] argv)` does not marshal modified argv back to managed strings; exception path may leave user uncertain whether partial init occurred.
- **Study notes:** Validate that all registered custom GTypes are available in this build flavor (not all submodules are always enabled).

## `AudioFilter.cs`
- **Purpose:** Exposes class-level pad-template registration for audio filter subclasses.
- **Important symbols/config:** `gst_audio_filter_class_add_pad_templates`, `AddPadTemplates(Caps allowed_caps)`.
- **Dependencies:** `gstaudio-1.0-0.dll`, `LookupGType().GetClassPtr()`.
- **Integration role:** Plugin/element class setup helper for managed custom audio filters.
- **Risks:** Runtime misuse if called outside class-init lifecycle or with invalid caps.
- **Study notes:** Confirm call timing requirements for class metadata/template registration in managed subclass patterns.

## `Bin.cs`
- **Purpose:** Adds convenience overloads for multi-element add/remove and a default constructor.
- **Important symbols/config:** `Bin() : this(null)`, `Add(params Element[])`, `Remove(params Element[])`.
- **Dependencies:** Generated single-element `Add`/`Remove`.
- **Integration role:** Simplifies pipeline assembly/teardown code readability.
- **Risks:** Stops on thrown exception mid-loop, potentially leaving partial topology changes.
- **Study notes:** Check whether caller code expects transactional behavior (it is not transactional).

## `Buffer.cs`
- **Purpose:** Provides extraction helpers and a byte[]-based constructor for `Gst.Buffer`.
- **Important symbols/config:** `gst_buffer_extract`, `gst_buffer_extract_dup`, `gst_buffer_new_wrapped`, `Extract`, `ExtractDup`, `Buffer(byte[])`.
- **Dependencies:** `gstreamer-1.0-0.dll`, `GLib.Marshaller`, `Marshal.Copy`.
- **Integration role:** Central managed buffer IO bridge for copying to/from native buffer memory.
- **Risks:** `Marshal.Copy` length cast to `int` may overflow for large buffers; ownership semantics of `gst_buffer_new_wrapped` must match allocator used; no null checks on inputs.
- **Study notes:** Verify whether allocator pair (`GLib.Marshaller.Malloc` vs native free callback expectations) is ABI-safe on all targets.

## `Bus.cs`
- **Purpose:** Adds default-priority `AddWatch` convenience overload.
- **Important symbols/config:** `G_PRIORITY_DEFAULT = 0`, `AddWatchFull`.
- **Dependencies:** Existing bus watch implementation and GLib main-loop semantics.
- **Integration role:** Enables quick bus message monitoring without explicit priority arguments.
- **Risks:** Implicit main-loop dependency may surprise callers in non-GLib-loop contexts.
- **Study notes:** Audit call sites for thread/main-context correctness.

## `Caps.cs`
- **Purpose:** Makes `Gst.Caps` enumerable over contained `Structure` items.
- **Important symbols/config:** indexer `this[uint index]`, nested `StructureEnumerator`, `IEnumerable.GetEnumerator()`.
- **Dependencies:** `Size`, `GetStructure`.
- **Integration role:** Improves idiomatic C# iteration for caps inspection.
- **Risks:** Enumerator throws generic argument exceptions for pre-first/out-of-range states rather than standard `InvalidOperationException`.
- **Study notes:** Consider generic `IEnumerable<Structure>` upgrade if target framework supports it broadly.

## `DeviceProvider.cs`
- **Purpose:** Exposes class metadata APIs for managed device-provider elements.
- **Important symbols/config:** `AddMetadata`, `AddStaticMetadata`, `SetMetadata`, `SetStaticMetadata`.
- **Dependencies:** `gstreamer-1.0-0.dll`, `LookupGType().GetClassPtr()`, `GLib.Marshaller`.
- **Integration role:** Plugin identity/description registration used by discovery infrastructure.
- **Risks:** No argument validation for null/empty metadata strings; class-init timing assumptions are implicit.
- **Study notes:** Compare semantics of “static” vs non-static metadata in native API and plugin lifecycle.

## `DynamicSignal.cs`
- **Purpose:** Implements dynamic GObject signal connection/disconnection and runtime signal emission from managed code.
- **Important symbols/config:** `DynamicSignal.Connect/Disconnect/Emit`, `SignalInfo`, `ObjectSignalKey`, `GTypeSignalKey`, custom closure marshal `OnMarshal`.
- **Dependencies:** `gobject-2.0-0.dll`, `glib-2.0-0.dll`, `GLib.Value`, reflection (`Delegate`, `MethodInfo`, `ParameterInfo`).
- **Integration role:** Core dynamic signal bridge used by `Gst.Object` helper APIs.
- **Risks:** Static `Hashtable` state is not thread-safe; closure size hardcoded (`64`) is brittle; parameter type check in `Emit` appears wrong (`given_type.IsSubclassOf(given_type)`), effectively rejecting many subtype-compatible cases.
- **Study notes:** This is high-impact interop code; prioritize review of lifetime management (`GCHandle`, closure ownership) and multithreaded behavior.

## `Element.cs`
- **Purpose:** Adds multi-element link/unlink helpers and class metadata/pad-template registration wrappers.
- **Important symbols/config:** static `Link(params Element[])`, `Unlink(params Element[])`, metadata setters/adders, `AddPadTemplate`.
- **Dependencies:** `gstreamer-1.0-0.dll`, `LookupGType`, `PadTemplate.OwnedHandle`.
- **Integration role:** Used both in runtime pipeline composition and managed plugin class definition.
- **Risks:** `Link` returns false on first failure but leaves previously linked pairs connected; no rollback.
- **Study notes:** For robust pipeline construction, caller may need explicit cleanup on partial link failure.

## `ElementFactory.cs`
- **Purpose:** Exposes raw element creation helper with managed string marshaling.
- **Important symbols/config:** `MakeRaw(factoryname, name)`, underlying `gst_element_factory_make`.
- **Dependencies:** generated P/Invoke for `gst_element_factory_make`, `GLib.Marshaller`.
- **Integration role:** Foundation utility used by constructors like `AppSrc`/`AppSink`.
- **Risks:** Returns raw pointer directly with no validation/logging on factory lookup failure.
- **Study notes:** Central choke point for optional diagnostics if element creation issues occur.

## `FFTF32.cs`
- **Purpose:** Wraps GStreamer FFT F32 context creation and operations.
- **Important symbols/config:** `gst_fft_f32_new`, `gst_fft_f32_fft`, `gst_fft_f32_window`, methods `Fft`, `Window`.
- **Dependencies:** `gstfft-1.0-0.dll`, `GLib.Opaque` base handle ownership.
- **Integration role:** Provides managed access to DSP utilities likely used in analysis plugins/apps.
- **Risks:** No argument-length validation between `timedata` and `freqdata`; misuse can produce undefined native behavior.
- **Study notes:** Confirm expected output array sizing for real-valued FFT API contract.

## `Global.cs`
- **Purpose:** Adds human-readable time formatting helpers for `long`/`ulong`.
- **Important symbols/config:** `TimeFormat(ulong)`, `TimeFormat(long)`, `Gst.Constants.SECOND`.
- **Dependencies:** `Gst.Constants`.
- **Integration role:** Utility formatting for UI/logging of GStreamer timestamps.
- **Risks:** Final segment uses `time % 60`, which is likely not fractional seconds when `time` is nanoseconds; formatting may be misleading.
- **Study notes:** Decide intended format (`HH:MM:SS:ns?`) and normalize consistently.

## `Iterator.cs`
- **Purpose:** Bridges `Gst.Iterator` to `IEnumerable` with retry/resync behavior.
- **Important symbols/config:** `gst_iterator_next`, `Next(ref Value)`, nested `Enumerator` with `seen` cache and `Resync` handling.
- **Dependencies:** `gstreamer-1.0-0.dll`, `GLib.Value`, iterator base API.
- **Integration role:** Enables idiomatic C# iteration over GStreamer collections.
- **Risks:** Reuses one enumerator instance per `Iterator` object (non-standard, stateful reuse); `seen` keying on `GLib.Value` may have equality/boxing quirks.
- **Study notes:** Verify whether `IEnumerator` contract expectations matter for target consumers (LINQ, nested loops, concurrent iteration).

## `MapInfo.cs`
- **Purpose:** Adds managed data accessors to mapped buffer metadata struct.
- **Important symbols/config:** `Data` property (copy get/set), `DataPtr`.
- **Dependencies:** backing fields `_data`, `Size` from generated partial struct.
- **Integration role:** Low-level memory bridge when buffers are mapped for read/write.
- **Risks:** Setter copies `value.Length` bytes without checking `Size`; potential overflow/corruption if caller passes too much data.
- **Study notes:** Add/verify bounds checks in higher-level wrappers before write path.

## `Message.cs`
- **Purpose:** Adds parsing helpers for error messages and stream-status object access.
- **Important symbols/config:** `gst_message_parse_error`, `ParseError`, `StreamStatusObject` property getters/setters.
- **Dependencies:** `gstreamer-1.0-0.dll`, `GLib.GException`, `GLib.Value`.
- **Integration role:** Bus message handling convenience for diagnostics and stream-status introspection.
- **Risks:** Ownership/freeing of returned debug/error structures is not explicit; potential native memory leak if not freed by wrapper elsewhere.
- **Study notes:** Confirm native API requires `g_error_free`/`g_free` and whether generator code already handles that elsewhere.

## `MiniObject.cs`
- **Purpose:** Wraps replace/take/make-writable operations for miniobjects.
- **Important symbols/config:** `Replace`, `Take`, `MakeWritable`, P/Invokes to `gst_mini_object_*`.
- **Dependencies:** `gstreamer-1.0-0.dll`, miniobject handle/refcount semantics.
- **Integration role:** Used for safe mutation and ownership transfer patterns on buffers/events/caps-like miniobjects.
- **Risks:** Native `replace/take` APIs usually expect pointer-to-pointer; current signatures using plain `IntPtr` look potentially incorrect; `MakeWritable` ref/unref path is delicate.
- **Study notes:** High-priority ABI audit against exact C signatures in current GStreamer headers.

## `NavigationAdapter.cs`
- **Purpose:** Utility to extract all navigation commands from a query into a managed array.
- **Important symbols/config:** `ParseCommands`, `QueryParseCommandsLength`, `QueryParseCommandsNth`.
- **Dependencies:** existing query parser methods in partial class, `Gst.Query`.
- **Integration role:** Simplifies video navigation command handling in UIs/interactive sinks.
- **Risks:** Returns false on first per-item failure after partial fill; callers must treat output as invalid on false.
- **Study notes:** Decide whether partial results should be exposed or always discarded.

## `Object.cs`
- **Purpose:** Extends `Gst.Object` with dynamic property indexer and dynamic signal helpers.
- **Important symbols/config:** `PropertyExists` cache, indexer `this[string property]`, `Connect/Disconnect/Emit` passthrough to `DynamicSignal`.
- **Dependencies:** `gobject-2.0-0.dll` (`g_object_class_find_property`), `GLib.Value`, `DynamicSignal`.
- **Integration role:** Primary ergonomic layer for property/signal interaction in managed code.
- **Risks:** Property cache only stores positive hits; lookup path (`Marshal.ReadIntPtr(Handle)`) is low-level and potentially fragile; setter forbids null even for nullable properties.
- **Study notes:** Validate property lookup class pointer derivation and null-property semantics against expected GObject behavior.

## `Pad.cs`
- **Purpose:** Adds typed accessors for pad caps and flags.
- **Important symbols/config:** `[GLib.Property("caps")] Caps`, typed `PadFlags Flags` wrapper over base flags.
- **Dependencies:** generated `GetProperty`, base `Flags`.
- **Integration role:** Makes pad inspection/manipulation more strongly typed in managed code.
- **Risks:** `Caps` getter assumes property exists and cast is valid; exceptions propagate directly.
- **Study notes:** Review if caps reads should be defensive for dynamically changing pads.

## `Pipeline.cs`
- **Purpose:** Convenience default constructor forwarding to named constructor with `null`.
- **Important symbols/config:** `Pipeline() : this(null)`.
- **Dependencies:** generated/main `Pipeline(string name)` constructor.
- **Integration role:** Minimal ergonomic improvement for pipeline creation.
- **Risks:** None significant in this snippet.
- **Study notes:** Ensure unnamed pipeline behavior matches expected bus/clock naming diagnostics.

## `TagList.cs`
- **Purpose:** Provides indexers, tag enumeration, and object-based add helper for tag lists.
- **Important symbols/config:** indexers `this[string tag, uint index]`, `this[string tag]`, `Tags`, `Add(TagMergeMode, string, object)`.
- **Dependencies:** `CopyValue`, `GetValueIndex`, `NTags`, `NthTagName`, `Tag.Exists`, `GLib.Value`.
- **Integration role:** Common metadata access path for audio/video tags.
- **Risks:** `Add` relies on runtime `GLib.Value` conversion and may fail for unsupported CLR types; getter returns `null` on copy failure (ambiguous vs real null-valued tags).
- **Study notes:** Consider typed helpers for common tags to reduce conversion/runtime errors.

## `Value.cs`
- **Purpose:** Implements managed wrappers/converters for GStreamer-specific value types (`Fraction`, numeric ranges, `Date`, `List`, `Array`).
- **Important symbols/config:** per-type `GType` properties, explicit cast operators to `GLib.Value`, `SetGValue` methods, rich arithmetic for `Fraction`.
- **Dependencies:** `gstreamer-1.0-0.dll`, `glib-2.0-0.dll`, `GLib.Value`, `Marshal`.
- **Integration role:** Critical type-system bridge enabling custom Gst value types in properties/caps/tags/signals.
- **Risks:** `Fraction.Denominator` setter checks wrong variable (`denominator` field, not incoming `value`), allowing invalid zero; `Date.SetGValue` frees with generic marshaller free, which may mismatch `g_date_new_dmy` allocator expectations.
- **Study notes:** This file underpins many conversions; targeted tests for round-trip correctness and memory ownership are high value.

## `Version.cs`
- **Purpose:** Exposes cached runtime GStreamer version components and descriptive string.
- **Important symbols/config:** static fields `major/minor/micro/nano`, `Description`, `gst_version`, `gst_version_string`.
- **Dependencies:** `gstreamer-1.0-0.dll`, `GLib.Marshaller`.
- **Integration role:** Used by `Application.CheckVersion` and runtime diagnostics.
- **Risks:** Version captured at static init time only; not a practical issue unless multiple runtimes can be rebound (unlikely).
- **Study notes:** Good low-risk utility; mostly stable.

## `VideoGLUploadMeta.cs`
- **Purpose:** Adds equality comparison helper for `VideoGLTextureUploadMeta`.
- **Important symbols/config:** `Equals(VideoGLTextureUploadMeta other)` comparing `Meta`, `TextureOrientation`, `NTextures`, `TextureType`.
- **Dependencies:** struct fields from generated partial type.
- **Integration role:** Supports comparing GL texture upload metadata instances in managed logic/tests.
- **Risks:** Equality excludes any fields not listed here (if struct grows), possibly leading to false-equal outcomes.
- **Study notes:** If used in collections, also check whether `GetHashCode`/`IEquatable<T>` are implemented consistently elsewhere.

