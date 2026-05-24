# Research: sources/multimedia/ffmpeg/libavdevice/dshow_enummediatypes.c

Source group: `group-023487-a0575aef63f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavdevice/decklink_dec_c.c`
- **Purpose:** C-side registration and AVOption table for the DeckLink input (`ff_decklink_demuxer`); no capture logic here.
- **Important symbols/config:** `options[]`, `decklink_demuxer_class`, `ff_decklink_demuxer`; many option enums (`raw_format`, `duplex_mode`, `tc_format`, `video_input`, `audio_input`, `pts_source`, `signal_loss_action`), plus deprecated knobs (`list_devices`, `draw_bars`).
- **Dependencies:** `decklink_common_c.h`, `decklink_dec.h`, FFmpeg AVOption/format APIs; API-version guards via `BLACKMAGIC_DECKLINK_API_VERSION`.
- **Integration role:** Binds CLI/API options to `decklink_cctx` fields and hooks demux entry points (`ff_decklink_read_header/packet/close`, device listing).
- **Risks:** Behavior changes by DeckLink SDK version; many integer option ranges with hardware-specific validity; deprecated aliases can hide migration issues.
- **Study notes:** Treat as control-plane metadata; actual device behavior is in DeckLink runtime files.

### `sources/multimedia/ffmpeg/libavdevice/decklink_enc.cpp`
- **Purpose:** Main DeckLink output implementation (mux write path): setup, scheduling, callbacks, optional VANC/CC/AFD injection, teardown.
- **Important symbols/config:**  
  `decklink_frame` (IDeckLinkVideoFrame wrapper), `decklink_output_callback`, `decklink_setup_video/audio/subtitle/data`, `create_s337_payload`, `decklink_write_*_packet`, `ff_decklink_write_header/trailer`.
- **Dependencies:** DeckLink COM APIs (`IDeckLink*`), FFmpeg AVFormat/AVPacket/AVFrame utils, pthread sync, optional `libklvanc` (`CONFIG_LIBKLVANC`), shared helpers from `decklink_common.h`.
- **Integration role:** Implements `decklink` outdev data plane: validates stream formats, configures hardware mode, schedules timed A/V frames, manages buffering/preroll and playback start.
- **Risks:**  
  1. Tight timestamp assumptions (`pts`, fixed device timebase) can cause underflow/misbehavior if upstream jittery.  
  2. Backpressure via condition variable can stall if callback path breaks.  
  3. VANC path is complex (queue age checks, SMPTE-2038 parsing, ancillary line generation).  
  4. Limited codec/pixfmt support (video: UYVY wrapped frame or V210; audio: PCM_S16LE/AC3).
- **Study notes:** Follow lifecycle in order: `write_header` -> `setup_*` -> per-packet writers -> callback completion -> `write_trailer`; ownership/refcount handling is critical.

### `sources/multimedia/ffmpeg/libavdevice/decklink_enc.h`
- **Purpose:** Public C header for DeckLink muxer entry points.
- **Important symbols/config:** Declarations for `ff_decklink_write_header`, `ff_decklink_write_packet`, `ff_decklink_write_trailer`, `ff_decklink_list_output_devices`.
- **Dependencies:** `libavformat/avformat.h`; `extern "C"` guards for C++.
- **Integration role:** Bridge between C registration file and C++ implementation.
- **Risks:** Minimal; ABI/API mismatch risk if signatures drift.
- **Study notes:** Pure interface surface.

### `sources/multimedia/ffmpeg/libavdevice/decklink_enc_c.c`
- **Purpose:** C-side muxer registration and AVOption table for DeckLink output (`ff_decklink_muxer`).
- **Important symbols/config:** `options[]` for list/preroll/VANC queue/duplex/link/SQD/level A/timing offset; `decklink_muxer_class`; `ff_decklink_muxer`.
- **Dependencies:** `decklink_common_c.h`, `decklink_enc.h`, FFmpeg mux/option APIs.
- **Integration role:** Exposes user-facing options and binds to C++ write callbacks.
- **Risks:** SDK-version-dependent option ranges; many enum aliases (`unset`, `true/false`) rely on AVOption unit scoping.
- **Study notes:** Control-plane counterpart of `decklink_enc.cpp`.

