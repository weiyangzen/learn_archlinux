# Research: sources/multimedia/ffmpeg/libavdevice/pulse_audio_common.c

Source group: `group-023488-cb2fcc31dead`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavdevice/kmsgrab.c`
- **Purpose:** DRM/KMS screen-capture input device (`kmsgrab`) producing `AV_PIX_FMT_DRM_PRIME` wrapped `AVFrame` packets.
- **Key symbols/config:** `KMSGrabContext`; `kmsgrab_get_fb()` vs `kmsgrab_get_fb2()` path; options `device`, `format`, `format_modifier`, `crtc_id`, `plane_id`, `framerate`; demuxer `ff_kmsgrab_demuxer`.
- **Dependencies/integration:** libdrm (`drmMode*`, PRIME fd export), FFmpeg hwdevice/hwframes (`AV_HWDEVICE_TYPE_DRM`, `AVHWFramesContext`), libavformat demuxer callbacks.
- **Risks/study notes:** Runtime fails on plane/fb changes (format/size instability), modifier mismatches, missing privileges/caps; important lifetime pattern is DRM fd ownership via `AVDRMFrameDescriptor` buffer free callback.

## `sources/multimedia/ffmpeg/libavdevice/lavfi.c`
- **Purpose:** Virtual input demuxer that treats a libavfilter graph as a source (`lavfi` indev).
- **Key symbols/config:** `LavfiContext`; graph options `graph`, `graph_file`, `dumpgraph`; output naming contract `outN` / `outN+subcc`; `create_subcc_streams()`, `create_subcc_packet()`.
- **Dependencies/integration:** libavfilter graph parse/config/sinks (`buffersink`, `abuffersink`), libavformat stream/packet APIs, packed frame metadata side data.
- **Risks/study notes:** Strict outpad naming and uniqueness rules; stream selection is min-PTS across sinks (interleaving behavior); audio packetization assumes packed PCM-like sink output and uses `nb_samples * bytes_per_sample * channels`.

## `sources/multimedia/ffmpeg/libavdevice/libavdevice.v`
- **Purpose:** Linker version script controlling exported symbols for libavdevice shared library.
- **Key symbols/config:** Exports `avdevice_*` and `av_*`; everything else local.
- **Dependencies/integration:** Used by linker/ABI build system, not runtime code path.
- **Risks/study notes:** Broad `av_*` export is compatibility-sensitive; edits can break ABI visibility.

## `sources/multimedia/ffmpeg/libavdevice/libcdio.c`
- **Purpose:** Audio CD capture demuxer using libcdio/libcdio-paranoia.
- **Key symbols/config:** `CDIOContext`; options `speed`, `paranoia_mode` flags; demuxer `ff_libcdio_demuxer`; seek via `cdio_paranoia_seek`.
- **Dependencies/integration:** `cdio_cddap_*` + `cdio_paranoia_*`; FFmpeg stream/chapter/packet interfaces.
- **Risks/study notes:** Error recovery behavior depends heavily on paranoia mode; drive/disk open failure paths are common; duration/chapters derive from TOC and may vary by medium quality.

## `sources/multimedia/ffmpeg/libavdevice/libdc1394.c`
- **Purpose:** IEEE1394 camera capture demuxer (`libdc1394`).
- **Key symbols/config:** `dc1394_data`; fixed lookup tables for supported `(size,pixfmt)` and framerates; options `video_size`, `pixel_format`, `framerate`.
- **Dependencies/integration:** libdc1394 camera enumerate/configure/capture APIs; FFmpeg rawvideo stream metadata.
- **Risks/study notes:** Support matrix is narrow (few modes only); many failures return generic `-1`; no explicit dynamic reconfig/recovery for camera disconnects.

## `sources/multimedia/ffmpeg/libavdevice/openal-dec.c`
- **Purpose:** OpenAL capture input demuxer (`openal`).
- **Key symbols/config:** `al_data`; options `channels`, `sample_rate`, `sample_size`, `list_devices`; format mapping via `get_al_format_info()`.
- **Dependencies/integration:** OpenAL ALC capture APIs; FFmpeg packet timing (`av_gettime`) and PCM stream setup.
- **Risks/study notes:** Busy-wait polling (`av_usleep(1000)`) in blocking mode; supports only mono/stereo and 8/16-bit; error handling relies on ALC state (verify device/driver quirks).

## `sources/multimedia/ffmpeg/libavdevice/oss.c`
- **Purpose:** Shared OSS open/close helper for OSS input/output devices.
- **Key symbols/config:** `ff_oss_audio_open()`, `ff_oss_audio_close()`; selects 16-bit native-endian PCM; `AUDIO_FLIP_LEFT` env toggles `flip_left`.
- **Dependencies/integration:** OSS ioctls (`SNDCTL_DSP_*`), `OSSAudioData` from `oss.h`, used by `oss_dec.c`/`oss_enc.c`.
- **Risks/study notes:** OSS-specific legacy path; nonblocking set only for input; limited format negotiation (fails if 16-bit unsupported).

## `sources/multimedia/ffmpeg/libavdevice/oss.h`
- **Purpose:** Shared OSS device state and helper declarations.
- **Key symbols/config:** `OSSAudioData` fields (`fd`, sample params, flip flag, staging buffer); `OSS_AUDIO_BLOCK_SIZE=4096`.
- **Dependencies/integration:** Included by OSS mux/demux and helper implementation.
- **Risks/study notes:** Fixed-size internal buffer influences latency/chunking; struct layout is part of local module contract.

## `sources/multimedia/ffmpeg/libavdevice/oss_dec.c`
- **Purpose:** OSS audio capture demuxer (`ff_oss_demuxer`).
- **Key symbols/config:** options `sample_rate`, `channels`; `audio_read_packet()` computes PTS from current time minus FIFO delay (`GETISPACE`).
- **Dependencies/integration:** Uses `ff_oss_audio_open/close`; exposes stream params based on real negotiated device settings.
- **Risks/study notes:** PTS accuracy depends on OSS buffer reporting; nonblocking read can produce `EAGAIN`; optional left-channel bit inversion (`flip_left`) is unusual and environment-driven.

## `sources/multimedia/ffmpeg/libavdevice/oss_enc.c`
- **Purpose:** OSS audio playback muxer (`ff_oss_muxer`).
- **Key symbols/config:** writes via buffered 4096-byte blocks; default codec raw PCM S16 native-endian.
- **Dependencies/integration:** Reuses `OSSAudioData` and `ff_oss_audio_open/close`.
- **Risks/study notes:** Tail bytes only flushed on trailer; write loop retries on `EAGAIN/EINTR`; assumes hardware accepts configured PCM.

## `sources/multimedia/ffmpeg/libavdevice/pulse_audio_common.c`
- **Purpose:** Shared PulseAudio helpers: codec-format mapping, context connect/disconnect, device enumeration.
- **Key symbols/config:** `ff_codec_id_to_pulse_format()`, `ff_pulse_audio_connect_context()`, `ff_pulse_audio_get_devices()`.
- **Dependencies/integration:** libpulse mainloop/context/operations; feeds both pulse input and output modules.
- **Risks/study notes:** Iterative wait loops block until operations complete; device list memory ownership flows through `AVDeviceInfoList`.

## `sources/multimedia/ffmpeg/libavdevice/pulse_audio_common.h`
- **Purpose:** Public internal header for shared PulseAudio helpers.
- **Key symbols/config:** declarations for format mapping, context lifecycle, and device listing.
- **Dependencies/integration:** included by `pulse_audio_dec.c` and `pulse_audio_enc.c`.
- **Risks/study notes:** Small API surface but central for pulse modules’ consistency.

## `sources/multimedia/ffmpeg/libavdevice/pulse_audio_dec.c`
- **Purpose:** PulseAudio capture demuxer (`pulse` indev).
- **Key symbols/config:** `PulseData`; options `server/name/stream_name/sample_rate/channels/fragment_size/wallclock`; threaded mainloop callbacks; `TimeFilter` for timestamp smoothing.
- **Dependencies/integration:** libpulse threaded API, `timefilter.c`, FFmpeg demux path and device listing.
- **Risks/study notes:** Concurrency correctness depends on lock/signal pairing; packet assembly handles stream “holes” by dropping; timestamp path differs with `wallclock`.

## `sources/multimedia/ffmpeg/libavdevice/pulse_audio_enc.c`
- **Purpose:** PulseAudio playback/output muxer with app-device control hooks.
- **Key symbols/config:** options `server/name/stream_name/device/buffer_*`; control handlers for pause/mute/volume; sink/sink-input info polling and subscription events.
- **Dependencies/integration:** libpulse threaded API + shared pulse helpers; FFmpeg control message interface (`AV_APP_TO_DEV_*`, `AV_DEV_TO_APP_*`).
- **Risks/study notes:** Complex async state machine; lock discipline is critical; volume semantics account for flat-volume sinks (`base_volume`).

## `sources/multimedia/ffmpeg/libavdevice/reverse.c`
- **Purpose:** Thin translation unit including `libavutil/reverse.c`.
- **Key symbols/config:** no local symbols beyond included implementation.
- **Dependencies/integration:** build/link reuse strategy for reverse utility code.
- **Risks/study notes:** Any behavior changes originate in libavutil source, not here.

## `sources/multimedia/ffmpeg/libavdevice/sndio.c`
- **Purpose:** Shared sndio open/close helper for capture/playback.
- **Key symbols/config:** `ff_sndio_open()`, `ff_sndio_close()`, movement callback updates hardware position (`hwpos`).
- **Dependencies/integration:** sndio API (`sio_*`), shared `SndioData` struct.
- **Risks/study notes:** Strictly enforces 16-bit signed native-endian params; allocates output buffer sized by device `round`/`bps`/channels.

## `sources/multimedia/ffmpeg/libavdevice/sndio.h`
- **Purpose:** sndio shared state/ABI between demuxer and muxer.
- **Key symbols/config:** `SndioData` (hw/soft positions, buffering, sample params, codec id) and helper prototypes.
- **Dependencies/integration:** used by `sndio_dec.c`, `sndio_enc.c`, `sndio.c`.
- **Risks/study notes:** position accounting (`hwpos`/`softpos`) underpins timestamp estimation quality.

## `sources/multimedia/ffmpeg/libavdevice/sndio_dec.c`
- **Purpose:** sndio audio capture demuxer.
- **Key symbols/config:** options `sample_rate`, `channels`; packet PTS from `av_gettime` minus buffered-delay estimate using `hwpos-softpos`.
- **Dependencies/integration:** shared sndio helper and struct; FFmpeg demux stream setup.
- **Risks/study notes:** Timestamp precision depends on callback timing and device reporting; EOF/error surfaced via `sio_read`/`sio_eof`.

## `sources/multimedia/ffmpeg/libavdevice/sndio_enc.c`
- **Purpose:** sndio audio playback muxer.
- **Key symbols/config:** buffered write path using `buffer_size` chunks; trailer flushes partial buffer.
- **Dependencies/integration:** shared sndio helper; FFmpeg mux path.
- **Risks/study notes:** write failure currently maps broadly to `EIO`; assumes PCM S16 compatibility by default.

## `sources/multimedia/ffmpeg/libavdevice/timefilter.c`
- **Purpose:** Delay-locked-loop time filter for jitter-smoothed clock conversion.
- **Key symbols/config:** `TimeFilter` state; `ff_timefilter_new/update/eval/reset/destroy`; feedback factors from bandwidth/period.
- **Dependencies/integration:** math + avutil alloc; used by Pulse and V4L2 timestamp conversion.
- **Risks/study notes:** Filter dynamics depend on bandwidth tuning; first update initializes cycle time (state undefined before).

## `sources/multimedia/ffmpeg/libavdevice/timefilter.h`
- **Purpose:** API contract for opaque `TimeFilter`.
- **Key symbols/config:** creation/update/eval/reset/destroy declarations and behavioral docs.
- **Dependencies/integration:** consumed by capture modules needing system-clock/device-clock reconciliation.
- **Risks/study notes:** Header docs are important for correct `period` units and reset semantics.

## `sources/multimedia/ffmpeg/libavdevice/utils.c`
- **Purpose:** Utility to allocate and initialize input-device `AVFormatContext`.
- **Key symbols/config:** `ff_alloc_input_device_context()`.
- **Dependencies/integration:** libavformat context allocation, format lookup, `priv_class` defaults via `av_opt_set_defaults`.
- **Risks/study notes:** Rejects non-device formats explicitly; central for consistent option defaulting and `priv_data` setup.

## `sources/multimedia/ffmpeg/libavdevice/v4l2-common.c`
- **Purpose:** Shared V4L2↔FFmpeg format/codec conversion table and lookup helpers.
- **Key symbols/config:** `ff_fmt_conversion_table[]`, `ff_fmt_ff2v4l()`, `ff_fmt_v4l2ff()`, `ff_fmt_v4l2codec()`.
- **Dependencies/integration:** used by V4L2 input (`v4l2.c`) and output (`v4l2enc.c`).
- **Risks/study notes:** Table completeness drives device compatibility; conditional entries depend on kernel headers.

## `sources/multimedia/ffmpeg/libavdevice/v4l2-common.h`
- **Purpose:** Shared V4L2 declarations and kernel-header bridge.
- **Key symbols/config:** `fmt_map` struct, conversion function declarations; includes Linux/V4L2 headers and fallback paths.
- **Dependencies/integration:** foundational include for both V4L2 indev/outdev.
- **Risks/study notes:** Header portability hacks (`#undef __STRICT_ANSI__`) and kernel API variance are maintenance hotspots.

