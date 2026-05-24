# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/FFMPEGAudioConverter.h

Source group: `group-024521-5e73349a4185`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/AMFXInput.h`
- **Purpose:** Defines an AMF interface for virtual game controller input injection (Xbox-like) plus haptic callback handling.
- **Key symbols/config:** `AMFXInputState`, `AMFXInputHaptic`, button bitmasks `AMF_XINPUT_GAMEPAD_*`, `AMFXInputController` (`SetState`, `GetState`, `SetCallback`, `Terminate`), exported factory symbol name `AMF_XINPUT_CREATE_CONTROLLER_FUNCTION_NAME`.
- **Dependencies:** `../core/Interface.h`; uses AMF base ABI macros/types (`AMF_RESULT`, `AMF_STD_CALL`, `AMF_DECLARE_IID`).
- **Integration role:** Likely loaded dynamically via `AMFXInputCreateController_Fn` to attach controller emulation to media/interactive pipelines.
- **Risks:** ABI-sensitive C/C++ split; button values must match Windows XInput exactly; reserved fields imply forward-compatibility contract.
- **Study notes:** Trace where `"AMFXInputCreateController"` is `dlsym/GetProcAddress`’d and confirm callback lifetime/threading rules.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/Ambisonic2SRenderer.h`
- **Purpose:** Declares Ambisonic (4-channel) to stereo renderer component.
- **Key symbols/config:** Component ID `AMFAmbisonic2SRendererHW`; mode enum (`SIMPLE`, `HRTF_AMD0`, `HRTF_MIT1`); static I/O properties (`InSampleRate`, `InChannels=4`, `OutChannels=2`); dynamic orientation/index properties (`Theta/Phi/Rho`, `w/x/y/z`).
- **Dependencies:** `public/include/components/Component.h`; factory `AMFCreateComponentAmbisonic`.
- **Integration role:** Audio post-process node converting first-order ambisonics to stereo in AMF pipeline.
- **Risks:** Strong format/channel assumptions (4->2, FLTP); misconfigured channel order (`w/x/y/z`) can spatially distort output.
- **Study notes:** Verify property mutability at runtime (which require pre-`Init`) in implementation docs/tests.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/AudioCapture.h`
- **Purpose:** Defines audio capture component properties and creation API.
- **Key symbols/config:** Source select `AUDIOCAPTURE_SOURCE` (mic vs desktop), device selection (`DEVICE_ACTIVE/COUNT/NAME`), stream format knobs (`CODEC`, `SAMPLERATE`, `SAMPLES`, `BITRATE`, `CHANNELS`, `LAYOUT`, `FORMAT`, `BLOCKALIGN`, `FRAMESIZE`), low-latency + current-time interface.
- **Dependencies:** `Component.h`; returns `amf::AMFComponent`.
- **Integration role:** AMF input node for microphone or loopback capture feeding encoders/muxers.
- **Risks:** Property comment references `AUDIOCAPTURE_CAPTURE` but symbol is not present (doc drift); device index behavior may be platform/backend specific.
- **Study notes:** Check how `DEVICE_ACTIVE=-1` discovery is consumed by callers and what defaults are applied if device is unavailable.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/Capture.h`
- **Purpose:** Generic capture device abstraction (video/audio/screen/SDI) and device manager.
- **Key symbols/config:** `AMF_CAPTURE_DEVICE_TYPE_ENUM`; device properties (`DeviceType`, `DeviceName`); `AMFCaptureDevice` (`Start/Stop`, inherits `AMFComponentEx`); `AMFCaptureManager` (`Update`, `GetDeviceCount`, `GetDevice`); `AMFCreateCaptureManager`.
- **Dependencies:** `../../../public/include/components/Component.h`.
- **Integration role:** Discovery/control layer over capture backends before handing streams into AMF component graph.
- **Risks:** C interface section appears inconsistent/malformed (e.g., `Update` signature typo, `AMFCapture` vs `AMFCaptureDevice` struct naming), suggesting header quality issues for pure-C consumers.
- **Study notes:** Prefer C++ path in practice; if C API is needed, validate against compiled SDK headers.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/ChromaKey.h`
- **Purpose:** Declares chroma-key compositing component and tunable parameters.
- **Key symbols/config:** Component ID `AMFChromaKey`; key color/ranges (`COLOR`, `RANGE_*`), spill suppression, luma threshold, output format/memory type, optional color adjustment/edge/bokeh/debug, positioning (`PosX`, `PosY`), multi-input count.
- **Dependencies:** `public/include/components/Component.h`; factory `AMFCreateComponentChromaKey` returns `AMFComponentEx`.
- **Integration role:** Foreground/background compositing stage in live/video pipelines.
- **Risks:** Many loosely typed `amf_uint64` properties increase misconfiguration risk; misspellings in comments indicate possible doc/runtime mismatch.
- **Study notes:** Confirm actual expected color-space for key color encoding (comment says YUV green key).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/ColorSpace.h`
- **Purpose:** Central color/HDR taxonomy used across decoder/converter/encoder properties.
- **Key symbols/config:** Enums for color profiles, primaries, transfer characteristics, matrix coefficients, bit depth, range; `AMFHDRMetadata` struct and C++ equality operator; shared property keys `ColorTransferChar`, `ColorPrimaries`, `ColorRange`, `HdrMetadata`.
- **Dependencies:** `../core/Platform.h` for base AMF types/macros.
- **Integration role:** Canonical metadata contract carried on surfaces/components through pipeline stages.
- **Risks:** Enum aliases/deprecations can hide behavior differences; wrong range/transfer propagation causes visible color errors.
- **Study notes:** Map these enums to codec VUI/SEI and GStreamer caps metadata translation points.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/Component.h`
- **Purpose:** Core AMF component interfaces (lifecycle, I/O, caps, properties) for all processing nodes.
- **Key symbols/config:** `AMFComponent`, `AMFComponentEx`, `AMFInput`, `AMFOutput`, `AMFDataAllocatorCB`, optimization callback; common stream enums/properties (`AMF_STREAM_*`, codec IDs, video/audio stream params).
- **Dependencies:** Core AMF headers (`Data.h`, `PropertyStorageEx.h`, `Surface.h`, `Context.h`) and `ComponentCaps.h`.
- **Integration role:** Foundation ABI every concrete component (decoder/encoder/capture/filter) implements.
- **Risks:** COM-like lifetime semantics (`Acquire/Release`) and async `SubmitInput`/`QueryOutput` contract require strict ownership/thread handling.
- **Study notes:** Understand expected return codes (`AMF_REPEAT`, drain/flush behavior) in implementations for correct pipeline control.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/ComponentCaps.h`
- **Purpose:** Capability introspection interfaces for component I/O formats and acceleration.
- **Key symbols/config:** `AMF_ACCELERATION_TYPE`, `AMFIOCaps` (size ranges, alignments, formats, memory types, interlace support), `AMFCaps` (`GetAccelerationType`, `GetInputCaps`, `GetOutputCaps`).
- **Dependencies:** `Interface.h`, `PropertyStorage.h`, `Surface.h`.
- **Integration role:** Runtime negotiation and validation before initializing AMF components.
- **Risks:** Caps are runtime/backend dependent; assuming fixed capabilities can break across GPUs/drivers.
- **Study notes:** Check how gst-amf maps these caps into GStreamer pad caps and allocation decisions.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/CursorCapture.h`
- **Purpose:** Minimal interface for acquiring cursor image as surface.
- **Key symbols/config:** `AMFCursorCapture::AcquireCursor(AMFSurface**)`, `Reset()`, IID.
- **Dependencies:** Implicit AMF core types/interfaces (no explicit include here).
- **Integration role:** Companion feature for display capture/recording overlays.
- **Risks:** Missing explicit includes means include-order dependence; cursor acquisition cadence/thread model unspecified here.
- **Study notes:** Find concrete implementation to determine pixel format, hotspot metadata, and sync with captured frame timestamps.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/DisplayCapture.h`
- **Purpose:** API and properties for desktop duplication capture component.
- **Key symbols/config:** Factory `AMFCreateComponentDisplayCapture`; component ID `AMFDisplayCapture`; capture modes (`KEEP_FRAMERATE`, `WAIT_FOR_PRESENT`, `GET_CURRENT_SURFACE`); monitor index/framerate/rotation/dirty rect options; output-surface metadata (`DirtyRects`, frame index, flip timestamp).
- **Dependencies:** `Component.h`.
- **Integration role:** Primary desktop frame source for streaming/recording pipelines.
- **Risks:** Mode semantics affect latency and frame pacing; typo in `FlipTimesamp` key can propagate integration bugs if callers expect corrected spelling.
- **Study notes:** Verify behavior for `DuplicateOutput`, dirty rect attachments, and DCC flag across DXGI/DWM scenarios.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/FFMPEGAudioConverter.h`
- **Purpose:** Property namespace for FFmpeg-backed audio conversion component.
- **Key symbols/config:** Component ID `AudioConverterFFMPEG`; symmetric `In_*` / `Out_*` audio fields (bitrate, sample rate, channels, sample format, layout, block align).
- **Dependencies:** No includes; relies on shared AMF property system and AMF audio enums.
- **Integration role:** Adapter between differing audio formats around decoder/encoder/muxer.
- **Risks:** Header-only constants provide no validation rules; defaults may be placeholders (`0`/`UNKNOWN`) requiring explicit setup.
- **Study notes:** Confirm which fields are mandatory versus inferred by implementation.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/FFMPEGAudioDecoder.h`
- **Purpose:** Property contract for FFmpeg audio decoder component.
- **Key symbols/config:** ID `AudioDecoderFFMPEG`; toggles `EnableDebug`, `EnableDecoding`; input codec/extradata/format/seek properties; output format properties.
- **Dependencies:** Relies on FFmpeg codec IDs via comments and AMF property framework.
- **Integration role:** Decodes demuxed compressed audio into PCM-like buffers for processing/encode.
- **Risks:** Dual-format properties can drift from stream reality; seek semantics depend on demux timestamps/keyframes.
- **Study notes:** Inspect how extradata and seek are mapped into ffmpeg `AVCodecContext` behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/FFMPEGAudioEncoder.h`
- **Purpose:** Property namespace for FFmpeg audio encoder.
- **Key symbols/config:** ID `AudioEncoderFFMPEG`; toggles `EnableDebug`, `EnableEncoding`; codec selection `CodecID`; `In_*` PCM config and `Out_*` encoded config + `Out_ExtraData`.
- **Dependencies:** AMF property storage; FFmpeg codec identifiers.
- **Integration role:** Encodes captured/processed audio for muxing/streaming.
- **Risks:** Input/output defaults may conflict with chosen codec capabilities; missing explicit ranges in header.
- **Study notes:** Validate negotiated sample format/layout with downstream muxer to avoid implicit resampling.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/FFMPEGComponents.h`
- **Purpose:** Platform-dependent FFmpeg AMF component library filename constants.
- **Key symbols/config:** `FFMPEG_DLL_NAME` (`amf-component-ffmpeg64.dll` / `...32.dll` / `...so`).
- **Dependencies:** Compile-time platform macros.
- **Integration role:** Used for runtime loading of FFmpeg-backed component module.
- **Risks:** Hardcoded names can fail with packaging/versioned sonames.
- **Study notes:** Locate loader code to confirm search paths and fallback behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/FFMPEGEncoderAV1.h`
- **Purpose:** Declares FFmpeg AV1 encoder component ID.
- **Key symbols/config:** `FFMPEG_ENCODER_AV1`.
- **Dependencies:** None.
- **Integration role:** Selector string for `CreateComponent`/factory resolution.
- **Risks:** Minimal header; all behavioral properties likely shared elsewhere or unsupported.
- **Study notes:** Compare with HEVC/H264 FFmpeg headers to see if AV1 has extra tunables in implementation only.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/FFMPEGEncoderH264.h`
- **Purpose:** Declares FFmpeg H264 encoder component ID.
- **Key symbols/config:** `FFMPEG_ENCODER_H264`.
- **Dependencies:** None.
- **Integration role:** Factory key for FFmpeg H264 encode component.
- **Risks:** No parameter namespace here; integration must rely on generic stream/component properties.
- **Study notes:** Check whether AMF-style H264 controls are mapped or only FFmpeg defaults are used.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/FFMPEGEncoderHEVC.h`
- **Purpose:** Declares FFmpeg HEVC encoder component ID.
- **Key symbols/config:** `FFMPEG_ENCODER_HEVC`.
- **Dependencies:** None.
- **Integration role:** Factory selector for software/FFmpeg HEVC encode path.
- **Risks:** Same as other minimal FFmpeg ID headers: low discoverability of tunables.
- **Study notes:** Inspect implementation for property passthrough strategy and codec-option mapping.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/FFMPEGFileDemuxer.h`
- **Purpose:** Property contract for FFmpeg demuxer component.
- **Key symbols/config:** ID `DemuxerFFMPEG`; source selection (`Path`, `Url`, `Listen`), frame windowing (`StartFrame`, `FramesNumber`, `Duration`), stream mode toggle, stream/buffer metadata keys (`BufferType`, `BufferStreamIndexType`), video PAR/codec fields.
- **Dependencies:** Uses common stream properties defined in `Component.h`.
- **Integration role:** Entry component splitting file/network input into audio/video packet streams.
- **Risks:** Ambiguity between `Path` and `Url`; stream mode affects synchronization model.
- **Study notes:** Verify how timestamps and stream index are translated into AMF buffers for downstream components.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/FFMPEGFileMuxer.h`
- **Purpose:** Property contract for FFmpeg muxer/output component.
- **Key symbols/config:** ID `MuxerFFMPEG`; destination (`Path`, `Url`, `Listen`), stream enables (`EnableVideo`, `EnableAudio`), timing interface, rotation metadata, trim-use hint.
- **Dependencies:** AMF component property system.
- **Integration role:** Final packaging/output stage for encoded streams.
- **Risks:** Wrong enable flags can silently drop tracks; URL/listen mode implies protocol-specific behavior not documented here.
- **Study notes:** Check how `CurrentTimeInterface` is used for PCR/PTS and whether muxer enforces monotonic timestamps.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/FFMPEGVideoDecoder.h`
- **Purpose:** Property namespace for FFmpeg video decoder.
- **Key symbols/config:** ID `VideoDecoderFFMPEG`; toggles (`EnableDecoding`), core stream params (`CodecID`, `ExtraData`, `Resolution`, `BitRate`, `FrameRate`, `SeekPosition`), color transfer property.
- **Dependencies:** AMF stream/color enums (`AMF_STREAM_CODEC_ID_ENUM`, transfer enum).
- **Integration role:** Software decode fallback or non-UVD codec path.
- **Risks:** Color metadata propagation limited in this header (only transfer char key is listed).
- **Study notes:** Confirm if primaries/range/HDR metadata also pass through via shared surface properties.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/FRC.h`
- **Purpose:** Frame rate conversion component configuration (interpolation/presentation modes).
- **Key symbols/config:** Component ID `AMFFRC`; engine enum (`DX12`, `OPENCL`, `DX11`); mode/profile/MV-search enums; properties for output size, fallback, indicator, profile, future-frame dependency.
- **Dependencies:** AMF type system; likely consumes `AMF_MEMORY_TYPE` and `AMFSize`.
- **Integration role:** Motion interpolation stage for smoother playback/streaming.
- **Risks:** `UseFutureFrame=true` improves quality at latency cost; engine selection may be hardware/backend constrained.
- **Study notes:** Evaluate latency-quality tradeoffs and whether mode is safe for real-time interactive pipelines.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/HQScaler.h`
- **Purpose:** High-quality up/downscaler component property definitions.
- **Key symbols/config:** ID `AMFHQScaler`; algorithm enum (bilinear/bicubic/VideoSR variants/point); engine type, output size, aspect/fill/sRGB controls, sharpness, frame-rate hint.
- **Dependencies:** AMF memory/surface/color types.
- **Integration role:** Spatial scaling/enhancement stage before encode/present.
- **Risks:** Enum alias (`FSR` deprecated to `VIDEOSR1_0`) can confuse feature selection; strong quality/perf differences across engines.
- **Study notes:** Validate algorithm availability by caps or runtime errors per GPU generation.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/MediaSource.h`
- **Purpose:** Abstract seekable media source interface.
- **Key symbols/config:** `AMFMediaSource` methods for seek/position/duration, min/max bounds, frame<->pts mapping, frame-access support; `AMF_SEEK_TYPE` enum.
- **Dependencies:** `public/include/core/Interface.h`.
- **Integration role:** Optional control plane for demux-like components to support scrubbing and bounded playback.
- **Risks:** Precise seek behavior (`PREV/NEXT/KEYFRAME`) depends on backend indexing; frame mapping may be unavailable or approximate.
- **Study notes:** Check which concrete AMF components expose this via `QueryInterface`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/PreAnalysis.h`
- **Purpose:** Defines pre-analysis module settings/outputs used standalone or with encoders.
- **Key symbols/config:** Scene/static detection sensitivity enums, activity/AQ/TAQ/high-motion enums; properties for engine, lookahead depth, detection toggles, QP hints, CAQ strength; standalone outputs (`PAActivityMap`, scene/static detect flags).
- **Dependencies:** AMF property and memory types; referenced by encoder headers.
- **Integration role:** Adaptive analysis feeding rate-control and quality decisions.
- **Risks:** Some properties explicitly fail in standalone mode; easy to misuse if caller doesn’t know encoder-coupled-only keys.
- **Study notes:** Track which encoder modes actually honor PA settings (notes mention constrained applicability).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/PreProcessing.h`
- **Purpose:** Pre-encode filtering/preprocessing configuration.
- **Key symbols/config:** ID `AMFPreProcessing`; engine/output memory type, adaptive filter enable + strength/sensitivity, target bitrate/frame-rate hints.
- **Dependencies:** AMF memory and rate types.
- **Integration role:** Noise/detail balancing stage before encoding to improve compression efficiency.
- **Risks:** Property name `PPOutputFormat` maps to memory type (naming confusion); over-filtering can blur detail.
- **Study notes:** Verify if defaults differ by usage profile and whether filter cost affects real-time constraints.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/SupportedCodecs.h`
- **Purpose:** Interface for runtime enumeration of supported input/output codecs.
- **Key symbols/config:** `AMFSupportedCodecs` with `GetInputCodecAt`/`GetOutputCodecAt`; returned `AMFPropertyStorage` uses keys `SUPPORTEDCODEC_ID`, `SUPPORTEDCODEC_SAMPLERATE`.
- **Dependencies:** `public/include/core/Interface.h`.
- **Integration role:** Dynamic capability discovery for UI/config or auto-negotiation.
- **Risks:** Caller must iterate until `AMF_OUT_OF_RANGE`; returned codec property schema is minimal.
- **Study notes:** Check which components implement this and what additional keys (if any) appear in returned property storages.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/VQEnhancer.h`
- **Purpose:** Video quality enhancer (FCR-focused) property definitions.
- **Key symbols/config:** ID `AMFVQEnhancer`; engine/output size keys; FCR attenuation/radius/split-view controls; default attenuation constant.
- **Dependencies:** AMF memory/size types.
- **Integration role:** Post-process enhancement stage for perceived sharpness/clarity.
- **Risks:** Typo in key `"AMF_VIDEI_ENHANCER_ENGINE_TYPE"` suggests potential integration mistakes; parameter ranges partly implicit.
- **Study notes:** Confirm exact property key spelling expected by runtime (header typo may be authoritative ABI).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/VideoCapture.h`
- **Purpose:** Video capture component properties + factory.
- **Key symbols/config:** Device enumeration/selection (`VideoCapDeviceCount/Name/Active`), decode codec selector (`CodecID`), frame size property; `AMFCreateComponentVideoCapture`.
- **Dependencies:** AMF context/component types.
- **Integration role:** Captures live camera/device streams into AMF component graph.
- **Risks:** `VIDEOCAP_CODEC` comment references UVD codec string defaults, implying tight coupling to decoder naming.
- **Study notes:** Verify whether active device expects name or index (comment/value typing suggests name string).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/VideoConverter.h`
- **Purpose:** Video format/scale/colorspace/HDR conversion component contract.
- **Key symbols/config:** ID `AMFVideoConverter`; scale/tonemapping enums; format/memory/output size/rect/aspect/fill keys; SDR profile and linear RGB toggles; extensive input/output HDR/color override properties and decoder-metadata usage flag.
- **Dependencies:** `Component.h`, `ColorSpace.h`.
- **Integration role:** Central transform stage between decode/capture and encode/render with color management.
- **Risks:** Many overlapping color metadata sources (component vs surface vs decoder) can conflict; deprecated output tonemapping key still present.
- **Study notes:** Build precedence matrix (which property wins) and test HDR->SDR and SDR->HDR paths explicitly.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/VideoDecoderUVD.h`
- **Purpose:** Hardware video decoder component IDs and configuration (UVD/HW codecs).
- **Key symbols/config:** Decoder IDs for MPEG2/4, VC1, H264, HEVC, VP9, AV1; reorder/timestamp/adaptive-resolution settings; color/HDR metadata keys; low-latency and SmartAccess Video properties; capabilities keys (streams, HW instances, SAV support).
- **Dependencies:** `Component.h`, `ColorSpace.h`.
- **Integration role:** Primary GPU decode path feeding converter/encoder/presenter.
- **Risks:** Reorder/latency settings interact with stream structure; deprecated IDs/properties still present; adaptive resolution pool sizing must be tuned.
- **Study notes:** Validate surface pool sizing (`DPB + transit`) and timestamp mode selection for target latency and sync behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/VideoEncoderAV1.h`
- **Purpose:** Full AV1 hardware encoder property/capability API.
- **Key symbols/config:** Large enum/property set for usage/profile/level/RC/latency/alignment/frame types/headers/tile output/AQ/LTR/temporal layers; dynamic per-frame controls (force type, ROI, LTR refs) and extensive feedback metrics (PSNR/SSIM/statistics/block Q-index map); capability keys for throughput, limits, feature support.
- **Dependencies:** `Component.h`, `ColorSpace.h`, `PreAnalysis.h`.
- **Integration role:** Modern GPU encode path with fine-grained control and telemetry.
- **Risks:** Very high configuration surface; many defaults are “depends on usage”, so implicit behavior can change when usage preset changes.
- **Study notes:** Start from usage preset then override minimally; document static-vs-dynamic property timing and feedback enable costs.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/VideoEncoderHEVC.h`
- **Purpose:** HEVC hardware encoder configuration/capability API.
- **Key symbols/config:** Usage/profile/tier/level enums; RC, quality preset, header insertion, LTR, output mode; static session keys and dynamic bitrate/GOP/QP/feedback/ROI controls; caps for throughput, streams, temporal layers, slice output, SmartAccess.
- **Dependencies:** `Component.h`, `ColorSpace.h`, `PreAnalysis.h`.
- **Integration role:** GPU HEVC encode stage for low-latency and quality-focused workloads.
- **Risks:** Backward-compat aliases/deprecated keys (e.g., preanalysis alias) can cause ambiguity; bool/int dual semantics on some keys (`NominalRange`).
- **Study notes:** Normalize on non-deprecated names and test compatibility with older runtime versions only if required.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/VideoEncoderVCE.h`
- **Purpose:** H.264/AVC (and SVC variant) hardware encoder API with extensive controls.
- **Key symbols/config:** Component IDs `AMFVideoEncoderVCE_AVC/SVC`; enums for usage/profile/level/RC/quality/picture type/output mode; static session controls and dynamic RC/GOP/motion/temporal-layers; per-frame directives (force type, insert SPS/PPS/AUD, ROI, LTR), rich output stats and caps.
- **Dependencies:** `Component.h`, `ColorSpace.h`, `PreAnalysis.h`.
- **Integration role:** Legacy/ubiquitous AMF encoder path for AVC workloads, including cloud-gaming style low-latency tuning.
- **Risks:** Very broad API with deprecated/legacy properties; typo-preserving constants and historical compatibility keys increase integration complexity.
- **Study notes:** Define a constrained preset matrix (latency vs quality vs bitrate mode) and avoid setting conflicting knobs unless required.

