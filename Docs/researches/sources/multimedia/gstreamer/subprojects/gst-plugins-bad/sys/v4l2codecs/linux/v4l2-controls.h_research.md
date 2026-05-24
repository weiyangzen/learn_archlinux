# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/v4l2codecs/linux/v4l2-controls.h

Source group: `group-024602-ca11dafd93ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/v4l2codecs/linux/drm_fourcc.h`

- **Purpose**
  - Local copy of DRM/KMS pixel-format and modifier UAPI definitions used by userspace codec/display interop.
  - Defines canonical `fourcc` pixel IDs plus vendor-scoped format modifiers (tiling/compression/layout metadata).

- **Important symbols/config**
  - Core macros: `fourcc_code()`, `DRM_FORMAT_*`, `DRM_FORMAT_BIG_ENDIAN`.
  - Modifier framework: `fourcc_mod_code()`, `fourcc_mod_get_vendor()`, `DRM_FORMAT_MOD_*`.
  - Large vendor modifier sets: Intel (`I915_FORMAT_MOD_*`), ARM AFBC/AFRC (`AFBC_FORMAT_MOD_*`, `AFRC_FORMAT_MOD_*`), NVIDIA block-linear, AMD tiled/DCC fields (`AMD_FMT_MOD_*`), Samsung/QCOM/Vivante/Broadcom/Allwinner/Amlogic.
  - Inline helper: `drm_fourcc_canonicalize_nvidia_format_mod()` for legacy NVIDIA modifier normalization.

- **Dependencies**
  - Uses kernel-style integer typedefs (`__u32`, `__u64`) from `types-compat.h`.
  - No runtime code except one inline helper; mostly constants/macros.

- **Integration role**
  - Lets `v4l2codecs` reason about dma-buf/image layouts beyond plain pixel format, especially for zero-copy paths between V4L2 decoders and GPU/display stacks.

- **Risks**
  - **UAPI drift**: local snapshot can lag kernel, causing missing/incorrect format/modifier negotiation.
  - **Alias/semantic mismatch**: wrong fourcc+modifier pairing can silently break buffer sharing.
  - **Vendor complexity**: many modifiers imply plane/order/alignment constraints not obvious at call sites.

- **Study notes**
  - Treat `(fourcc, modifier)` as inseparable.
  - For troubleshooting, focus first on vendor-specific plane/alignment rules in modifier comments.
  - Check whether downstream code assumes `DRM_FORMAT_MOD_LINEAR` vs “no modifier” (they are distinct).

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/v4l2codecs/linux/media.h`

- **Purpose**
  - Copy of Linux Media Controller UAPI for describing media graph topology (entities, pads, links, interfaces) and related ioctls.

- **Important symbols/config**
  - Device/entity structs: `media_device_info`, `media_entity_desc`, `media_pad_desc`, `media_link_desc`.
  - Newer topology API: `media_v2_entity/interface/pad/link`, `media_v2_topology`, `MEDIA_IOC_G_TOPOLOGY`.
  - IOCTLs: `MEDIA_IOC_DEVICE_INFO`, `MEDIA_IOC_ENUM_*`, `MEDIA_IOC_SETUP_LINK`, request API ioctls.
  - Compatibility/version macros: `MEDIA_V2_ENTITY_HAS_FLAGS()`, `MEDIA_V2_PAD_HAS_INDEX()`, legacy `MEDIA_ENT_T_*`.

- **Dependencies**
  - Includes `<stdint.h>` and local `linux/types-compat.h`.
  - Relies on `_IO*` ioctl macros supplied via `types-compat.h` platform includes.

- **Integration role**
  - Enables userspace discovery of codec/media pipelines and link setup behavior in MC-enabled V4L2 environments.

- **Risks**
  - **Version-sensitive fields**: behavior gated by `media_version`; mis-gating causes wrong parsing.
  - **Legacy symbol confusion**: old type/function aliases can mislead new code paths.
  - **Packed structs/ABI strictness**: layout must match kernel exactly.

- **Study notes**
  - Prefer v2 topology API for modern graph introspection.
  - Keep legacy defines only for compatibility paths; avoid in new logic.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/v4l2codecs/linux/types-compat.h`