## `sources/multimedia/ffmpeg/libavdevice/v4l2.c`
- **Purpose:** Main Video4Linux2 capture demuxer with mmap streaming, format negotiation, timestamp handling, and device enumeration.
- **Key symbols/config:** `video_data`; wrappers for direct vs `libv4l2`; options for standard/channel/size/pixfmt/framerate/listing/timestamps/libv4l2 use; mmap queue/dequeue pipeline.
- **Dependencies/integration:** V4L2 ioctls, `timefilter`, format conversion helpers, FFmpeg demux stream setup.
- **Risks/study notes:** Most complex state machine in this group; timestamp mode autodetection can fail (`Unknown timestamps`); buffer ownership is split between driver and caller (warning on close if leaked packets hold mmapped buffers).

## `sources/multimedia/ffmpeg/libavdevice/v4l2enc.c`
- **Purpose:** Video4Linux2 output muxer (write raw/compressed frames to V4L2 output device).
- **Key symbols/config:** `V4L2Context`; `write_header()` maps FFmpeg format/codec to V4L2 pixfmt and sets `VIDIOC_S_FMT`.
- **Dependencies/integration:** `v4l2-common` conversion helpers; Linux `open/ioctl/write`.
- **Risks/study notes:** Supports only single video stream; assumes direct write path and limited negotiation/error recovery.

