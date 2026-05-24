# Research: sources/multimedia/ffmpeg/libavdevice/decklink_common_c.h

Source group: `group-023486-699c9a4d5bf6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/libavdevice/.gitignore`
- **Purpose:** Ignore generated device registration sources: `indev_list.c` and `outdev_list.c`.
- **Important symbols/config:** Two absolute-path ignore entries (`/indev_list.c`, `/outdev_list.c`) scoped to this directory.
- **Dependencies:** Build system code generation step that emits these files.
- **Integration role:** Keeps generated registration artifacts out of VCS while allowing `alldevices.c` to include them.
- **Risks:** If generation fails, includes in `alldevices.c` break; if stale generated files remain locally, behavior may diverge from committed source.
- **Study notes:** Trace where these lists are generated in FFmpeg’s configure/build pipeline.

### FILE: `sources/multimedia/ffmpeg/libavdevice/Makefile`
- **Purpose:** Build manifest for `libavdevice` objects, headers, conditional device modules, and shared-library extras.
- **Important symbols/config:** `OBJS-*` by `CONFIG_*`, `SHLIBOBJS-*`, `SKIPHEADERS-*`, `TESTPROGS-*`.
- **Dependencies:** FFmpeg configure results (`CONFIG_*`, `HAVE_*`), platform toolchain (e.g., `windres`), external libs (ALSA, DeckLink, Pulse, etc.).
- **Integration role:** Central feature gate for which device backends are compiled/linked.
- **Risks:** Mis-set config flags silently drop/retain device support; duplicated objects across static/shared contexts require care (`reverse.o`, `ccfifo.o`).
- **Study notes:** Correlate each `CONFIG_*` with corresponding source file and public device name.

### FILE: `sources/multimedia/ffmpeg/libavdevice/alldevices.c`
- **Purpose:** Registers all compiled input/output devices and exposes typed iterators (audio/video in/out).
- **Important symbols/config:** `avdevice_register_all()`, `next_input()`, `next_output()`, `indev_list`/`outdev_list` includes.
- **Dependencies:** Generated `indev_list.c`/`outdev_list.c`, `avpriv_register_devices`, FFmpeg format structs/classes.
- **Integration role:** Runtime bridge from compiled device modules to discoverable `AVInputFormat`/`AVOutputFormat`.
- **Risks:** Iterator filtering depends on `priv_class->category`; devices missing/incorrect category may be invisible to typed next-functions.
- **Study notes:** Confirm generated list ordering and how category tags are set per device class.

### FILE: `sources/multimedia/ffmpeg/libavdevice/alsa.c`
- **Purpose:** Shared ALSA backend logic for open/close, format mapping, channel reorder, underrun recovery, device listing.
- **Important symbols/config:** `ff_alsa_open/close`, `ff_alsa_xrun_recover`, reorder macros/functions, `DEFAULT_CODEC_ID`, `ALSA_BUFFER_SIZE_MAX`.
- **Dependencies:** ALSA API (`snd_pcm_*`, device hints), `timefilter`, `AVChannelLayout`, packet/memory helpers.
- **Integration role:** Common implementation used by both ALSA demuxer (`alsa_dec.c`) and muxer (`alsa_enc.c`).
- **Risks:** Limited reorder support (selected layouts/codecs only), input reorder unsupported, ALSA plugin quirks, ESTRPIPE unsupported path, `EIO`-heavy error collapsing.
- **Study notes:** Follow how `reorder_buf` grows and where `timefilter` is created/destroyed across capture lifecycle.

### FILE: `sources/multimedia/ffmpeg/libavdevice/alsa.h`
- **Purpose:** ALSA device-private API and state definitions.
- **Important symbols/config:** `AlsaData`, `ff_reorder_func`, open/close/recover/list prototypes, `DEFAULT_CODEC_ID`.
- **Dependencies:** ALSA headers, FFmpeg config/version, `timefilter`, AV device/types.
- **Integration role:** Contract between ALSA common code and ALSA input/output modules.
- **Risks:** ABI coupling of `AlsaData` fields to option offsets and runtime assumptions.
- **Study notes:** Map each `AlsaData` field to where it is initialized/consumed in dec/enc paths.