- **Purpose**
  - Cross-platform compatibility shim for Linux UAPI-style types/macros on non-Linux systems (BSD/Illumos), while deferring to kernel headers on Linux.

- **Important symbols/config**
  - Defines kernel-like scalar types on non-Linux: `__u8/__u16/__u32/__u64`, etc.
  - Handles `__bitwise`/`__bitwise__` annotations.
  - Forces `__inline__` alias to `inline`.
  - Pulls ioctl macro headers (`<asm/ioctl.h>` on Linux, `<sys/ioccom.h>` on some non-Linux).

- **Dependencies**
  - Depends on GLib integer typedefs (`gint8`, `guint32`, etc.) via `<glib.h>`.

- **Integration role**
  - Foundation header used by the vendored Linux UAPI copies so they compile in GStreamer builds across platforms.

- **Risks**
  - **Type/ABI mismatch** if GLib or platform typedef assumptions differ.
  - **Macro collisions** (`__inline__`, bitwise macros) with other system headers.
  - **Platform ioctl macro differences** can affect ioctl constant generation.

- **Study notes**
  - This header is critical for portability; any edits should be validated on Linux + at least one BSD-like target.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/v4l2codecs/linux/v4l2-common.h`

- **Purpose**
  - Small shared V4L2 header with selection API constants and `v4l2_edid` struct.

- **Important symbols/config**
  - Selection targets: `V4L2_SEL_TGT_CROP*`, `V4L2_SEL_TGT_COMPOSE*`, `V4L2_SEL_TGT_NATIVE_SIZE`.
  - Selection flags: `V4L2_SEL_FLAG_GE/LE/KEEP_CONFIG`.
  - `struct v4l2_edid` for EDID block exchange.
  - Backward-compat aliases for old subdev target/flag names.

- **Dependencies**
  - Includes local `linux/types-compat.h`.

- **Integration role**
  - Supports crop/compose negotiation and EDID access semantics used by V4L2/subdev-facing code.

- **Risks**
  - Mostly low-risk constants, but alias usage can hide deprecated API usage patterns.

- **Study notes**
  - Prefer modern `V4L2_SEL_*` names; legacy aliases are transitional only.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/v4l2codecs/linux/v4l2-controls.h`

- **Purpose**
  - Large vendored V4L2 controls UAPI: control classes, control IDs (CIDs), enums, and stateless codec parameter structs (H264/HEVC/VP8/VP9/AV1/MPEG2/FWHT, plus camera/JPEG/FM/etc).

- **Important symbols/config**
  - Class namespaces: `V4L2_CTRL_CLASS_*` and bases (`V4L2_CID_*_BASE`).
  - Stateful + stateless codec controls:
    - Legacy/stateful codec CIDs (`V4L2_CID_MPEG_*`, HEVC encode controls).
    - Stateless decode controls (`V4L2_CID_STATELESS_*`) with detailed parameter structs.
  - Complex per-codec structs:
    - H.264: SPS/PPS/slice/decode params/DPB.
    - HEVC: SPS/PPS/slice/decode params/scaling/extended RPS.
    - VP8/VP9: frame params, entropy/probability tables.
    - AV1: sequence/frame/tile/film grain/global motion/etc.
  - Backward-compat aliases: MPEG naming mapped to codec class symbols.

- **Dependencies**
  - Includes `linux/types-compat.h`.
  - Assumes other V4L2 ABI enums/types are available in broader include graph (colorspace/xfer/quantization references in comments/fields).

- **Integration role**
  - Central contract between userspace and kernel drivers for configuring controls and passing parsed bitstream metadata, especially in stateless decode pipelines used by modern hardware codecs.

- **Risks**
  - **ABI fragility**: struct packing/field widths/order must match kernel exactly.
  - **Kernel feature skew**: missing/new controls across kernel versions can break negotiation.
  - **Driver variance**: not all drivers implement all optional controls; capability probing is mandatory.
  - **Semantic complexity**: many flags/arrays are spec-derived; wrong population can produce decode corruption rather than hard errors.

- **Study notes**
  - Treat this as an ABI spec, not business logic.
  - For stateless paths, map each codec control to bitstream parser output one-to-one and zero all reserved fields.
  - Build robust per-driver capability matrices instead of assuming presence of newer `STATELESS_*` controls.

