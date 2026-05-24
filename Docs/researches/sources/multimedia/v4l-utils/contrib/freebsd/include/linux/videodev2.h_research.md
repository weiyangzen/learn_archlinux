# Research: sources/multimedia/v4l-utils/contrib/freebsd/include/linux/videodev2.h

Source group: `group-026248-ae8241da12e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/v4l-utils/contrib/freebsd/include/linux/videodev2.h`

### Purpose
FreeBSD-side copy/shim of Linux V4L2 userspace UAPI. It defines the ABI contract (types, enums, structs, flags, ioctls) used by `v4l-utils` and V4L2 applications/drivers to negotiate formats, buffers, controls, timings, events, tuner/audio/VBI, and streaming behavior.

### Important symbols and configuration
- Core coding helpers:
  - `v4l2_fourcc`, `v4l2_fourcc_be`
  - `VIDEO_MAX_FRAME`, `VIDEO_MAX_PLANES`
- Type/model enums:
  - `enum v4l2_buf_type`, `v4l2_memory`, `v4l2_field`, `v4l2_colorspace`, `v4l2_xfer_func`, `v4l2_ycbcr_encoding`, `v4l2_quantization`, `v4l2_ctrl_type`
- Capability/feature bitmasks:
  - `V4L2_CAP_*`, `V4L2_BUF_CAP_*`, `V4L2_FMT_FLAG_*`, `V4L2_BUF_FLAG_*`, `V4L2_CTRL_FLAG_*`
- Major ABI structs:
  - Device/query: `v4l2_capability`, `v4l2_fmtdesc`, `v4l2_format`
  - Pixel/buffering: `v4l2_pix_format`, `v4l2_pix_format_mplane`, `v4l2_requestbuffers`, `v4l2_plane`, `v4l2_buffer`, `v4l2_exportbuffer`, `v4l2_create_buffers`
  - Controls: `v4l2_control`, `v4l2_ext_control`, `v4l2_ext_controls`, `v4l2_queryctrl`, `v4l2_query_ext_ctrl`
  - Timing/events: `v4l2_dv_timings*`, `v4l2_event*`
- IOCTL surface:
  - Full `VIDIOC_*` table (e.g. `VIDIOC_QUERYCAP`, `VIDIOC_S/G_FMT`, `VIDIOC_REQBUFS`, `VIDIOC_QBUF/DQBUF`, `VIDIOC_STREAMON/OFF`, control/event/dv-timing ioctls).
- Compatibility toggles:
  - Fallback integer typedefs gated by `HAVE_LINUX_INTEGER_TYPES`.
  - Deprecated aliases retained for ABI continuity.

### Dependencies
- System headers: `<stdint.h>`, `<sys/time.h>`, `<sys/types.h>`, `<sys/ioctl.h>`
- V4L2 headers: `<linux/v4l2-common.h>`, `<linux/v4l2-controls.h>`
- Optional kernel-mode branch (`__KERNEL__`) includes Linux kernel type/ioctl headers.

### Integration role in repo
This file is the central compatibility interface for FreeBSD builds of `v4l-utils` contrib code. Other source files depend on these exact constants/layouts to perform ioctl calls and parse driver responses exactly like Linux userspace.

### Risks and gotchas
- ABI drift risk vs upstream Linux `videodev2.h` (new ioctls, controls, pixel formats).
- Struct layout sensitivity: packed structs, `unsigned long` fields, pointer unions, 32/64-bit differences.
- Strict reserved-field rules (many structs require zeroed `reserved[]`): violating can break forward/backward compatibility.
- Deprecated values remain visible; accidental use can cause behavioral mismatch.
- Known note in file: `v4l2_std_id`/PPC32 switch-width hack warning indicates historical width assumptions.

### Study notes
- Learn by workflow, not by line order:
  1. Capability probe (`VIDIOC_QUERYCAP`)
  2. Format enumerate/set (`VIDIOC_ENUM_FMT`, `VIDIOC_S/G_FMT`)
  3. Buffer lifecycle (`REQBUFS` → `QUERYBUF`/`QBUF`/`DQBUF` → `STREAMON/OFF`)
  4. Controls/events (`QUERY_EXT_CTRL`, `S/G_EXT_CTRLS`, subscribe/dq event)
- Treat this header as UAPI ABI spec: changes must preserve binary layout and ioctl numbers.