### FILE: `sources/multimedia/ffmpeg/libavdevice/alsa_dec.c`
- **Purpose:** ALSA capture demuxer (`alsa` input device).
- **Important symbols/config:** `ff_alsa_demuxer`, options (`sample_rate`, deprecated `channels`, `ch_layout`), `audio_read_packet`.
- **Dependencies:** `ff_alsa_open`, `ff_timefilter_*`, ALSA read/delay calls, AV demux internals.
- **Integration role:** Produces raw audio packets with microsecond PTS derived from wallclock and ALSA delay smoothing.
- **Risks:** Uses ALSA period-sized packetization; XRUN recovery resets timing filter; known ALSA plugin incompatibility noted in file header.
- **Study notes:** Inspect PTS path (`av_gettime` - delay, then `ff_timefilter_update`) for drift behavior.

### FILE: `sources/multimedia/ffmpeg/libavdevice/alsa_enc.c`
- **Purpose:** ALSA playback muxer (`alsa` output device).
- **Important symbols/config:** `ff_alsa_muxer`, `audio_write_packet`, `audio_write_frame`, output timestamp callback.
- **Dependencies:** `ff_alsa_open`, reorder support from common ALSA code, ALSA write/delay API.
- **Integration role:** Consumes encoded/uncoded PCM audio frames and writes to ALSA device with optional channel reorder.
- **Risks:** Accepts only one audio stream; planar uncoded frames rejected; EAGAIN/xrun handling may require caller retry logic.
- **Study notes:** Compare DTS tracking (`s->timestamp`) vs. actual hardware delay for sink synchronization semantics.

### FILE: `sources/multimedia/ffmpeg/libavdevice/android_camera.c`
- **Purpose:** Android Camera2 NDK input demuxer (`android_camera`).
- **Important symbols/config:** `AndroidCameraCtx`, async callbacks (`image_available`), options (`video_size`, `framerate`, `camera_index`, `input_queue_size`).
- **Dependencies:** NDK camera/image APIs, atomics, `AVThreadMessageQueue`, raw image copy utilities.
- **Integration role:** Captures YUV frames asynchronously, normalizes to FFmpeg pixel formats (`YUV420P`/`NV12`/`NV21`), queues packets to demux read path.
- **Risks:** Queue overflow drops frames; format detection deferred to first frame; extensive resource lifecycle across many NDK objects; callback-thread error handling is critical.
- **Study notes:** Track open/close ordering and atomic `exit` behavior to verify no callback/use-after-free races.

### FILE: `sources/multimedia/ffmpeg/libavdevice/audiotoolbox.m`
- **Purpose:** AudioToolbox/CoreAudio output muxer (`audiotoolbox`) for Apple platforms.
- **Important symbols/config:** `ATContext`, `AudioQueue` double-buffering with mutex locks, options `list_devices` and `audio_device_index`.
- **Dependencies:** AudioToolbox APIs, CoreAudio device properties, pthread mutexes.
- **Integration role:** Enumerates/selects output device, configures linear PCM format, enqueues packets via AudioQueue callback-driven buffer reuse.
- **Risks:** Device-name string extraction via `CFStringGetCStringPtr` may be NULL depending on backing; buffer allocation path depends on packet size churn; manual resource cleanup paths.
- **Study notes:** Validate format-flag derivation vs FFmpeg codec/sample format combinations and endianness expectations.

### FILE: `sources/multimedia/ffmpeg/libavdevice/avdevice.c`
- **Purpose:** Core libavdevice runtime helpers (control messaging and device enumeration wrappers).
- **Important symbols/config:** `avdevice_app_to_dev_control_message`, `avdevice_dev_to_app_control_message`, `avdevice_list_*`, `avdevice_free_list_devices`.
- **Dependencies:** `ffifmt/ffofmt` private format accessors, option dictionary application, context allocation/free.
- **Integration role:** Public API glue from generic AVFormatContext to device-specific callbacks.
- **Risks:** `ENOSYS` common for unimplemented handlers; wrapper alloc/free must remain symmetric to avoid leaks.
- **Study notes:** Follow temporary dictionary flow in `list_devices_for_context` for option propagation behavior.