## `sources/multimedia/ffmpeg/libavdevice/version.c`
- **Purpose:** Runtime version/config/license reporting for libavdevice.
- **Key symbols/config:** `av_device_ffversion`, `avdevice_version()`, `avdevice_configuration()`, `avdevice_license()`.
- **Dependencies/integration:** compile-time macros from FFmpeg config/version headers.
- **Risks/study notes:** ABI-facing metadata only; includes static assertion on micro version policy.

## `sources/multimedia/ffmpeg/libavdevice/version.h`
- **Purpose:** Version macros for libavdevice build/API identification.
- **Key symbols/config:** `LIBAVDEVICE_VERSION_{MAJOR,MINOR,MICRO}`, `*_INT`, `*_IDENT`.
- **Dependencies/integration:** includes `version_major.h` + libavutil version macros.
- **Risks/study notes:** Drives compile-time compatibility checks and packaging metadata.

## `sources/multimedia/ffmpeg/libavdevice/version_major.h`
- **Purpose:** Major-version macro and API deprecation guard macros.
- **Key symbols/config:** `LIBAVDEVICE_VERSION_MAJOR 62`; `FF_API_ALSA_CHANNELS`.
- **Dependencies/integration:** included by `version.h` and used for conditional public API guards.
- **Risks/study notes:** Any major bump here can flip deprecation gates across codebase.