### `sources/multimedia/ffmpeg/libavdevice/dshow.c`
- **Purpose:** Full DirectShow input demuxer: device discovery, format negotiation, graph construction, callback buffering, packet delivery.
- **Important symbols/config:**  
  Color-metadata mapping helpers (`dshow_color_*`), `dshow_cycle_devices`, `dshow_cycle_pins`, `dshow_cycle_formats`, `dshow_open_device`, `dshow_add_device`, `callback`, `dshow_read_header/packet/close`, large `options[]`.
- **Dependencies:** Windows COM/DirectShow APIs, crossbar helper, internal fake filter/pin components, FFmpeg demux/device APIs.
- **Integration role:** Windows capture backend (`ff_dshow_demuxer`) for video/audio devices with extensive user tuning and introspection (`list_devices`, `list_options`, pin selection, dialogs, crossbar).
- **Risks:**  
  1. Complex COM lifetime and many failure branches.  
  2. Real-time queue can overfill and drop frames (`shall_we_drop`).  
  3. Timestamp quality depends on device/sample time policy (`use_video_device_timestamps`).  
  4. Format negotiation edge cases across vendor drivers.
- **Study notes:** Understand three phases: enumerate/select -> configure graph/pins/formats -> callback queue to `read_packet`.

### `sources/multimedia/ffmpeg/libavdevice/dshow_capture.h`
- **Purpose:** Shared DirectShow internal interface/types/macros for custom in-graph filter/pin implementations.
- **Important symbols/config:** COM helper macros (`DECLARE_*`, `SETVTBL`), `DShowPin`, `DShowFilter`, enumerator structs, `dshow_ctx` (all runtime state/options), crossbar API declarations.
- **Dependencies:** Windows/DShow headers, FFmpeg internals (`packet_internal.h`, logging).
- **Integration role:** Contract layer between `dshow.c` and component files (`dshow_filter.c`, `dshow_pin.c`, enumerators, crossbar).
- **Risks:** Macro-heavy COM boilerplate is easy to misuse; offsets/interfaces must stay exact.
- **Study notes:** `dshow_ctx` is the key state map for option-to-runtime behavior.

### `sources/multimedia/ffmpeg/libavdevice/dshow_common.c`
- **Purpose:** Utility and debug support for DirectShow path.
- **Important symbols/config:** `ff_copy_dshow_media_type`, debug dump helpers (`ff_print_*`), static debug class pointer.
- **Dependencies:** `dshow_capture.h`, COM memory alloc/free semantics.
- **Integration role:** Shared by all dshow component files; centralizes media type copy and optional debug introspection.
- **Risks:** Incorrect deep-copy/free of `AM_MEDIA_TYPE` would break many paths; debug-only code gated by `DSHOWDEBUG`.
- **Study notes:** Memory ownership of `pbFormat` is the central concern.

### `sources/multimedia/ffmpeg/libavdevice/dshow_crossbar.c`
- **Purpose:** Detect/configure DirectShow crossbar and tuner/audio-tuner related routing/dialogs.
- **Important symbols/config:** `GetPhysicalPinName`, `setup_crossbar_options`, `ff_dshow_try_setup_crossbar_options`.
- **Dependencies:** IAMCrossbar/IAMTVTuner/IAMTVAudio COM interfaces, dshow context options.
- **Integration role:** Optional path called during graph setup to route analog inputs and expose property dialogs.
- **Risks:** Hardware-specific assumptions (decoder pin expectations); routing failures can abort setup.
- **Study notes:** Mostly control logic; no packet data path here.

### `sources/multimedia/ffmpeg/libavdevice/dshow_enummediatypes.c`
- **Purpose:** Minimal COM `IEnumMediaTypes` implementation used by custom dshow pin/filter.
- **Important symbols/config:** `ff_dshow_enummediatypes_*`; only exposes zero or one media type.
- **Dependencies:** dshow macro framework and `ff_copy_dshow_media_type`.
- **Integration role:** Supports compatibility with graph APIs expecting media type enumeration.
- **Risks:** Single-item behavior is intentional but limited; callers expecting rich enumeration may see sparse data.
- **Study notes:** Lightweight adapter object with strict reference/lifecycle handling.