### FILE: `sources/multimedia/ffmpeg/libavdevice/avdevice.h`
- **Purpose:** Public API header for libavdevice.
- **Important symbols/config:** registration/iteration APIs, app↔device message enums, device list structs and helper APIs.
- **Dependencies:** libavformat/libavutil public types, version headers.
- **Integration role:** External contract used by applications integrating FFmpeg device backends.
- **Risks:** Message enums imply ABI/API stability burden; documented semantics must match per-device implementations.
- **Study notes:** Cross-check which message types are actually implemented by current devices.

### FILE: `sources/multimedia/ffmpeg/libavdevice/avdeviceres.rc`
- **Purpose:** Windows DLL resource metadata for `libavdevice`.
- **Important symbols/config:** `VERSIONINFO`, `LIBAVDEVICE_VERSION_*`, `FFMPEG_VERSION`, `CONFIG_THIS_YEAR`, build suffix macros.
- **Dependencies:** Windows resource compiler, generated config/version headers.
- **Integration role:** Embeds file/product/version identity in Windows binaries.
- **Risks:** Macro mismatch can produce inconsistent DLL naming/version metadata.
- **Study notes:** Ensure resource version aligns with shared library soname/versioning rules.

### FILE: `sources/multimedia/ffmpeg/libavdevice/avfoundation.m`
- **Purpose:** AVFoundation input demuxer for macOS/iOS (`avfoundation`), supporting video/audio/screen capture.
- **Important symbols/config:** `AVFContext`, Objective-C delegates (`AVFFrameReceiver`, `AVFAudioReceiver`), extensive AVOptions (device selection, pixel format, framerate, screen cursor/clicks, etc.).
- **Dependencies:** AVFoundation/CoreMedia/CoreVideo, dispatch queues, pthread mutex, FFmpeg packet/image helpers.
- **Integration role:** Converts capture session callbacks into FFmpeg packets/streams; supports raw/muxed device paths and screen capture modes.
- **Risks:** Complex cross-thread state (`current_frame`/`current_audio_frame`), manual retain/release lifecycle, runtime capability branches by OS version macros, EAGAIN polling path.
- **Study notes:** Focus on device parsing/selection matrix and first-frame-derived stream config behavior.

### FILE: `sources/multimedia/ffmpeg/libavdevice/caca.c`
- **Purpose:** `caca` output device rendering rawvideo as ASCII art via libcaca.
- **Important symbols/config:** `CACAContext`, dither options (`algorithm`, `antialias`, `charset`, `color`), `list_drivers`, `list_dither`.
- **Dependencies:** libcaca canvas/display/dither APIs, rawvideo RGB24 input.
- **Integration role:** Terminal/window visual output sink for video debugging/novel rendering.
- **Risks:** Strict format constraints (single rawvideo stream, RGB24 only); misconfigured dither/driver fails at runtime.
- **Study notes:** Check option-to-libcaca mapping and fallback behaviors when window size/title omitted.

### FILE: `sources/multimedia/ffmpeg/libavdevice/ccfifo.c`
- **Purpose:** Reuse closed-caption FIFO implementation from libavfilter in libavdevice shared build context.
- **Important symbols/config:** `#include "libavfilter/ccfifo.c"` direct inclusion.
- **Dependencies:** libavfilter internal source availability at build time.
- **Integration role:** Provides duplicated object for modules (notably DeckLink) needing CC FIFO logic.
- **Risks:** Source duplication by inclusion can drift if expectations differ across libraries/build modes.
- **Study notes:** Compare with `Makefile` `SHLIBOBJS` rule to understand when this object is linked.