## `sources/multimedia/ffmpeg/libavdevice/vfwcap.c`
- **Purpose:** Windows VfW capture demuxer (`vfwcap`) using callback-driven frame delivery.
- **Key symbols/config:** `vfw_ctx`; Win32 handles (`HWND`, mutex/event), callback `videostream_cb`; options `video_size`, `framerate`; format mapping helpers.
- **Dependencies/integration:** Win32/VfW APIs (`capCreateCaptureWindow`, `WM_CAP_*`), FFmpeg packet queue/list handling.
- **Risks/study notes:** Legacy API, callback/thread synchronization and buffer-pressure frame dropping (`shall_we_drop`) are key behavior points; limited compression support mapping.

## `sources/multimedia/ffmpeg/libavdevice/xcbgrab.c`
- **Purpose:** X11 screen capture demuxer via XCB (`x11grab`), with optional mouse drawing, region display, follow/select region, and SHM acceleration.
- **Key symbols/config:** `XCBGrabContext`; options `window_id/x/y/video_size/framerate/draw_mouse/follow_mouse/show_region/select_region`; `xcbgrab_frame[_shm]`, `xcbgrab_draw_mouse`.
- **Dependencies/integration:** XCB core plus optional XFixes/SHM/Shape extensions; FFmpeg rawvideo packetization and timing.
- **Risks/study notes:** Extension availability changes behavior at runtime; coordinate transforms/window-vs-root capture are subtle; SHM fallback path is explicit when failures occur.