### `sources/multimedia/ffmpeg/libavdevice/dshow_enumpins.c`
- **Purpose:** Minimal COM `IEnumPins` implementation for the custom filter.
- **Important symbols/config:** `ff_dshow_enumpins_*`; returns one pin then EOF-like `S_FALSE`.
- **Dependencies:** `dshow_capture.h`, custom pin/filter refcount methods.
- **Integration role:** Enables graph traversal/connection against FFmpeg’s custom sink filter.
- **Risks:** Same as above: intentionally narrow behavior, must maintain refcount correctness.
- **Study notes:** Very small glue layer.

### `sources/multimedia/ffmpeg/libavdevice/dshow_filter.c`
- **Purpose:** Custom DirectShow `IBaseFilter` implementation acting as capture sink in graph.
- **Important symbols/config:** `ff_dshow_filter_*` methods, setup/cleanup create/destroy macros.
- **Dependencies:** custom pin/enumerator types; DirectShow filter state/clock contracts.
- **Integration role:** Receives pushed media samples via associated input pin and forwards to FFmpeg callback path.
- **Risks:** COM contract subtleties (state transitions, clock handling, refcount) can impact graph stability.
- **Study notes:** Pair with `dshow_pin.c` to understand full sink behavior.

### `sources/multimedia/ffmpeg/libavdevice/dshow_pin.c`
- **Purpose:** Custom `IPin` + `IMemInputPin` implementation; receives media samples and passes payload/timestamps into FFmpeg callback.
- **Important symbols/config:** `ff_dshow_pin_*`, `ff_dshow_meminputpin_*`, `ff_dshow_meminputpin_Receive`.
- **Dependencies:** DirectShow COM sample/clock APIs, dshow context config (`use_video_device_timestamps`), packet callback in `dshow.c`.
- **Integration role:** Core bridge from DirectShow graph sample delivery to FFmpeg packet queue.
- **Risks:** Timestamp selection heuristics and odd initial timestamps; memory/format ownership (`AM_MEDIA_TYPE`) correctness critical.
- **Study notes:** `Receive()` logic explains observed capture PTS behavior.

### `sources/multimedia/ffmpeg/libavdevice/fbdev_common.c`
- **Purpose:** Shared Linux framebuffer helpers: pixel-format mapping, default device lookup, device enumeration.
- **Important symbols/config:** `rgb_pixfmt_map`, `ff_get_pixfmt_from_fb_varinfo`, `ff_fbdev_default_device`, `ff_fbdev_get_device_list`.
- **Dependencies:** Linux fb ioctls/structs, FFmpeg device list helpers.
- **Integration role:** Common utility for both fbdev input and output implementations.
- **Risks:** Limited pixel format map; unsupported layouts return `AV_PIX_FMT_NONE`.
- **Study notes:** Device enumeration scans `/dev/fb0..31`.

### `sources/multimedia/ffmpeg/libavdevice/fbdev_common.h`
- **Purpose:** Public shared declarations for fbdev helpers.
- **Important symbols/config:** function prototypes for pixfmt mapping/default device/listing.
- **Dependencies:** `<linux/fb.h>`, FFmpeg pixfmt declarations.
- **Integration role:** Included by fbdev dec/enc.
- **Risks:** None beyond interface consistency.
- **Study notes:** Thin header only.

### `sources/multimedia/ffmpeg/libavdevice/fbdev_dec.c`
- **Purpose:** Linux framebuffer input demuxer capturing raw screen frames at configured framerate.
- **Important symbols/config:** `FBDevContext`, `fbdev_read_header/packet/close`, `framerate` option, `ff_fbdev_demuxer`.
- **Dependencies:** fb ioctls, `mmap`, timing (`av_gettime_relative`), shared fbdev helpers.
- **Integration role:** Produces `rawvideo` packets from visible framebuffer region.
- **Risks:** Polling/sleep-based timing jitter; no conversion path for unsupported fb formats; mmap/ioctl failures at runtime.
- **Study notes:** `xoffset/yoffset` are refreshed per frame via varinfo to follow visible area moves.

