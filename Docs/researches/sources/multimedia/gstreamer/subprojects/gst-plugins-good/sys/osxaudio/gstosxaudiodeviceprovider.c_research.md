# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/osxaudio/gstosxaudiodeviceprovider.c

Source group: `group-025043-71b671cc1477`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/osxaudio/gstatdec.c`
- **Purpose**: Implements `atdec`, a `GstAudioDecoder` using Apple AudioToolbox `AudioQueue` for AAC/MP1/2/3 decode to interleaved `S16LE`/`F32LE`.
- **Important symbols/config**: `gst_atdec_set_format`, `gst_atdec_handle_frame`, `gst_atdec_offline_render`, `gst_caps_to_at_format`; static caps for AAC/MP3/raw; experimental `channel_layouts` table plus runtime channel reordering.
- **Dependencies**: GStreamer audio base classes/caps APIs; AudioToolbox `AudioQueue*` APIs.
- **Integration role**: Sink accepts compressed MPEG audio; source exposes raw PCM; plugged in via plugin registration (`atdec`).
- **Risks**: Channel layout mapping is partly empirical; framed-input assumption in packet description; queue lifecycle errors can break decode path; unsupported/raw formats fall through with warnings.
- **Study notes**: Track `input_position` vs `output_position` logic during draining/flush; inspect error branches for `AudioQueue*` calls.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/osxaudio/gstatdec.h`
- **Purpose**: Declares `GstATDec` type/state for AudioToolbox decoder.
- **Important symbols/config**: `GstATDec` fields (`queue`, `spf`, `input_position`, `output_position`, `at_channel_positions[64]`); type/register macros.
- **Dependencies**: `gstaudiodecoder.h`, AudioToolbox headers.
- **Integration role**: Shared ABI for `gstatdec.c` and plugin registration.
- **Risks**: Macro typo: `GST_IS_ATDEC_CLASS(obj)` references `klass` (identifier mismatch).
- **Study notes**: Confirm macro typo impact in builds with strict warnings.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/osxaudio/gstatenc.c`
- **Purpose**: Implements `atenc`, a `GstAudioEncoder` using AudioToolbox `AudioConverter` for AAC-LC encoding.
- **Important symbols/config**: Properties `bitrate`, `rate-control`, `vbr-quality`; `aac_layouts`; `gst_atenc_fill_buffer`; ASC extraction from magic cookie via MPEG descriptor parsing.
- **Dependencies**: GStreamer audio encoder/base/pbutils/bytereader/queuearray; AudioToolbox `AudioConverter*`.
- **Integration role**: Converts `audio/x-raw` S16 interleaved (limited sample-rate set) to `audio/mpeg` mpeg4 raw with `codec_data`.
- **Risks**: Descriptor parser robustness; runtime bitrate snapping logic; limited sample-rate whitelist; comments note unresolved lookahead/HE-AAC/LD behavior.
- **Study notes**: Validate EOS handling in callback return codes (`noErr` vs `1`) and `used_buffer` lifetime management.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/osxaudio/gstatenc.h`
- **Purpose**: Declares encoder types, rate-control enum, layout helper struct, and encoder state.
- **Important symbols/config**: `GstATEncRateControl`; `GstATEnc` fields (`converter`, output sizing, input queue, EOS state, properties).
- **Dependencies**: AudioToolbox, GStreamer audio/pbutils/base utilities, CoreAudio common header.
- **Integration role**: Shared type contract for `atenc` implementation and plugin API exposure.
- **Risks**: None obvious beyond normal ABI coupling.
- **Study notes**: Enum is marked plugin API in class init; keep stable.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/osxaudio/gstiosaudiosession.h`
- **Purpose**: Declares iOS AVAudioSession helper.
- **Important symbols/config**: `gst_ios_audio_session_setup(gboolean is_src)`.
- **Dependencies**: GStreamer base types only.
- **Integration role**: Called from iOS CoreAudio backend when auto session config is enabled.
- **Risks**: Global session side effects (app-wide).
- **Study notes**: Small API surface; behavior defined in `.m`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/osxaudio/gstiosaudiosession.m`
- **Purpose**: Best-effort AVAudioSession category/activation setup on iOS.
- **Important symbols/config**: `DEFAULT_CAT` (`SoloAmbient`), sets `PlayAndRecord` for sources or `Playback` for sink when default category.
- **Dependencies**: AVFAudio framework.
- **Integration role**: Supports simple playback/capture without app-managed session logic.
- **Risks**: Ignores NSError values; may conflict with complex app session policies.
- **Study notes**: Explicitly documented as non-authoritative setup path.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/osxaudio/gstosxaudio.c`
- **Purpose**: Plugin entrypoint and component registration.
- **Important symbols/config**: `plugin_init`, `GST_PLUGIN_DEFINE`; registers `osxaudiosrc`, `osxaudiosink`, `atdec`, `atenc`, and macOS-only device provider.
- **Dependencies**: Element/device-provider implementation units.
- **Integration role**: Ties all osxaudio pieces into one loadable plugin.
- **Risks**: Uses `ret |= REGISTER(...)`; assumes registration macros return boolean-compatible values.
- **Study notes**: Platform guard controls device-provider availability.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/osxaudio/gstosxaudiodeviceprovider.c`
- **Purpose**: macOS `GstDeviceProvider` for probing/monitoring input/output devices and exposing `GstDevice` objects.
- **Important symbols/config**: probe helpers (`_audio_system_get_devices`, `_audio_device_has_input/output`), watcher callbacks, `gst_osx_audio_device_new`, diff-based add/remove in `update_devices`.
- **Dependencies**: CoreAudio `AudioObject*`; `GstCoreAudio` probing; osxaudio src/sink caps.
- **Integration role**: Enables device discovery and dynamic hotplug updates.
- **Risks**: Device identity comparison relies on display-name + ID; property-listener error paths are warning-only; potential typo in error string (`coult`).
- **Study notes**: Ownership/ref handling around floating refs is carefully documented; good area for regression checks.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/osxaudio/gstosxaudiodeviceprovider.h`
- **Purpose**: Declares provider/device GTypes and structs.
- **Important symbols/config**: `GstOsxAudioDeviceProvider`, `GstOsxAudioDevice`, `GstOsxAudioDeviceType`.
- **Dependencies**: GStreamer core + osx coreaudio common.
- **Integration role**: Header contract for provider/device implementation.
- **Risks**: Multiple typos in include guard (`DEIVCE`), and macro type typo (`GstOsxAudioClass` in `GET_CLASS` macro), possible maintenance hazards.
- **Study notes**: Verify macro usage sites; some typos may be latent if macros unused.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/osxaudio/gstosxaudioelement.c`
- **Purpose**: Defines `GstOsxAudioElement` interface type with IO callback vfunc.
- **Important symbols/config**: `gst_osx_audio_element_get_type`, interface init marks API via `gst_type_mark_as_plugin_api`.
- **Dependencies**: GObject interface system, GStreamer type API.
- **Integration role**: Shared callback contract for src/sink ringbuffer/CoreAudio bridge.
- **Risks**: Minimal; interface-only.
- **Study notes**: `io_proc` default is `NULL`; implementers must set it.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/osxaudio/gstosxaudioelement.h`
- **Purpose**: Interface declaration for osxaudio elements exposing CoreAudio render callback.
- **Important symbols/config**: `GstOsxAudioElementInterface::io_proc` signature mirrors AudioUnit callback.
- **Dependencies**: TargetConditionals, CoreAudio types, AudioUnit.
- **Integration role**: Decouples generic CoreAudio engine from src/sink-specific callbacks.
- **Risks**: Callback ABI mismatch would be high impact.
- **Study notes**: Interface macros are legacy GType-style.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/osxaudio/gstosxaudioringbuffer.c`
- **Purpose**: `GstAudioRingBuffer` subclass managing CoreAudio device open/init/start/stop and buffer memory.
- **Important symbols/config**: acquire path builds `AudioStreamBasicDescription`; SPDIF passthrough handling (`RINGBUFFER_IS_SPDIF`), latency segment sizing, delay query.
- **Dependencies**: `GstCoreAudio` APIs, GStreamer audio ringbuffer base.
- **Integration role**: Runtime bridge between base src/sink classes and CoreAudio backend.
- **Risks**: Manual segment sizing and format flags are sensitive; passthrough constants hardcoded (AC3 bytes/frames).
- **Study notes**: Channel positions intentionally not set here; delegated to AU/CoreAudio behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/osxaudio/gstosxaudioringbuffer.h`
- **Purpose**: Declares ringbuffer type and state.
- **Important symbols/config**: struct contains `GstCoreAudio *core_audio`, `segoffset`; SPDIF format-type macro.
- **Dependencies**: GStreamer audio ringbuffer + coreaudio wrapper.
- **Integration role**: Shared ringbuffer object used by both src/sink.
- **Risks**: None notable in header.
- **Study notes**: `buffer_len` field exists; check if actively used elsewhere.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/osxaudio/gstosxaudiosink.c`
- **Purpose**: `osxaudiosink` element implementation using CoreAudio output.
- **Important symbols/config**: properties (`device`, `unique-id`, `volume`, iOS `configure-session`), accept-caps path incl. AC3/DTS framing checks, payloading IEC61937, IO callback writes from ringbuffer.
- **Dependencies**: GStreamer `GstAudioBaseSink`, audio channel/IEC61937 helpers, `GstCoreAudio`.
- **Integration role**: Playback endpoint; creates ringbuffer+CoreAudio object and handles device/volume lifecycle.
- **Risks**: Real-time callback locking/timing; partial segment handling complexity; volume set depends on ringbuffer availability.
- **Study notes**: State transitions refresh device-id/unique-id from actual opened device.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/osxaudio/gstosxaudiosink.h`
- **Purpose**: Declares sink type/state and sink caps template string.
- **Important symbols/config**: supports raw interleaved formats + framed AC3/DTS passthrough; fields for device identity, volume, optional iOS session config.
- **Dependencies**: GStreamer audio base sink + ringbuffer header.
- **Integration role**: Public element struct for sink implementation.
- **Risks**: None notable in header.
- **Study notes**: `channels` and `audiounit` members are present but core path uses `GstCoreAudio` indirection.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/osxaudio/gstosxaudiosrc.c`
- **Purpose**: `osxaudiosrc` element implementation using CoreAudio input.
- **Important symbols/config**: properties (`device`, `unique-id`, iOS `configure-session`), caps probing from opened ringbuffer, IO callback uses `AudioUnitRender` then writes into ringbuffer with timestamps.
- **Dependencies**: GStreamer `GstAudioBaseSrc`, `GstCoreAudio`, osx element interface.
- **Integration role**: Capture endpoint for microphone/input devices.
- **Risks**: Assumes interleaved capture path (`mBuffers[0]` only); iOS timestamp offset workaround; lock-sensitive callback path.
- **Study notes**: `gst_base_src_set_live(TRUE)` and segment timestamping logic are key to sync behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/osxaudio/gstosxaudiosrc.h`
- **Purpose**: Declares source type/state and src caps template.
- **Important symbols/config**: raw interleaved caps across wide ranges; device/unique-id/configure-session fields.
- **Dependencies**: GStreamer audio base src + ringbuffer.
- **Integration role**: Public struct and macros for src element.
- **Risks**: None notable in header.
- **Study notes**: Max channel range is broad; actual negotiated caps come from device probing.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/osxaudio/gstosxcoreaudio.c`
- **Purpose**: Central cross-platform `GstCoreAudio` object; wraps AudioUnit lifecycle, device selection hooks, timing model, caps probing, and channel-layout translation.
- **Important symbols/config**: `gst_core_audio_open/close/initialize/start/pause/stop`; timing fields (`anchor_hosttime_ns`, `anchor_pend_samples`, `rate_scalar`); listener invalidates cached caps; includes platform impl `.c` by `TARGET_OS_OSX`.
- **Dependencies**: CoreAudio/AudioUnit APIs; common helpers; GStreamer caps/audio utilities.
- **Integration role**: Core backend consumed by ringbuffer, src/sink, device provider.
- **Risks**: Threading around callbacks and cached-caps validity; complex channel-layout conversion edge cases (>16 channels/discrete labels).
- **Study notes**: Distinguish “outer” vs “inner” AudioUnit scope logic; delay calculation differs for src vs sink.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/osxaudio/gstosxcoreaudio.h`
- **Purpose**: Public header for `GstCoreAudio` object, fields, macros, and API.
- **Important symbols/config**: max channels (`64`), scope macros, timing lock macros, function prototypes for device/control/caps/layout operations.
- **Dependencies**: TargetConditionals, CoreAudio/AudioToolbox/AudioUnit, GStreamer audio channels.
- **Integration role**: Shared interface between backend and higher-level elements/providers.
- **Risks**: Large exposed struct increases coupling across compilation units.
- **Study notes**: Platform compatibility shims for older macOS and iOS type aliases are embedded here.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/osxaudio/gstosxcoreaudiocommon.c`
- **Purpose**: Shared helper layer for both HAL and RemoteIO backends: callback setup/teardown, buffer-list alloc/free, device binding, AU format/layout setters, channel-label mapping utilities, property fetch helpers.
- **Important symbols/config**: `gst_core_audio_io_proc_start/stop`, `gst_core_audio_set_channel_layout`, `gst_audio_channel_position_to_core_audio`, reverse mapping with warnings.
- **Dependencies**: AudioUnit/CoreAudio; GStreamer audio-channel APIs.
- **Integration role**: Utility backbone used by platform-specific implementations and probing logic.
- **Risks**: Channel mapping is best-effort and lossy for discrete/unmapped labels; callback lifecycle correctness is critical.
- **Study notes**: Contains important warning logic for unsupported channel labels and order loss.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/osxaudio/gstosxcoreaudiocommon.h`
- **Purpose**: Declarations for common CoreAudio helper functions and cross-file utilities.
- **Important symbols/config**: callback helpers, buffer-list alloc/free, format/layout setters, channel label conversion, macOS property accessors.
- **Dependencies**: `gstosxcoreaudio.h`, GStreamer audio channels.
- **Integration role**: Interface used by `gstosxcoreaudio.c` plus platform-specific implementation files.
- **Risks**: Defines `kAudioObjectPropertyElementMain 0` unconditionally; relies on compatibility intent.
- **Study notes**: `PropertyMutex` supports async stream-format change handling in HAL file.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/osxaudio/gstosxcoreaudiohal.c`
- **Purpose**: macOS HAL-specific backend implementation: device enumeration/selection, SPDIF path management, stream format changes, hog/mixing control, processing start/stop.
- **Important symbols/config**: `_audio_system_get_devices/default_device`, `_acquire_spdif`, `_audio_stream_change_format`, `gst_core_audio_*_impl` methods for HAL.
- **Dependencies**: CoreAudio HAL `AudioObject*`, `AudioDevice*`, stream property APIs.
- **Integration role**: Provides macOS implementation included into `gstosxcoreaudio.c`.
- **Risks**: Complex async format-change/hog-mode flow; global/device-level side effects (mixing disable, hogging); many OSStatus failure points.
- **Study notes**: Pause behavior differs by passthrough vs PCM; SPDIF monitor emits pipeline error if availability disappears.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/osxaudio/gstosxcoreaudioremoteio.c`
- **Purpose**: iOS RemoteIO-specific backend implementation.
- **Important symbols/config**: optional `gst_ios_audio_session_setup`; no device selection/SPDIF; fixed large frame size (`4196`) workaround; pause via drop-flag.
- **Dependencies**: AudioUnit RemoteIO, Objective-C AV session helper.
- **Integration role**: iOS platform backend included into `gstosxcoreaudio.c`.
- **Risks**: Hardcoded frame-size heuristic; relies on app-wide AVAudioSession defaults unless app opts out.
- **Study notes**: Mirrors common PCM flow but strips macOS-specific device and SPDIF complexity.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/osxaudio/meson.build`
- **Purpose**: Build wiring for osxaudio plugin sources, platform source selection, framework deps, and install target.
- **Important symbols/config**: `osxaudio_option`; `subsystem` switch (`macos` adds device provider, iOS adds Objective-C session file); frameworks list (`CoreAudio`, `AudioToolbox`, plus platform extras).
- **Dependencies**: Meson options/environment, GStreamer dep vars, Apple frameworks.
- **Integration role**: Controls whether and how `gstosxaudio` shared library is built and documented.
- **Risks**: Build only on Darwin; platform header checks gate feature availability; Objective-C compile path required on iOS.
- **Study notes**: `plugin_sources` doc list includes both source and header files for plugin metadata/doc tooling.

