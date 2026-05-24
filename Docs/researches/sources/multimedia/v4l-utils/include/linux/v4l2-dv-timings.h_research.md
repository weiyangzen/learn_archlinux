# Research: sources/multimedia/v4l-utils/include/linux/v4l2-dv-timings.h

Source group: `group-026273-5ee78d08fa31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/v4l-utils/include/linux/v4l2-controls.h`

- **Purpose:** Canonical UAPI header defining V4L2 control IDs, enums, flags, and control payload structs for user controls, camera/radio/DV classes, codec controls, and stateless decode interfaces.
- **Important symbols/configuration:**  
  `V4L2_CTRL_CLASS_*` class bases; `V4L2_CID_*` numeric control IDs by class/range; many enum domains for control values; legacy alias macros (`MPEG` -> `CODEC`); stateless codec structs (`v4l2_ctrl_h264_*`, `v4l2_ctrl_hevc_*`, `v4l2_ctrl_vp8_frame`, `v4l2_ctrl_vp9_*`, `v4l2_ctrl_av1_*`); HDR10 structs (`v4l2_ctrl_hdr10_*`); bit flags/masks for per-codec metadata.
- **Dependencies:** `<linux/types.h>`, `<linux/const.h>`; consumed alongside `videodev2.h` and media ioctl flows.
- **Integration role:** Contract between userspace and kernel drivers for `VIDIOC_{G,S,TRY}_CTRL(S)` and extended controls; central for codec configuration, per-frame stateless decode metadata, and camera ISP tuning.
- **Risks:** ABI-sensitive numeric IDs/struct layouts; many deprecated aliases must remain for compatibility; easy to misconfigure required per-frame fields (timestamps, DPB/reference indices, bit sizes), causing decode failures; large flag surface increases cross-driver behavior variance.
- **Study notes:** Read by class/range, not linearly. Track “stateful encode controls” vs “stateless per-frame controls.” For stateless codecs, map each struct field back to spec sections cited in comments and validate zeroed reserved fields/array bounds.

## `sources/multimedia/v4l-utils/include/linux/v4l2-dv-timings.h`

- **Purpose:** Macro catalog of predefined Digital Video timings (CEA, DMT, SDI) for constructing `struct v4l2_dv_timings`.
- **Important symbols/configuration:**  
  `V4L2_INIT_BT_TIMINGS` (GCC <4.6 anonymous union workaround); hundreds of `V4L2_DV_BT_*` timing macros encoding resolution/interlace/pixelclock/blanking/polarity/standard flags/VIC identifiers.
- **Dependencies:** Relies on DV timing structs/flags/constants from V4L2 DV timing UAPI (`videodev2.h` family).
- **Integration role:** Shared preset table used by drivers/tools to expose and match standard display/video modes with consistent timing parameters.
- **Risks:** Macro-heavy data can hide parameter mistakes; nominal vs HDMI double-clock notes are easy to miss; legacy compiler compatibility branch is unusual and can surprise static analysis.
- **Study notes:** Treat each macro as structured data row; compare modes by `pixelclock`, blanking intervals, interlace flags, and `V4L2_DV_FL_*` capability bits (CEA VIC/HDMI VIC/reduced blanking).

## `sources/multimedia/v4l-utils/include/linux/v4l2-mediabus.h`

- **Purpose:** Defines media-bus frame format UAPI and compatibility pixelcode enum mapping to media-bus format IDs.
- **Important symbols/configuration:**  
  `struct v4l2_mbus_framefmt` (width/height/code/field/colorspace/encoding/quantization/xfer/flags/reserved); `V4L2_MBUS_FRAMEFMT_SET_CSC`; deprecated `enum v4l2_mbus_pixelcode` populated via `V4L2_MBUS_FROM_MEDIA_BUS_FMT(...)`.
- **Dependencies:** `<linux/media-bus-format.h>`, `<linux/types.h>`, `<linux/videodev2.h>`.
- **Integration role:** Core format payload type used by sub-device pad format negotiation and media pipeline configuration.
- **Risks:** Deprecated pixelcode enum is frozen; new formats must come from `MEDIA_BUS_FMT_*`; confusion between YCbCr and HSV union field can cause wrong CSC metadata.
- **Study notes:** Prefer `MEDIA_BUS_FMT_*` in new code; verify metadata mbus codes keep field/colorspace/encoding/quantization/xfer zero as documented.

## `sources/multimedia/v4l-utils/include/linux/v4l2-subdev.h`

- **Purpose:** Userspace API for V4L2 sub-devices (pad formats, selection/crop, frame intervals, routing/streams, capabilities, and subdev-specific ioctls).
- **Important symbols/configuration:**  
  `enum v4l2_subdev_format_whence`; structs for format/crop/selection/enumeration/frame interval/routing/client caps; capability flags (`V4L2_SUBDEV_CAP_*`, `V4L2_SUBDEV_CLIENT_CAP_*`); route flag `V4L2_SUBDEV_ROUTE_FL_ACTIVE`; ioctl set `VIDIOC_SUBDEV_*`.
- **Dependencies:** `<linux/v4l2-common.h>`, `<linux/v4l2-mediabus.h>`, ioctl/type headers.
- **Integration role:** Main control plane for media-controller pipelines and sensor/bridge subdev negotiation, especially multi-stream routing and pad-level configuration.
- **Risks:** TRY vs ACTIVE confusion; stream-aware behavior gated by client caps (kernel may force `stream=0`/ACTIVE defaults otherwise); crop API marked obsolete in favor of selection; userspace must zero reserved fields for forward compatibility.
- **Study notes:** In stream-capable pipelines, set client caps early, then use routing + per-stream format/interval ioctls consistently. Treat deprecated crop paths as compatibility only.

## `sources/multimedia/v4l-utils/include/linux/vesa.h`

- **Purpose:** Minimal UAPI enum for VESA display blanking/power-management modes.
- **Important symbols/configuration:**  
  `enum vesa_blank_mode` values and matching macro aliases: `VESA_NO_BLANKING`, `VESA_VSYNC_SUSPEND`, `VESA_HSYNC_SUSPEND`, `VESA_POWERDOWN`, `VESA_BLANK_MAX`.
- **Dependencies:** None beyond basic C/UAPI inclusion.
- **Integration role:** Shared symbolic constants for blanking state control in display-related kernel/userspace interfaces.
- **Risks:** Tiny header but dual enum+macro alias pattern can be confusing in mixed code style.
- **Study notes:** `VESA_POWERDOWN` is bitwise combination of HSync/VSync suspend; semantic intent is power-save state, not just visual blanking.

