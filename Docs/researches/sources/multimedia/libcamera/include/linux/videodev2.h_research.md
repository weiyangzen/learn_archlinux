# Research: sources/multimedia/libcamera/include/linux/videodev2.h

Source group: `group-025369-1b08dbb17ca5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/include/linux/videodev2.h`

### Purpose
Public UAPI header for Video4Linux2 (V4L2): defines the userspace/kernel ABI for media devices (capture, output, codec, radio/SDR, metadata, events, controls, and ioctls). It is the canonical contract used by drivers and userspace stacks such as libcamera.

### Important symbols and configuration
- Core constants/macros:
  - `VIDEO_MAX_FRAME`, `VIDEO_MAX_PLANES`
  - FOURCC helpers: `v4l2_fourcc`, `v4l2_fourcc_be`
- Type systems:
  - Enums for fielding (`v4l2_field`), buffer roles (`v4l2_buf_type`), memory mode (`v4l2_memory`), tuner types, colorspace/xfer/ycbcr/quantization, control types, event types.
  - Mapping macros for defaults: `V4L2_MAP_COLORSPACE_DEFAULT`, `V4L2_MAP_XFER_FUNC_DEFAULT`, etc.
- Capability/format structs:
  - `v4l2_capability`, `v4l2_format`, `v4l2_pix_format`, `v4l2_pix_format_mplane`, `v4l2_meta_format`, `v4l2_sdr_format`.
- Buffering/streaming ABI:
  - `v4l2_requestbuffers`, `v4l2_plane`, `v4l2_buffer`, `v4l2_exportbuffer`, `v4l2_create_buffers`, `v4l2_remove_buffers`.
  - Buffer flags and capability flags (`V4L2_BUF_FLAG_*`, `V4L2_BUF_CAP_*`).
- Control API:
  - `v4l2_control`, `v4l2_ext_control`, `v4l2_ext_controls`, `v4l2_queryctrl`, `v4l2_query_ext_ctrl`, `v4l2_querymenu`.
- Timing/standards:
  - Analog standards bitmask (`v4l2_std_id`, `V4L2_STD_*`)
  - DV timings (`v4l2_bt_timings`, `v4l2_dv_timings`, capability structs).
- Ioctl interface:
  - Full `VIDIOC_*` opcode table (query caps, formats, queues, stream control, controls, events, debug, timing, buffer mgmt).
- Large FOURCC catalog:
  - RGB/YUV/Bayer/compressed/vendor/meta/SDR/touch format IDs used for negotiation.

### Dependencies
- Includes:
  - `<sys/time.h>`, `<linux/ioctl.h>`, `<linux/types.h>`,
  - `<linux/v4l2-common.h>`, `<linux/v4l2-controls.h>`.
- Uses Linux fixed-width UAPI types (`__u32`, `__s64`, etc.), packed/layout-sensitive structs, and ioctl encoding macros (`_IO`, `_IOR`, `_IOW`, `_IOWR`).

### Integration role
- Central interface boundary between:
  - kernel media drivers,
  - media frameworks (libcamera, GStreamer, FFmpeg backends),
  - application-level capture/encode/decode/control code.
- Determines discovery and negotiation flow:
  - `VIDIOC_QUERYCAP` → enumerate formats/sizes/intervals → configure `VIDIOC_S_FMT`/`VIDIOC_REQBUFS` → queue/dequeue (`QBUF`/`DQBUF`) → stream on/off.
- Also defines extended ecosystems:
  - stateless codec controls, metadata streams, request API (`request_fd`), DMABUF interop, event subscriptions.

### Risks and pitfalls
- ABI/layout sensitivity:
  - struct packing, reserved fields, union interpretation must exactly match; wrong zeroing or wrong union member causes breakage.
- Single-plane vs multiplane confusion:
  - `v4l2_buffer.m`/`length` semantics differ for `*_MPLANE`.
- Colorimetry defaults:
  - relying on defaults can mis-map colorspace/quantization if driver behavior differs.
- Capability gating:
  - features must be conditioned on `V4L2_CAP_*`, `V4L2_BUF_CAP_*`, format flags.
- Deprecated/compat symbols remain:
  - obsolete formats/caps and aliases can mislead new code.
- Cross-arch concerns:
  - comments note historical 32-bit/64-bit quirks (e.g., `v4l2_std_id` handling), and ioctl compat paths must be maintained.

### Study notes
- Learn in layers:
  1. Capabilities and buffer types.
  2. Format negotiation (`v4l2_format` + FOURCC + size/frame interval enums).
  3. Streaming buffers (`REQBUFS`/`QBUF`/`DQBUF`) including MMAP/USERPTR/DMABUF.
  4. Controls/events/request API.
- Treat comments like normative guidance:
  - many fields specify strict zeroing and forward-compat requirements.
- For codec/stateless work, focus on `v4l2_ext_controls` payload pointer unions and matching `V4L2_CTRL_TYPE_*` IDs.