### FILE: `sources/multimedia/ffmpeg/libavdevice/decklink_common.cpp`
- **Purpose:** Shared DeckLink utility layer for device init/config, mode selection, device listing, and packet queue primitives.
- **Important symbols/config:** `ff_decklink_set_configs`, overloaded `ff_decklink_set_format`, `ff_decklink_list_devices`, queue APIs (`ff_decklink_packet_queue_*`).
- **Dependencies:** Blackmagic DeckLink SDK COM/C++ interfaces, platform-specific iterator creation, FFmpeg packet list internals.
- **Integration role:** Common backbone used by DeckLink input/output modules to avoid duplicated SDK plumbing.
- **Risks:** Heavy API-version conditionals; COM/object lifetime correctness critical; queue overflow policy drops packets; mode matching sensitive to field order/timebase exactness.
- **Study notes:** Trace SDK version macros (`BLACKMAGIC_DECKLINK_API_VERSION`) and compatibility typedefs with installed drivers.

### FILE: `sources/multimedia/ffmpeg/libavdevice/decklink_common.h`
- **Purpose:** C++ shared DeckLink declarations, compatibility shims, context structs, mappings, queue and helper prototypes.
- **Important symbols/config:** `decklink_ctx`, `DecklinkPacketQueue`, format/input/timecode/link mapping tables, API-version typedef aliases.
- **Dependencies:** DeckLink SDK headers, FFmpeg packet/CC FIFO/thread primitives.
- **Integration role:** Central type system tying DeckLink dec/enc/common modules.
- **Risks:** Struct-field coupling across multiple translation units; API-version macro branches can subtly change behavior/capabilities.
- **Study notes:** Review map arrays vs AVOptions enum values in C-facing context to verify option-index alignment.

### FILE: `sources/multimedia/ffmpeg/libavdevice/decklink_common_c.h`
- **Purpose:** C-facing DeckLink option/context bridge shared with C++ implementation.
- **Important symbols/config:** `decklink_cctx` (user options), `DecklinkPtsSource`, `DecklinkSignalLossAction`.
- **Dependencies:** FFmpeg logging/types, DeckLink API version header.
- **Integration role:** Holds parsed AVOptions before translated into `decklink_ctx` runtime state.
- **Risks:** Option value ranges must align with mapping arrays in C++ code; invalid values can degrade to zero/default behaviors.
- **Study notes:** Validate every `decklink_cctx` field is consumed (or intentionally ignored) in read/write headers.

### FILE: `sources/multimedia/ffmpeg/libavdevice/decklink_dec.cpp`
- **Purpose:** DeckLink input demuxer implementation with video/audio capture, optional KLV and teletext/VANC extraction, timecode handling, and autodetect.
- **Important symbols/config:** `decklink_input_callback`, `ff_decklink_read_header/read_packet/read_close`, VANC parsing helpers, `handle_klv`, timestamp source logic.
- **Dependencies:** DeckLink input callbacks, FFmpeg packet/side-data APIs, optional `libzvbi`, common queue/config helpers.
- **Integration role:** Converts SDI/HDMI hardware capture callbacks into FFmpeg streams and packets with metadata/side-data enrichment.
- **Risks:** High complexity callback path; packet queue backpressure drops frames; teletext/VANC parsing format-specific assumptions; timecode availability variability; autodetect timeout behavior.
- **Study notes:** Start with callback `VideoInputFrameArrived` control flow, then map each optional feature gate (`enable_klv`, `teletext_lines`, `tc_format`, `wait_for_tc`).

### FILE: `sources/multimedia/ffmpeg/libavdevice/decklink_dec.h`
- **Purpose:** Public internal header for DeckLink input module entry points.
- **Important symbols/config:** Prototypes for `ff_decklink_read_header/read_packet/read_close/list_input_devices`.
- **Dependencies:** `AVFormatContext`, `AVPacket`, `AVDeviceInfoList`.
- **Integration role:** Interface consumed by registration/unit wiring in DeckLink device module.
- **Risks:** Low; mainly declaration/definition consistency.
- **Study notes:** Verify linkage and registration hooks in corresponding C wrapper/format descriptor files.

