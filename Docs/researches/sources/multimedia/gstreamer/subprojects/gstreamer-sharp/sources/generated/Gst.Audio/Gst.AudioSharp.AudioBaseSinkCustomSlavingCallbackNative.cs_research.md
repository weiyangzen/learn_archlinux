# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Audio/Gst.AudioSharp.AudioBaseSinkCustomSlavingCallbackNative.cs

Source group: `group-025184-b45c8bfaa98b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `AudioRingBuffer.cs`
- **Purpose:** Managed binding for `GstAudioRingBuffer` object lifecycle, state, and I/O operations in `gstaudio-1.0`.
- **Important symbols/config:** Field-backed properties (`Open`, `Acquired`, `Spec`, `State`, `Waiting`, `Segdone`), lifecycle methods (`OpenDevice/Acquire/Start/Pause/Resume/Stop/Release`), data path (`Read`, `Commit`, `Advance`), and callback registration (`CallbackFull`).
- **Dependencies:** `Gst.Object`, `GLib.Opaque`, `GLib.AbiStruct`, many `DllImport` calls into `gstaudio-1.0-0.dll`, plus `AudioRingBufferSpec`, `AudioChannelPosition`, `Caps`.
- **Integration role:** Core audio ringbuffer interop layer used by higher-level audio sink/source wrappers and custom subclass overrides.
- **Risks:** Heavy unsafe pointer arithmetic and ABI offset dependence; generator mismatch risk across GStreamer versions. `Commit_cb` drops native `in_samples` and reconstructs from `data.Length`, which can diverge from native intent. Callback GC-handle lifecycle must be correct to avoid leaks/use-after-free.
- **Study notes:** Read this as two layers: (1) P/Invoke API surface, (2) virtual-method trampolines (`OverrideX` + `OnX`) for subclassing native vfuncs.

### `AudioRingBufferCallback.cs`
- **Purpose:** Public managed delegate type for ringbuffer callback hooks.
- **Important symbols/config:** `AudioRingBufferCallback(AudioRingBuffer rbuf, byte[] data, IntPtr user_data)`.
- **Dependencies:** Used by `AudioRingBuffer.CallbackFull` and wrapper/native delegate bridge code.
- **Integration role:** User-facing callback contract for audio data access.
- **Risks:** Raw `IntPtr user_data` and byte-array marshalling semantics require care.
- **Study notes:** Pair with `Gst.AudioSharp.AudioRingBufferCallbackNative.cs` to understand full managed/native flow.

### `AudioRingBufferFormatType.cs`
- **Purpose:** Enum binding for ringbuffer encoding/container format types.
- **Important symbols/config:** `Raw`, `MuLaw`, `ALaw`, `ImaAdpcm`, `Mpeg`, `Flac`, `Dsd`, etc.; GType registration via `gst_audio_ring_buffer_format_type_get_type`.
- **Dependencies:** `GLib.GType` metadata and `gstaudio` enum type.
- **Integration role:** Used by `AudioRingBufferSpec.Type` and format-specific logic.
- **Risks:** Enum compatibility depends on native library ABI/enum stability.
- **Study notes:** Treat values as native ABI constants, not arbitrary app-level enums.

### `AudioRingBufferSpec.cs`
- **Purpose:** Opaque struct wrapper for ringbuffer configuration (caps, type, info, latency/buffer/segment params).
- **Important symbols/config:** `Caps`, `Type`, `Info`, `LatencyTime`, `BufferTime`, `Segsize`, `Segtotal`, `Seglatency`, plus ABI union metadata (`dsd_format` vs reserved).
- **Dependencies:** `GLib.Opaque`, `AudioInfo`, `Caps`, `DsdFormat`, ABI field metadata.
- **Integration role:** Configuration contract passed into `Acquire/Prepare` paths for audio devices.
- **Risks:** ABI-union/offset correctness is critical; direct field writes bypass validation.
- **Study notes:** This is mostly memory-layout plumbing; semantic validation should happen in native GStreamer.

### `AudioRingBufferState.cs`
- **Purpose:** Enum for ringbuffer runtime state machine.
- **Important symbols/config:** `Stopped`, `Paused`, `Started`, `Error`; GType getter.
- **Dependencies:** Native enum type in `gstaudio`.
- **Integration role:** State interpretation in ringbuffer/device control.
- **Risks:** None beyond enum/version drift.
- **Study notes:** Useful for diagnostics and state-based control flow.

### `AudioSink.cs`
- **Purpose:** Managed subclass binding for `GstAudioSink` with overrideable device/data-path vfuncs.
- **Important symbols/config:** Overridable handlers `OnOpen/Prepare/Unprepare/Close/Write/Delay/Reset/Pause/Resume/Stop`; class ABI vfunc table wiring.
- **Dependencies:** `AudioBaseSink`, `GLib.AbiStruct`, P/Invoke + delegate trampolines.
- **Integration role:** Base interop for implementing/customizing audio output sinks in managed code.
- **Risks:** Vfunc pointer replacement is ABI-sensitive; incorrect overrides can break playback pipeline stability.
- **Study notes:** Mirrors native class vtable shape; compare with `AudioSrc.cs` for symmetry.

### `AudioSinkClassExtension.cs`
- **Purpose:** Struct placeholder for sink class extension/private extension pointer(s).
- **Important symbols/config:** Single pointer field `_clear_all`, `Zero/New`, equality/hash.
- **Dependencies:** Raw marshalling only.
- **Integration role:** Exposes extension blob shape for ABI completeness.
- **Risks:** Minimal semantics here; likely opaque/native-owned.
- **Study notes:** Typically not hand-used by app code.

### `AudioSrc.cs`
- **Purpose:** Managed subclass binding for `GstAudioSrc` with overrideable capture-side vfuncs.
- **Important symbols/config:** `OnOpen/Prepare/Unprepare/Close/Read/Delay/Reset`; class ABI vfunc mapping.
- **Dependencies:** `AudioBaseSrc`, delegate marshalling, `AudioRingBufferSpec`.
- **Integration role:** Base interop for managed audio capture sources.
- **Risks:** Same ABI/vfunc fragility as sink; `InternalRead` throws if base vfunc missing (runtime failure path).
- **Study notes:** Review read timestamp contract (`out ulong timestamp`) carefully when implementing capture logic.

### `AudioStreamAlign.cs`
- **Purpose:** Value-type wrapper for stream timestamp/sample discontinuity alignment helper APIs.
- **Important symbols/config:** `New(rate, alignment_threshold, discont_wait)`, properties (`Rate`, `AlignmentThreshold`, `DiscontWait`, `SamplesSinceDiscont`, `TimestampAtDiscont`), `Process`, `MarkDiscont`.
- **Dependencies:** Native `gst_audio_stream_align_*` APIs; repeated marshal copy-in/copy-out.
- **Integration role:** Timing alignment utility for sources/decoders handling discont/jitter.
- **Risks:** Each call allocates unmanaged memory and round-trips struct state (perf overhead); value-type semantics can surprise (copies).
- **Study notes:** Treat as mutable state machine; avoid unnecessary per-sample calls in hot loops.

### `Constants.cs`
- **Purpose:** Exposes GStreamer audio constants/tokens in C#.
- **Important symbols/config:** caps fragments (`AUDIO_FORMATS_ALL`, `DSD_MEDIA_TYPE`), defaults (`AUDIO_DEF_RATE`, etc.), option keys (`GstAudioConverter.*`, `GstAudioResampler.*`), metadata tag strings.
- **Dependencies:** None runtime beyond consumers.
- **Integration role:** Compile-time constants for caps building, option setting, and metadata conventions.
- **Risks:** Typos/legacy naming from upstream are preserved (e.g., `stop-attenutation` spelling as generated).
- **Study notes:** Prefer these constants over hardcoded strings to reduce mismatch risk.

### `DsdFormat.cs`
- **Purpose:** Enum binding for DSD storage formats.
- **Important symbols/config:** `U8`, `U16le/U16`, `U16be`, `U32le/U32`, `U32be`, `NumDsdFormats`; GType accessor.
- **Dependencies:** Native DSD enum type.
- **Integration role:** Used by DSD conversion/info APIs.
- **Risks:** Aliased enum values (`U16le` and `U16`) may be confusing in logic/UI.
- **Study notes:** Use explicit endian-qualified names in app-facing code.

### `DsdInfo.cs`
- **Purpose:** Struct binding describing DSD stream properties and conversion to/from caps.
- **Important symbols/config:** Fields (`Format`, `Rate`, `Channels`, `Layout`, `ReversedBytes`, `Positions`, `Flags`), constructors (`New`, `NewFromCaps`, `Init`), methods (`ToCaps`, `FromCaps`, `IsEqual`).
- **Dependencies:** `Caps`, `AudioChannelPosition`, `AudioFlags`, native DSD info APIs.
- **Integration role:** Central DSD format metadata bridge between caps negotiation and processing.
- **Risks:** Struct marshaling with fixed arrays; equality uses `Positions.Equals` (reference-style for arrays), not deep-content compare.
- **Study notes:** For robust comparisons, prefer native `IsEqual` or custom deep compare.

### `DsdPlaneOffsetMeta.cs`
- **Purpose:** Struct binding for DSD plane-offset metadata attached to `Gst.Buffer`.
- **Important symbols/config:** `Meta`, `NumChannels`, `NumBytesPerChannel`, `Offsets`, `Info` getter for meta type.
- **Dependencies:** `Gst.Meta`, `Gst.MetaInfo`, DSD meta API.
- **Integration role:** Carries per-channel plane offsets for planar/interleaved DSD handling.
- **Risks:** `Offsets` exposed as scalar `ulong` despite conceptually pointer/array-like native field; easy to misuse.
- **Study notes:** Usually accessed via buffer meta APIs rather than manual field manipulation.

### `Global.cs`
- **Purpose:** Large static wrapper surface for miscellaneous `gstaudio` free functions.
- **Important symbols/config:** Buffer ops (`AudioBufferClip/Map/Truncate`), channel position/mask/reorder helpers, format APIs, IEC61937 helpers, metadata add/get APIs, DSD conversion/info APIs, stream-volume conversion.
- **Dependencies:** Broad: `Gst.Buffer`, `Gst.Caps`, `Gst.Structure`, `AudioInfo`, `AudioResampler`, meta structs, DSD structs/enums.
- **Integration role:** Utility/interop hub used across audio pipeline code.
- **Risks:** Multiple array marshalling methods build temp `int[]` but do not copy results back to enum arrays (e.g., `AudioChannelPositionsFromMask`, `AudioChannelPositionsToValidOrder`) so managed caller may not observe native-mutated values. Also many APIs return structs even on failure paths.
- **Study notes:** Audit each wrapper’s in/out semantics before relying on mutation side effects.

### `Gst.AudioSharp.AudioBaseSinkCustomSlavingCallbackNative.cs`
- **Purpose:** Native/managed bridge for `AudioBaseSinkCustomSlavingCallback`.
- **Important symbols/config:** Native delegate signature, `Invoker` (managed -> native callback), `Wrapper` (native -> managed callback), optional one-shot GCHandle persistence.
- **Dependencies:** `Gst.Audio.AudioBaseSink`, `AudioBaseSinkDiscontReason`, `GLib.ExceptionManager`.
- **Integration role:** Enables custom clock slaving callback interop.
- **Risks:** Lifetime management is delicate; callback exceptions are swallowed via unhandled exception handler path.
- **Study notes:** Pair `PersistUntilCalled()` usage with native callback lifecycle expectations.

### `Gst.AudioSharp.AudioClockGetTimeFuncNative.cs`
- **Purpose:** Bridge for audio clock get-time callback interop.
- **Important symbols/config:** `AudioClockGetTimeFuncNative`, invoker/wrapper pattern, exception path rethrows for non-void callback.
- **Dependencies:** `Gst.Clock`, GLib wrapper resolution.
- **Integration role:** Allows managed time providers for native audio clock hooks.
- **Risks:** Callback object lifetime and thread context are critical.
- **Study notes:** Non-void callback uses “raise then throw” pattern; failures are fatal by design.

### `Gst.AudioSharp.AudioFormatPackNative.cs`
- **Purpose:** Bridge for managed implementations of audio pack functions.
- **Important symbols/config:** Delegate signature with `AudioFormatInfo`, `AudioPackFlags`, source/destination byte arrays.
- **Dependencies:** `AudioFormatInfo` struct marshalling and `GLib.ExceptionManager`.
- **Integration role:** Used when native APIs accept custom pack callbacks.
- **Risks:** Per-callback struct marshal allocation (`StructureToPtrAlloc`) can be expensive.
- **Study notes:** Suitable for control-path callbacks, less ideal for tight per-sample hot paths.

### `Gst.AudioSharp.AudioFormatUnpackNative.cs`
- **Purpose:** Bridge for managed implementations of audio unpack functions.
- **Important symbols/config:** Mirrors pack bridge but with `dest/data` semantics for unpacking.
- **Dependencies:** Same as pack bridge.
- **Integration role:** Custom unpack callback interoperability.
- **Risks:** Same allocation/lifetime/perf considerations as pack wrapper.
- **Study notes:** Keep callback logic allocation-free where possible.

### `Gst.AudioSharp.AudioRingBufferCallbackNative.cs`
- **Purpose:** Bridge between `AudioRingBufferCallback` and native function pointer callback.
- **Important symbols/config:** Native delegate includes `len`; invoker computes `len` from `data.Length`.
- **Dependencies:** `AudioRingBuffer`, GLib object resolution, callback wrapper pattern.
- **Integration role:** Supports `AudioRingBuffer.SetCallbackFull` callback plumbing.
- **Risks:** Invoker ignores managed `user_data` parameter and forwards stored `__data`; ensure this matches expected native user-data model.
- **Study notes:** Distinguish wrapper direction: invoker (managed->native registration), wrapper (native->managed invocation).

### `IStreamVolume.cs`
- **Purpose:** Interface contract for stream volume/mute control.
- **Important symbols/config:** `GetVolume`, `SetVolume`, `Mute` property; separate implementor interface with `[GLib.Property("mute")]`.
- **Dependencies:** `GLib.IWrapper`, adapter class.
- **Integration role:** Shared abstraction for objects implementing GStreamer stream-volume interface.
- **Risks:** None major; depends on correct adapter/object typing.
- **Study notes:** Implementor interface is for GObject-backed classes, not plain C# objects.

### `StreamVolumeAdapter.cs`
- **Purpose:** GInterface adapter binding for `gst_stream_volume_*`.
- **Important symbols/config:** Type registration, `GetObject` adaptation helpers, `Mute` property, `GetVolume/SetVolume`, `ConvertVolume`.
- **Dependencies:** `GLib.GInterfaceAdapter`, `gstaudio` stream-volume APIs, `IStreamVolumeImplementor`.
- **Integration role:** Primary runtime adapter to call stream-volume methods on arbitrary GObjects.
- **Risks:** Runtime type checks can throw if handle lacks interface; adapter wraps implementor object handle directly.
- **Study notes:** Prefer `StreamVolumeAdapter.GetObject(obj)` to safely adapt mixed object types.

### `StreamVolumeFormat.cs`
- **Purpose:** Enum for volume scaling domains.
- **Important symbols/config:** `Linear`, `Cubic`, `Db`.
- **Dependencies:** Used by stream-volume APIs and conversion helpers.
- **Integration role:** Controls interpretation of volume values across UI/control layers.
- **Risks:** Semantic misuse (mixing linear/dB without conversion) can cause loudness bugs.
- **Study notes:** Use `ConvertVolume` before cross-format comparisons or persistence.

