# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/v4l2codecs/linux/videodev2.h

Source group: `group-024603-b42ace17e12d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/v4l2codecs/linux/videodev2.h`

**Purpose**
Defines the Linux V4L2 userspace ABI: types, enums, structs, flags, pixel formats, and `VIDIOC_*` ioctl numbers used by apps/drivers to negotiate formats, buffers, controls, events, and streaming.

**Important symbols/configuration**
- Core constants/macros: `VIDEO_MAX_FRAME`, `VIDEO_MAX_PLANES`, `v4l2_fourcc`, `v4l2_fourcc_be`.
- Type/classification enums: `v4l2_field`, `v4l2_buf_type`, `v4l2_memory`, `v4l2_tuner_type`, `v4l2_colorspace`, `v4l2_xfer_func`, `v4l2_ycbcr_encoding`, `v4l2_quantization`, `v4l2_ctrl_type`.
- Mapping helpers: `V4L2_MAP_*_DEFAULT` macros encode default colorimetry behavior.
- Capability/feature bitmasks: `V4L2_CAP_*`, `V4L2_BUF_CAP_*`, `V4L2_FMT_FLAG_*`, `V4L2_CTRL_FLAG_*`, event flags, timing flags.
- ABI-critical structs: `v4l2_capability`, `v4l2_format`, `v4l2_pix_format`, `v4l2_pix_format_mplane`, `v4l2_buffer`, `v4l2_plane`, `v4l2_requestbuffers`, `v4l2_ext_control(s)`, `v4l2_event`.
- Very large pixel-format registry: uncompressed RGB/YUV/Bayer/HSV, compressed codecs (H264/HEVC/VP9/AV1/etc), SDR/touch/meta/vendor formats.
- Ioctl table: `VIDIOC_QUERYCAP` through newer ops like `VIDIOC_QUERY_EXT_CTRL`, `VIDIOC_REMOVE_BUFS`.

**Dependencies**
- System headers: `<sys/time.h>`, `<sys/ioctl.h>`.
- Local companion headers: `linux/types-compat.h`, `linux/v4l2-common.h`, `linux/v4l2-controls.h`.
- Relies on fixed-width Linux-compatible typedefs (`__u32`, `__s64`, etc.) and packed layout annotations for ABI stability.

**Integration role**
Acts as the contract layer for the GStreamer `v4l2codecs` code: it must match kernel expectations for ioctl numbers, struct layouts, control payloads, and pixel/codec format IDs when talking to `/dev/video*` devices (especially stateless codec paths using extended controls).

**Risks**
- ABI drift risk if this vendored header diverges from host kernel UAPI (new/changed controls, formats, flags).
- Struct layout/packing/32-bit-vs-64-bit pitfalls (`packed`, pointer fields, unions, `timeval/timespec`).
- Misuse of reserved fields/flags can cause kernel rejections; many structs require zeroed reserved arrays.
- Deprecated aliases and legacy formats can confuse capability negotiation.
- Colorimetry defaults (`*_DEFAULT` + mapping macros) can silently produce wrong color output if assumptions are wrong.

**Study notes**
- Learn V4L2 in call-order: `QUERYCAP` → `ENUM_FMT/TRY_FMT/S_FMT` → `REQBUFS/QUERYBUF/QBUF/STREAMON/DQBUF`.
- Track single-plane vs multiplanar flows separately (`*_MPLANE`, `v4l2_plane` arrays).
- For stateless codecs, focus on `v4l2_ext_controls` and compound control structs from `v4l2-controls.h`.
- Treat comments as normative ABI guidance (especially “must be zeroed”, deprecations, and event/control semantics).