### `sources/multimedia/ffmpeg/libavdevice/fbdev_enc.c`
- **Purpose:** Linux framebuffer output muxer writing rawvideo frames directly into fb memory.
- **Important symbols/config:** `fbdev_write_header/packet/trailer`, options `xoffset/yoffset`, `ff_fbdev_muxer`.
- **Dependencies:** fb ioctls, `mmap`, shared fbdev format detection.
- **Integration role:** Sink for one video stream; direct blit/cropping to framebuffer.
- **Risks:** Requires exact pixfmt match; limited to single video stream; offset logic can clip entire frame.
- **Study notes:** Uses stream `bits_per_coded_sample` for byte math; mismatch here can break copy sizing.

### `sources/multimedia/ffmpeg/libavdevice/file_open.c`
- **Purpose:** Local wrapper that includes `libavutil/file_open.c`.
- **Important symbols/config:** none declared locally.
- **Dependencies:** delegated entirely to libavutil implementation.
- **Integration role:** Build-system convenience to reuse shared file-open logic inside `libavdevice`.
- **Risks:** Include-based reuse can obscure symbol provenance during debugging.
- **Study notes:** No standalone behavior in this file.

### `sources/multimedia/ffmpeg/libavdevice/gdigrab.c`
- **Purpose:** Windows GDI screen/window capture demuxer with optional cursor and capture-region overlay.
- **Important symbols/config:** `gdigrab` context, region window helpers, `gdigrab_read_header/packet/close`, options (`draw_mouse`, `show_region`, `framerate`, `video_size`, offsets).
- **Dependencies:** Win32 GDI/window APIs, FFmpeg demux APIs, UTF-8/wchar helpers.
- **Integration role:** `ff_gdigrab_demuxer` for desktop/window capture producing BMP packets.
- **Risks:** DPI scaling and coordinate handling complexity; GDI call failures; extra UI window lifecycle when `show_region=1`.
- **Study notes:** Supports targets via `desktop`, `title=...`, or `hwnd=...`; packet payload includes BMP file+info header each frame.

### `sources/multimedia/ffmpeg/libavdevice/iec61883.c`
- **Purpose:** IEEE1394 capture indev using libiec61883/libraw1394 for DV/HDV ingest.
- **Important symbols/config:** `iec61883_data`, queue (`DVPacket`), callback/receive thread, parsers (`iec61883_parse_queue_dv/hdv`), options (`dvtype`, `dvbuffer`, `dvguid`), demuxer registration.
- **Dependencies:** libraw1394, libavc1394, libiec61883, FFmpeg DV and optional MPEG-TS parser, pthreads when enabled.
- **Integration role:** Captures from FireWire AV/C devices; auto-detects DV vs HDV and routes to corresponding packet parser.
- **Risks:** Queue overrun/drop under high load; thread synchronization correctness; hardware/bus connection fragility and EOF detection by polling behavior.
- **Study notes:** Data path is callback -> packet queue -> parser -> AVPacket; teardown must disconnect CMP and free queue safely.

### `sources/multimedia/ffmpeg/libavdevice/internal.h`
- **Purpose:** Internal libavdevice declaration for input context allocation helper.
- **Important symbols/config:** `ff_alloc_input_device_context(...)`.
- **Dependencies:** `libavformat/avformat.h`.
- **Integration role:** Shared internal API across libavdevice implementation files.
- **Risks:** None in header itself.
- **Study notes:** Useful entrypoint when tracing device context creation flow.

### `sources/multimedia/ffmpeg/libavdevice/jack.c`
- **Purpose:** JACK audio input demuxer with real-time callback ingestion and FIFO handoff to demux read thread.
- **Important symbols/config:** `JackData`, `process_callback`, `supply_new_packets`, `start_jack/stop_jack`, `audio_read_header/packet/close`, `channels` option.
- **Dependencies:** JACK client API, semaphores, FFmpeg `AVFifo`, `timefilter`.
- **Integration role:** `ff_jack_demuxer` captures float PCM from JACK ports, timestamps via filtered cycle timing.
- **Risks:** Real-time constraints (no blocking/alloc in callback); FIFO overruns (`pkt_xrun`) and JACK xruns; timeout if server/callback stalls.
- **Study notes:** Design intentionally preallocates packet buffers outside RT callback and recycles them through dual FIFOs.

