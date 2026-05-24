# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Audio/AudioBaseSinkCustomSlavingCallback.cs

Source group: `group-025183-641345045ee2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `AudioBaseSink.cs`
- **Purpose:** Managed binding for `GstAudioBaseSink` (audio sink base class) with property accessors, virtual hooks, and native method wrappers.
- **Important symbols/config:** `AlignmentThreshold`, `DiscontWait`, `DriftTolerance`, `ProvideClock`, `SlaveMethod`, `CreateRingbuffer()`, `ReportDeviceFailure()`, `CustomSlavingCallback`; virtuals `OnCreateRingbuffer`/`OnPayload`; `abi_info`/`class_abi` field-offset maps.
- **Dependencies:** `gstaudio-1.0-0.dll`, `Gst.Base.BaseSink`, `Gst.AudioRingBuffer`, `Gst.Clock`, `GLib` marshalling/ABI helpers.
- **Integration role:** Core extensibility point for custom audio sinks in C# subclasses; bridges GObject virtual methods and timing/slaving controls.
- **Risks/study notes:** Heavy unsafe offset access and delegate->function-pointer patching are ABI-version sensitive; ownership (`OwnedCopy`, callbacks, `GCHandle`) and unmanaged exception paths need careful review.

## `AudioBaseSinkCustomSlavingCallback.cs`
- **Purpose:** Delegate signature for custom sink clock-slaving logic.
- **Important symbols/config:** `AudioBaseSinkCustomSlavingCallback(sink, etime, itime, requested_skew, discont_reason)`.
- **Dependencies:** `AudioBaseSink`, `AudioBaseSinkDiscontReason`.
- **Integration role:** Passed via `AudioBaseSink.CustomSlavingCallback`.
- **Risks/study notes:** Callback lifetime/GC pinning is handled elsewhere; study timing units and skew semantics in native docs.

## `AudioBaseSinkDiscontReason.cs`
- **Purpose:** Enum binding for discontinuity reasons emitted/consumed by audio sink logic.
- **Important symbols/config:** `NoDiscont`, `NewCaps`, `Flush`, `SyncLatency`, `Alignment`, `DeviceFailure`; GType resolver.
- **Dependencies:** `gstaudio` type registration.
- **Integration role:** Typed reason code in slaving/discontinuity handling.
- **Risks/study notes:** Keep enum values aligned with native ABI.

## `AudioBaseSinkSlaveMethod.cs`
- **Purpose:** Enum binding for sink slave mode selection.
- **Important symbols/config:** `Resample`, `Skew`, `None`, `Custom`; GType resolver.
- **Dependencies:** `gstaudio`.
- **Integration role:** Used by `AudioBaseSink.SlaveMethod`.
- **Risks/study notes:** `Custom` requires callback setup consistency.

## `AudioBaseSrc.cs`
- **Purpose:** Managed binding for `GstAudioBaseSrc` (audio source base class).
- **Important symbols/config:** Timing properties (`BufferTime`, `LatencyTime`, actual-*), `ProvideClock`, `SlaveMethod`, `CreateRingbuffer`, virtual `OnCreateRingbuffer`, `abi_info`/`class_abi`.
- **Dependencies:** `gstaudio`, `Gst.Base.PushSrc`, `AudioRingBuffer`, `Gst.Clock`, `GLib`.
- **Integration role:** Base for custom C# audio source implementations.
- **Risks/study notes:** Same ABI offset and callback override risks as sink side.

## `AudioBaseSrcSlaveMethod.cs`
- **Purpose:** Enum binding for source slaving strategy.
- **Important symbols/config:** `Resample`, `ReTimestamp`, `Skew`, `None`.
- **Dependencies:** `gstaudio` GType.
- **Integration role:** Backing enum for `AudioBaseSrc.SlaveMethod`.
- **Risks/study notes:** Ensure native enum parity.

## `AudioBuffer.cs`
- **Purpose:** Struct wrapper for mapped audio buffer view and utility functions.
- **Important symbols/config:** Fields `Info`, `NSamples`, `NPlanes`, `Buffer`; APIs `Map`, `Unmap`, `Clip`, `ReorderChannels`, `Truncate`.
- **Dependencies:** `Gst.Buffer`, `Gst.Segment`, `AudioInfo`, `AudioChannelPosition`, map flags.
- **Integration role:** Low-level data-plane helper for sample access and channel/layout operations.
- **Risks/study notes:** Repeated alloc/copy of struct to native pointers; null checks are sparse (e.g., `buffer.Owned=false` before null test in some methods).

## `AudioCdSrc.cs`
- **Purpose:** Binding for CD audio source element with URI-handler behavior.
- **Important symbols/config:** Properties `Device`, `Mode`, `Track`, `Tags`; virtuals `OnOpen/OnClose/OnReadSector`; `AddTrack`; URI methods (`Uri`, `UriType`, `SetUri`).
- **Dependencies:** `Gst.Base.PushSrc`, `Gst.IURIHandler`, `gstaudio` + `gstreamer` core URI APIs.
- **Integration role:** Allows managed subclassing of CD sector reading and exposing CD device as source.
- **Risks/study notes:** Device I/O callbacks cross managed/unmanaged boundary; URI set raises `GException` on error.

## `AudioCdSrcMode.cs`
- **Purpose:** Enum for CD source read mode.
- **Important symbols/config:** `Normal`, `Continuous`.
- **Dependencies:** `gstaudio` GType.
- **Integration role:** Backing enum for `AudioCdSrc.Mode`.
- **Risks/study notes:** Mode semantics depend on native element behavior.

## `AudioCdSrcTrack.cs`
- **Purpose:** Struct describing CD track metadata.
- **Important symbols/config:** `IsAudio`, `Num`, `Start`, `End`, `Tags`.
- **Dependencies:** `Gst.TagList`.
- **Integration role:** Input to `AudioCdSrc.AddTrack`.
- **Risks/study notes:** Equality/hash rely on reference equality for `Tags`; reserved fields imply ABI forward-compat layout.

## `AudioChannelMixer.cs`
- **Purpose:** Opaque wrapper for native channel mixer object.
- **Important symbols/config:** `IsPassthrough`, unmanaged free override.
- **Dependencies:** `gstaudio`, `GLib.Opaque`.
- **Integration role:** Runtime audio channel remap/downmix utility instance.
- **Risks/study notes:** No constructor helpers here; lifecycle correctness depends on external creator APIs.

## `AudioChannelMixerFlags.cs`
- **Purpose:** Flags enum for channel mixer configuration.
- **Important symbols/config:** non-interleaved and unpositioned input/output flags.
- **Dependencies:** `gstaudio` GType.
- **Integration role:** Passed to native mixer creation/config APIs elsewhere.
- **Risks/study notes:** Bitflag combinations may materially alter buffer interpretation.

## `AudioChannelPosition.cs`
- **Purpose:** Canonical enum of channel positions.
- **Important symbols/config:** Full set from `Mono/FrontLeft/.../TopSurroundRight`; includes sentinel values (`None`, `Invalid`).
- **Dependencies:** `gstaudio` GType.
- **Integration role:** Used in format descriptions, reorder/downmix operations.
- **Risks/study notes:** Negative sentinel values require careful handling in custom logic.

## `AudioClippingMeta.cs`
- **Purpose:** Struct binding for audio clipping metadata on buffers.
- **Important symbols/config:** `Format`, `Start`, `End`, static `Info`.
- **Dependencies:** `Gst.Meta`, `Gst.MetaInfo`, `gstaudio`.
- **Integration role:** Carries clipping boundaries through pipeline metadata.
- **Risks/study notes:** Interpretation of units depends on `Format`.

## `AudioClock.cs`
- **Purpose:** Managed wrapper/subclass for `GstAudioClock`.
- **Important symbols/config:** ctor with `AudioClockGetTimeFunc`, fields `Func`/`UserData`, methods `Adjust`, `Invalidate`, `Reset`, `Time`.
- **Dependencies:** `Gst.SystemClock`, callback wrapper in `Gst.AudioSharp`, `gstaudio`.
- **Integration role:** Custom audio-driven clock source for sync.
- **Risks/study notes:** Callback/user-data ownership and thread-safety are critical; ABI field peeking for function pointer is fragile.

## `AudioClockGetTimeFunc.cs`
- **Purpose:** Delegate type for audio clock time provider.
- **Important symbols/config:** `ulong AudioClockGetTimeFunc(Gst.Clock clock)`.
- **Dependencies:** `Gst.Clock`.
- **Integration role:** Used by `AudioClock` constructor.
- **Risks/study notes:** Must be deterministic/real-time safe for clock quality.

## `AudioConverter.cs`
- **Purpose:** Value-type wrapper around native audio converter state.
- **Important symbols/config:** `New(flags,in_info,out_info,config)`, frame conversion helpers, `MaxLatency`, `IsPassthrough`, `SupportsInplace`, `UpdateConfig`, `Reset`.
- **Dependencies:** `AudioInfo`, `Gst.Structure`, `gstaudio`.
- **Integration role:** Central format/rate conversion utility in managed pipelines.
- **Risks/study notes:** Struct-based wrapper repeatedly marshals full value to temporary native memory; null checks for `config` are weak (`config.Owned=false` before null guard).

## `AudioConverterFlags.cs`
- **Purpose:** Flags for converter behavior.
- **Important symbols/config:** `InWritable`, `VariableRate`.
- **Dependencies:** `gstaudio` GType.
- **Integration role:** Input to converter construction.
- **Risks/study notes:** `VariableRate` implies dynamic config update paths.

## `AudioDecoder.cs`
- **Purpose:** Large binding for `GstAudioDecoder` base class with full virtual method surface and utility API.
- **Important symbols/config:** Properties (`MaxErrors`, `MinLatency`, `Plc`, `Tolerance`, etc.), many virtuals (`OnParse`, `OnHandleFrame`, `OnSetFormat`, events/queries/allocation hooks), operational helpers (`FinishFrame`, `SetOutputFormat`, `Negotiate`, allocator/tag/caps APIs), ABI field maps.
- **Dependencies:** `Gst.Element`, pads/events/queries/caps, `Gst.Base.Adapter`, `AudioInfo`, `gstaudio`, `GLib` ABI/interop.
- **Integration role:** Primary base for implementing custom decoders in C# with deep pipeline interaction hooks.
- **Risks/study notes:** High complexity and many callback boundaries; incorrect ownership or flow-return handling can break pipeline state; unsafe field offsets tied to exact native struct layout.

## `AudioDitherMethod.cs`
- **Purpose:** Enum for dithering algorithm choice.
- **Important symbols/config:** `None`, `Rpdf`, `Tpdf`, `TpdfHf`.
- **Dependencies:** `gstaudio` GType.
- **Integration role:** Used in quantization/conversion option structures.
- **Risks/study notes:** Audio quality/perf tradeoffs depend on method.

## `AudioDownmixMeta.cs`
- **Purpose:** Struct binding for downmix metadata.
- **Important symbols/config:** `FromPosition`, `ToPosition`, `FromChannels`, `ToChannels`, `Matrix`, static `Info`.
- **Dependencies:** `Gst.Meta`, `AudioChannelPosition`.
- **Integration role:** Encodes channel transform intent/coefficients on buffers.
- **Risks/study notes:** `SizeConst=0` array marshalling indicates flexible-array patterns; managed interpretation may be limited without custom handling.

## `AudioEncoder.cs`
- **Purpose:** Binding for `GstAudioEncoder` base class plus `Gst.IPreset`.
- **Important symbols/config:** Properties (`HardResync`, `PerfectTimestamp`, `Tolerance`, frame/sample limits, lookahead, etc.), many virtual hooks (`OnSetFormat`, `OnHandleFrame`, query/event/allocation hooks), encode helpers (`FinishFrame`, `SetOutputFormat`, `SetHeaders`, `Negotiate`), preset CRUD APIs.
- **Dependencies:** `Gst.Element`, `Gst.IPreset`, `gstaudio`, `gstreamer` preset API, caps/query/event types.
- **Integration role:** Main managed extension base for custom encoders with lifecycle, negotiation, and preset persistence support.
- **Risks/study notes:** Similar to decoder: callback/ownership complexity is high; preset APIs involve native strings and editability constraints.

## `AudioFilter.cs`
- **Purpose:** Binding for `GstAudioFilter` base transform.
- **Important symbols/config:** `Info` field access, virtual `OnSetup(AudioInfo)`, static `AddAudioPadTemplate`.
- **Dependencies:** `Gst.Base.BaseTransform`, `AudioInfo`, `gstaudio`.
- **Integration role:** Lightweight base for format-aware audio transforms.
- **Risks/study notes:** `Info` accessed via struct offset; setup override should respect negotiated format invariants.

## `AudioFlags.cs`
- **Purpose:** Enum for audio info flags.
- **Important symbols/config:** `Unpositioned`.
- **Dependencies:** `gstaudio` GType.
- **Integration role:** Used in `AudioInfo.Flags`.
- **Risks/study notes:** Flag impacts channel-position assumptions.

## `AudioFormat.cs`
- **Purpose:** Enum of supported audio sample formats.
- **Important symbols/config:** Integer/float widths and endian variants; alias members (`S16` == `S16le`, etc.).
- **Dependencies:** `gstaudio` GType.
- **Integration role:** Core type in `AudioInfo`, converters, resamplers.
- **Risks/study notes:** Aliases are host-endian conventions; portability requires explicit endianness awareness.

## `AudioFormatFlags.cs`
- **Purpose:** Flags describing format characteristics.
- **Important symbols/config:** `Integer`, `Float`, `Signed`, `Complex`, `Unpack`.
- **Dependencies:** `gstaudio` GType.
- **Integration role:** Part of `AudioFormatInfo`.
- **Risks/study notes:** Drives pack/unpack/processing path selection.

## `AudioFormatInfo.cs`
- **Purpose:** Struct describing detailed audio format properties and helper function pointers.
- **Important symbols/config:** Fields `Width/Depth/Endianness/Silence/UnpackFormat`, delegates `UnpackFunc` and `PackFunc`, `FillSilence`.
- **Dependencies:** `AudioFormat`, `AudioFormatFlags`, native callback wrappers.
- **Integration role:** Low-level format metadata for conversion and sample packing.
- **Risks/study notes:** Function pointer delegate mapping is sensitive; struct equality/hash on arrays/delegates is shallow/reference-based.

## `AudioFormatPack.cs`
- **Purpose:** Delegate signature for packing canonical samples into target format.
- **Important symbols/config:** `(AudioFormatInfo, AudioPackFlags, byte[] src, byte[] data, int n_length)`.
- **Dependencies:** `AudioFormatInfo`, `AudioPackFlags`.
- **Integration role:** Exposed through `AudioFormatInfo.PackFunc`.
- **Risks/study notes:** Buffer length and alignment handling must be strict.

## `AudioFormatUnpack.cs`
- **Purpose:** Delegate signature for unpacking samples into canonical representation.
- **Important symbols/config:** `(AudioFormatInfo, AudioPackFlags, byte[] dest, byte[] data, int n_length)`.
- **Dependencies:** `AudioFormatInfo`, `AudioPackFlags`.
- **Integration role:** Exposed through `AudioFormatInfo.UnpackFunc`.
- **Risks/study notes:** Same buffer-safety concerns as pack path.

## `AudioInfo.cs`
- **Purpose:** Opaque wrapper for `GstAudioInfo` format descriptor plus conversion helpers.
- **Important symbols/config:** Mutable fields (`Finfo`, `Flags`, `Layout`, `Rate`, `Channels`, `Bpf`), methods `SetFormat`, `ToCaps`, `FromCaps`, `Convert`, `Copy`, constructors/new/init, ABI map including channel positions.
- **Dependencies:** `gstaudio`, `Gst.Caps`, `AudioFormatInfo`, enums for layout/flags/positions.
- **Integration role:** Central format contract object shared across most audio bindings.
- **Risks/study notes:** Mixed direct field pokes and API methods; `Finfo` setter allocates unmanaged structure without visible free path in setter.

## `AudioLayout.cs`
- **Purpose:** Enum for channel layout organization.
- **Important symbols/config:** `Interleaved`, `NonInterleaved`.
- **Dependencies:** `gstaudio` GType.
- **Integration role:** Used by `AudioInfo.Layout` and converter/resampler flags.
- **Risks/study notes:** Must match actual buffer memory layout to avoid corruption.

## `AudioLevelMeta.cs`
- **Purpose:** Struct for per-buffer audio level metadata.
- **Important symbols/config:** `Level`, `VoiceActivity`, static `Info`.
- **Dependencies:** `Gst.Meta`.
- **Integration role:** Telemetry/analysis metadata in pipelines.
- **Risks/study notes:** Level scale/meaning requires native convention lookup.

## `AudioMeta.cs`
- **Purpose:** Struct binding for per-buffer audio layout metadata.
- **Important symbols/config:** `Info`, `Samples`, `Offsets`.
- **Dependencies:** `Gst.Meta`, `AudioInfo`.
- **Integration role:** Describes audio planes/offsets for buffer consumers.
- **Risks/study notes:** `Offsets` is a flexible array (`SizeConst=0`), so generic marshalling may not fully expose all entries safely.

## `AudioNoiseShapingMethod.cs`
- **Purpose:** Enum for noise-shaping strategy.
- **Important symbols/config:** `None`, `ErrorFeedback`, `Simple`, `Medium`, `High`.
- **Dependencies:** `gstaudio` GType.
- **Integration role:** Quantization/conversion tuning.
- **Risks/study notes:** Quality/CPU tradeoff setting.

## `AudioPackFlags.cs`
- **Purpose:** Flags for pack/unpack behavior.
- **Important symbols/config:** `TruncateRange`.
- **Dependencies:** `gstaudio` GType.
- **Integration role:** Used by `AudioFormatPack/Unpack`.
- **Risks/study notes:** Truncation can clip audio content if misused.

## `AudioQuantize.cs`
- **Purpose:** Opaque wrapper around native quantizer state.
- **Important symbols/config:** `Reset`, unmanaged free.
- **Dependencies:** `gstaudio`, `GLib.Opaque`.
- **Integration role:** Stateful quantization helper in conversion pipelines.
- **Risks/study notes:** No constructor/config APIs in this file; lifecycle depends on external creators.

## `AudioQuantizeFlags.cs`
- **Purpose:** Flags enum for quantizer setup.
- **Important symbols/config:** `NonInterleaved`.
- **Dependencies:** `gstaudio` GType.
- **Integration role:** Passed to quantizer creation/config APIs.
- **Risks/study notes:** Must align with buffer layout assumptions.

## `AudioResampler.cs`
- **Purpose:** Opaque wrapper for resampler operations and configuration.
- **Important symbols/config:** `New(...)`, `Resample`, `GetInFrames/GetOutFrames`, `MaxLatency`, `Update`, `Reset`, `OptionsSetQuality`.
- **Dependencies:** `gstaudio`, `AudioFormat`, `AudioResamplerMethod/Flags`, `Gst.Structure`.
- **Integration role:** Core sample-rate conversion engine used by higher-level audio elements.
- **Risks/study notes:** `Resample` uses raw `IntPtr` buffers; caller must guarantee correct memory layout and frame counts.

## `AudioResamplerFilterInterpolation.cs`
- **Purpose:** Enum for filter interpolation strategy.
- **Important symbols/config:** `None`, `Linear`, `Cubic`.
- **Dependencies:** `gstaudio` GType.
- **Integration role:** Option key for resampler tuning structures.
- **Risks/study notes:** Interpolation mode impacts quality/CPU.

## `AudioResamplerFilterMode.cs`
- **Purpose:** Enum for resampler filter mode.
- **Important symbols/config:** `Interpolated`, `Full`, `Auto`.
- **Dependencies:** `gstaudio` GType.
- **Integration role:** Resampler option selection.
- **Risks/study notes:** `Auto` behavior depends on native heuristics.

## `AudioResamplerFlags.cs`
- **Purpose:** Flags for resampler input/output layout and behavior.
- **Important symbols/config:** `NonInterleavedIn`, `NonInterleavedOut`, `VariableRate`.
- **Dependencies:** `gstaudio` GType.
- **Integration role:** Passed to `AudioResampler.New`.
- **Risks/study notes:** Wrong flag combinations can produce invalid buffer interpretation or timing.

## `AudioResamplerMethod.cs`
- **Purpose:** Enum for resampling algorithm selection.
- **Important symbols/config:** `Nearest`, `Linear`, `Cubic`, `BlackmanNuttall`, `Kaiser`.
- **Dependencies:** `gstaudio` GType.
- **Integration role:** Primary quality/performance knob for `AudioResampler`.
- **Risks/study notes:** High-quality methods increase latency/CPU; check with `MaxLatency` and pipeline timing constraints.

