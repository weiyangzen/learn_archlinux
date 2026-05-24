# Research: sources/multimedia/ffmpeg/libavdevice/xv.c

Source group: `group-023489-0c7d7e31c77e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/multimedia/ffmpeg/libavdevice/xv.c`

### Purpose
Implements FFmpeg’s `xv` output device (`ff_xv_muxer`) to display raw video frames via X11 XVideo (Xv) using shared memory (XShm). It is a sink/muxer-style device for on-screen preview, not file output.

### Important symbols and configuration
- `XVContext`: runtime state for X11 display/window, GC, Xv port, Xv image/shm segment, target display rectangle, and user options.
- `tag_codec_map` / `xv_get_tag_from_format()`:
  - Maps supported pixel formats to Xv fourcc tags:
    - `AV_PIX_FMT_YUV420P` -> `I420`
    - `AV_PIX_FMT_UYVY422` -> `UYVY`
    - `AV_PIX_FMT_YUYV422` -> `YUY2`
- Initialization path:
  - `xv_write_header()` validates stream constraints (single video stream; codec must be `RAWVIDEO` or `WRAPPED_AVFRAME`), opens X display, creates or attaches to window, picks Xv adaptor/port, validates image format support, allocates Xv shared-memory image.
- Rendering path:
  - `xv_write_packet()` handles packet-based raw/wrapped frame input.
  - `xv_write_frame()` handles uncoded-frame API.
  - `write_picture()` copies frame planes into Xv image buffer and triggers repaint.
  - `xv_repaint()` updates destination rectangle on resize and calls `XvShmPutImage`.
- Cleanup:
  - `xv_write_trailer()` detaches shm, frees image/GC, closes display.
- Device options (`AVOption`):
  - `display_name`, `window_id`, `window_size`, `window_title`, `window_x`, `window_y`.

### Dependencies
- External system libs:
  - X11: `Xlib`, `Xv`, `Xvlib`, `XShm`
  - SysV shared memory: `sys/shm.h`
- FFmpeg internals:
  - `libavutil` (`frame`, `opt`, `pixdesc`, `imgutils`, memory helpers)
  - `libavformat/mux.h`
  - `avdevice.h`
- Platform assumption: X11/Xv environment available; suitable adaptor/port exists.

### Integration role in FFmpeg
- Registered as `ff_xv_muxer` in `libavdevice`.
- Acts as a video output device endpoint with flags:
  - `AVFMT_NOFILE`, `AVFMT_VARIABLE_FPS`, `AVFMT_NOTIMESTAMPS`.
- Supports both packet path and uncoded frame path, fitting FFmpeg’s generic muxing/output device API.
- Handles app-level repaint control via `xv_control_message()` (`AV_APP_TO_DEV_WINDOW_REPAINT`).

### Risks and edge cases
- Narrow format support (3 YUV layouts only); rejects others with `AVERROR_PATCHWELCOME`.
- Hardcoded choice of first Xv adaptor/port (`ai[0].base_id`) may not be optimal or usable on multi-adaptor systems.
- Minimal error checking around shm/XShm calls (`shmget`, `shmat`, `XShmAttach`) may allow partial init failures.
- Window-close handling only when FFmpeg created the window (`!window_id`); external window lifecycle is not managed.
- `compute_display_area()` mutates `dest_w/dest_h` while calculating letterbox/pillarbox placement; correctness depends on caller’s resize flow.
- Security/robustness note: shm created with permissive mode `0777` (legacy style, broad permissions).

### Study notes
- Good reference for legacy X11/Xv output pipeline and FFmpeg outdev plumbing.
- Compare with SDL/OpenGL/DRM output backends for modern alternatives and better format/GPU path support.
- If extending:
  - add pixel-format mappings and capability negotiation,
  - improve adaptor/port selection policy,
  - harden shm/X11 error paths and permissions,
  - consider explicit handling for dynamic frame size changes.

