# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/ext/videodev2.h

Source group: `group-025052-eb511e9ce541`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/ext/videodev2.h`

**Purpose**
- Defines the userspace/kernel ABI for V4L2 (Video4Linux2): core enums, structs, flags, pixel formats (FOURCC), control payload types, and `VIDIOC_*` ioctl numbers.
- Acts as a compatibility header in GStreamer’s V4L2 plugin tree (`sys/v4l2/ext`), so plugin code can build against stable local API definitions.

**Important symbols / configuration**
- Core constants/macros: `VIDEO_MAX_FRAME`, `VIDEO_MAX_PLANES`, `v4l2_fourcc`, `v4l2_fourcc_be`.
- Stream/data model:
  - Buffer/queue types: `enum v4l2_buf_type`, `enum v4l2_memory`.
  - Field order: `enum v4l2_field` + helper macros (`V4L2_FIELD_HAS_*`, etc.).
  - Format structs: `v4l2_pix_format`, `v4l2_pix_format_mplane`, `v4l2_format`, `v4l2_fmtdesc`.
- Capability and negotiation:
  - `v4l2_capability` and `V4L2_CAP_*` bit flags.
  - Frame size/interval enumeration: `v4l2_frmsizeenum`, `v4l2_frmivalenum`.
- Buffer I/O lifecycle:
  - `v4l2_requestbuffers`, `v4l2_buffer`, `v4l2_plane`, `v4l2_exportbuffer`, `v4l2_create_buffers`.
  - Buffer flags (`V4L2_BUF_FLAG_*`) and buffer capability flags (`V4L2_BUF_CAP_*`).
- Colorimetry defaults/mapping:
  - `enum v4l2_colorspace`, `v4l2_xfer_func`, `v4l2_ycbcr_encoding`, `v4l2_quantization`.
  - Mapping macros `V4L2_MAP_*_DEFAULT`.
- Controls API:
  - `v4l2_control`, `v4l2_ext_control`, `v4l2_ext_controls`, `v4l2_queryctrl`, `v4l2_query_ext_ctrl`.
  - Compound codec control payload pointers (H264/HEVC/VP8/VP9/AV1 structs from included control headers).
- Event and timing APIs:
  - `v4l2_event*`, `v4l2_event_subscription`.
  - DV timings: `v4l2_bt_timings`, `v4l2_dv_timings*`.
- Ioctls:
  - Full `VIDIOC_*` definitions (query caps, format negotiation, stream on/off, controls, events, timings, decoder/encoder commands, debug ioctls).

**Dependencies**
- System headers: `<sys/time.h>`, `<sys/ioctl.h>`.
- Local compatibility headers: `ext/types-compat.h`, `ext/v4l2-common.h`, `ext/v4l2-controls.h`.
- Uses fixed-width ABI types (`__u32`, `__s64`, etc.) and packed struct layout for ABI stability.

**Integration role in this repo**
- Foundation header for the GStreamer V4L2 subsystem in `gst-plugins-good`.
- Enables compilation and interaction with kernel V4L2 devices without relying strictly on host distro header versions.
- Central contract used by capture/output, format negotiation, streaming queues, controls, metadata, and codec stateless/stateful paths.

**Risks / pitfalls**
- ABI sensitivity: changing struct layout, packing, enum values, or ioctl numbers breaks compatibility.
- Kernel drift risk: vendored header may lag/newer than runtime kernel; feature flags/caps must be checked at runtime.
- Deprecated aliases and obsolete formats/caps remain for compatibility; accidental use can cause portability issues.
- Multi-planar vs single-planar misuse (`*_MPLANE`, plane arrays, `bytesused/length` semantics) is a common integration bug source.
- Colorimetry defaults are contextual; wrong default mapping can silently produce incorrect color output.

**Study notes**
- Learn V4L2 flow in order: `QUERYCAP` → `ENUM_FMT`/`G_FMT`/`S_FMT` → `REQBUFS`/`QUERYBUF` → `QBUF`/`STREAMON` → `DQBUF`.
- Treat this file as ABI spec, not implementation.
- Focus first on these clusters: format structs, buffer structs/flags, controls API, and ioctl table.
- For codec controls, cross-read `ext/v4l2-controls.h` to understand pointed payload structs in `v4l2_ext_control`.

