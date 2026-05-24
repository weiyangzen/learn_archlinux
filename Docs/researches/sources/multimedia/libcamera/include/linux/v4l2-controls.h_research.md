# Research: sources/multimedia/libcamera/include/linux/v4l2-controls.h

Source group: `group-025368-06a18c6ae830`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/include/linux/v4l2-controls.h`

- **Purpose**
  - UAPI control registry for V4L2: defines control classes, control IDs (`V4L2_CID_*`), enums, bit flags, and payload structs used with `VIDIOC_G/S/QUERY_EXT_CTRL`.
  - Covers legacy user/camera/FM/JPEG/DV controls and modern stateless codec controls (H264/HEVC/VP8/VP9/AV1, FWHT, HDR10 metadata).

- **Important symbols/configuration**
  - Class bases: `V4L2_CTRL_CLASS_*` and per-class `*_BASE` / `*_CLASS`.
  - ID allocation pattern: class base + offsets; includes reserved per-driver private ranges (`V4L2_CID_USER_*_BASE`).
  - Large codec schema: typed structs such as `v4l2_ctrl_h264_*`, `v4l2_ctrl_hevc_*`, `v4l2_ctrl_vp9_*`, `v4l2_ctrl_av1_*`.
  - Compatibility aliases retained (`V4L2_CTRL_CLASS_MPEG`, `V4L2_CID_MPEG_*`).
  - Extensive flag bitmasks and helper macros (`GENMASK`, `_BITUL`, predicate helpers like `V4L2_H264_CTRL_PRED_WEIGHTS_REQUIRED`).

- **Dependencies**
  - `<linux/const.h>` for bit macros, `<linux/types.h>` for fixed-width ABI types.
  - Included by `videodev2.h`; comments reference conversions like `v4l2_timeval_to_ns()` and other V4L2 enums.

- **Integration role**
  - Contract between userspace media stacks (e.g., libcamera, codec frameworks) and kernel drivers for control discovery and configuration.
  - Stateless decode controls encode parsed bitstream syntax into ioctl payloads, enabling hardware decoders that do partial/no header parsing.

- **Risks / gotchas**
  - **ABI sensitivity**: numeric IDs and struct layouts are UAPI-stable; mismatched headers vs running kernel can cause unsupported controls or semantic drift.
  - **Deprecated/alias fields** remain for compatibility; avoid new code relying on obsolete names.
  - Many structs require `reserved` bytes to be zeroed; non-zero can trigger `EINVAL` on strict drivers.
  - Some controls are dynamic-array style or driver-optional; userspace must probe capabilities, not assume presence.
  - Timestamp-linked reference fields (`*_ts`) require strict buffer lifecycle/order correctness.

- **Study notes**
  - Read by control class, not linearly: user/camera basics first, then codec-stateful, then codec-stateless blocks.
  - Build a map: `CID -> enum/flags -> payload struct -> expected buffer/ioctl sequencing`.
  - For AV1/HEVC/H264 stateless paths, cross-check comments referencing spec sections to align parser output with control fields.

---

## `sources/multimedia/libcamera/include/linux/v4l2-mediabus.h`

- **Purpose**
  - Defines media-bus frame format ABI (`struct v4l2_mbus_framefmt`) and legacy media-bus pixelcode enum bridge.

- **Important symbols/configuration**
  - `V4L2_MBUS_FRAMEFMT_SET_CSC`: indicates colorspace conversion-related format intent.
  - `struct v4l2_mbus_framefmt`: width/height/code/field/colorspace + union (`ycbcr_enc` or `hsv_enc`) + quantization/xfer/flags.
  - `enum v4l2_mbus_pixelcode` is frozen/deprecated; macro maps to `MEDIA_BUS_FMT_*` values.

- **Dependencies**
  - `<linux/media-bus-format.h>` (authoritative format codes), `<linux/videodev2.h>` (colorimetry/field enums), `<linux/types.h>`.

- **Integration role**
  - Core payload type for pad-format negotiation on subdevices and media graph entities (sensor/CSI bridge/ISP links).
  - Maintains backward compatibility for older userspace via deprecated pixelcode enum aliases.

- **Risks / gotchas**
  - Using `enum v4l2_mbus_pixelcode` for new formats is wrong; new definitions must come from `MEDIA_BUS_FMT_*`.
  - Metadata bus codes require zeroed colorimetry fields per comments.
  - Union field choice (`ycbcr_enc` vs `hsv_enc`) must match colorspace interpretation.

- **Study notes**
  - Treat `code` (`MEDIA_BUS_FMT_*`) as primary; legacy enum is compatibility only.
  - Correlate this struct with subdev ioctls in `v4l2-subdev.h` (`G/S_FMT`, enum code/size/interval).

---

## `sources/multimedia/libcamera/include/linux/v4l2-subdev.h`

- **Purpose**
  - Userspace UAPI for V4L2 sub-device nodes: pad-level format/selection/interval control, routing, capabilities, and subdev-specific ioctls.

- **Important symbols/configuration**
  - Format scope: `enum v4l2_subdev_format_whence` (`TRY` vs `ACTIVE`).
  - Pad/stream structs: `v4l2_subdev_format`, `*_mbus_code_enum`, `*_frame_size_enum`, `*_frame_interval(_enum)`, `v4l2_subdev_selection`.
  - Multiplexing/routing: `v4l2_subdev_route`, `v4l2_subdev_routing`, flags `V4L2_SUBDEV_ROUTE_FL_*`.
  - Capability negotiation:
    - Device caps: `V4L2_SUBDEV_CAP_RO_SUBDEV`, `V4L2_SUBDEV_CAP_STREAMS`.
    - Client caps: `V4L2_SUBDEV_CLIENT_CAP_STREAMS`, `...INTERVAL_USES_WHICH`.
  - Ioctl namespace: `VIDIOC_SUBDEV_*` plus aliases for standard V4L2 timing/EDID ioctls.

- **Dependencies**
  - `<linux/v4l2-common.h>` (rect/fract/selection helpers), `<linux/v4l2-mediabus.h>`, ioctl/type headers.

- **Integration role**
  - Control plane for media-controller pipelines: negotiate formats and frame timings per pad, set crop/selection, configure stream routing for multi-stream subdevs.
  - Bridge between libcamera-style graph configuration and kernel subdev drivers.

- **Risks / gotchas**
  - Stream-aware behavior is gated by client caps; without setting client capability, kernel forces stream fields to 0.
  - Interval `which` semantics are capability-gated (`INTERVAL_USES_WHICH`), otherwise forced to `ACTIVE`.
  - Obsolete crop API exists but superseded by selection; prefer selection in new code.
  - User pointers in routing (`routes` as `__u64`) and variable-length patterns require careful buffer sizing and zeroed reserved fields.

- **Study notes**
  - Understand ioctl workflow: `QUERYCAP` → set client caps → enumerate codes/sizes/intervals → set formats/selection → configure routing.
  - For multiplexed sensors/ISPs, focus on interaction between `stream` fields and route table state.

