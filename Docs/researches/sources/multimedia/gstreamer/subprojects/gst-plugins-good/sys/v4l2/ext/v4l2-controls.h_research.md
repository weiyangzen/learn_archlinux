# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/ext/v4l2-controls.h

Source group: `group-025051-e75061a2519e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/ext/drm_fourcc.h`

**Purpose**
- Local copy of DRM/KMS pixel format (`DRM_FORMAT_*`) and format-modifier (`DRM_FORMAT_MOD_*`) UAPI definitions used to describe framebuffer memory layout precisely as `fourcc + modifier`.

**Important symbols / configuration**
- Core constructors: `fourcc_code(...)`, `fourcc_mod_code(vendor, val)`.
- Base sentinels: `DRM_FORMAT_INVALID`, `DRM_FORMAT_MOD_INVALID`, `DRM_FORMAT_MOD_LINEAR`.
- Large enum space of RGB/YUV/planar/packed formats (`DRM_FORMAT_NV12`, `DRM_FORMAT_ARGB8888`, etc.).
- Vendor modifier namespaces and IDs: Intel, AMD, NVIDIA, Samsung, QCOM, Vivante, Broadcom, ARM, Allwinner, Amlogic.
- Vendor-specific modifier packing helpers/macros (e.g., Broadcom param encoding, AMD bitfield shifts/masks, NVIDIA canonicalization helper).

**Dependencies**
- Relies on fixed-width Linux-style types (`__u8/__u32/__u64`) from `types-compat.h`.
- C/C++ guarded (`extern "C"`), header-only macro/API surface.

**Integration role**
- Enables GStreamer V4L2/DRM interop code to negotiate/import/export DMA-BUF buffers with explicit layout semantics across drivers/devices.
- Acts as a stable in-tree fallback when system kernel headers are missing/old/inconsistent.

**Risks**
- Drift from kernel authoritative `drm_fourcc.h` can cause missing/new modifier mismatches.
- Modifier semantics are strict; wrong plane ordering/alignment interpretation causes subtle corruption.
- Some macros encode multi-bit fields manually; misuse can create invalid but syntactically valid modifiers.

**Study notes**
- Treat modifier values as opaque unless implementing a specific vendor path.
- For compatibility debugging, verify both `fourcc` and modifier equality plus plane count/order requirements.
- AMD/NVIDIA/Intel sections are high-value for understanding compressed/tiled memory contracts.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/ext/types-compat.h`

**Purpose**
- Cross-platform type shim to provide Linux UAPI-like primitive types on non-Linux systems (BSD/Illumos), while deferring to native kernel headers on Linux.

**Important symbols / configuration**
- Defines `__inline__` as `inline`.
- Linux path: includes `<linux/types.h>` and `<asm/ioctl.h>`.
- Non-Linux path: maps GLib integer types to `__s*`/`__u*`, defines `__bitwise__`/`__bitwise`, and `__le32`.

**Dependencies**
- Requires `<glib.h>` for `gint*`/`guint*`.
- Optional `<sys/ioccom.h>` on Illumos/Solaris path.

**Integration role**
- Foundation header for other vendored V4L2/DRM headers in `ext/`, allowing them to compile outside Linux kernel header environments.

**Risks**
- ABI assumptions depend on GLib type widths matching Linux expectations.
- Potential macro conflicts (`__bitwise`, `__inline__`) with toolchains/static analyzers.
- If included in unusual order with other system headers, duplicate/variant typedef behavior may surface.

**Study notes**
- This file is the portability boundary; most downstream UAPI headers assume these typedefs exist.
- When porting, validate endianness annotations and ioctl macro availability early.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/ext/v4l2-common.h`

**Purpose**
- Small subset of shared V4L2 common definitions, mainly selection target/flag constants and EDID struct.

**Important symbols / configuration**
- Selection targets: crop/compose current/default/bounds/native/padded (`V4L2_SEL_TGT_*`).
- Selection flags: `V4L2_SEL_FLAG_GE/LE/KEEP_CONFIG`.
- `struct v4l2_edid` for EDID block transfer.
- Backward-compat aliases for older subdev naming (`V4L2_SUBDEV_SEL_*`).

**Dependencies**
- Includes `ext/types-compat.h` for `__u*` types.

**Integration role**
- Supplies constants/structs expected by V4L2 ioctls used by capture/output/subdevice code paths in GStreamer.

**Risks**
- Backward-compat aliases are marked “to be removed”; upstream API evolution can eventually desync expectations.
- Wrong target/flag combinations can lead to rejected ioctls or unintended crop/compose behavior.

**Study notes**
- Keep this aligned with the paired `videodev2` expectations in the same ext set.
- Useful for understanding how pipeline stages negotiate active rectangles vs bounds/defaults.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/ext/v4l2-controls.h`

**Purpose**
- Large vendored V4L2 control-ID and control-payload definition header (historically split from `videodev2.h`), covering legacy user/camera controls and modern stateless codec controls.

**Important symbols / configuration**
- Control classes: `V4L2_CTRL_CLASS_*` (USER, CODEC, CAMERA, JPEG, IMAGE_SOURCE/PROC, DV, FM, RF, DETECT, CODEC_STATELESS, COLORIMETRY).
- Massive `V4L2_CID_*` namespace for:
  - Classic camera/audio/image controls.
  - Stateful codec encoder/decoder knobs (MPEG/H264/HEVC/VPx/etc.).
  - Stateless decode metadata controls and structs for H264/HEVC/VP8/VP9/AV1/MPEG2/FWHT.
  - HDR/colorimetry payloads (`v4l2_ctrl_hdr10_*`).
- Rich struct definitions that mirror bitstream syntax elements (`v4l2_ctrl_h264_*`, `v4l2_ctrl_hevc_*`, `v4l2_ctrl_vp9_*`, `v4l2_ctrl_av1_*`), including DPB/reference timestamps and flags.

**Dependencies**
- Includes `ext/types-compat.h`.
- Implicitly expects kernel-style helper macros/types in include chain (`_BITUL`, `GENMASK`, V4L2 enums from related headers like `videodev2.h`).

**Integration role**
- Contract layer between userspace and V4L2 drivers for `VIDIOC_[GS]_EXT_CTRLS` and stateless codec pipelines.
- In GStreamer context, critical for hardware decode/encode element control negotiation and per-frame metadata submission.

**Risks**
- Header/version skew is high-impact: missing/renamed CIDs or struct field changes can break capability probing or decode controls.
- Many structs require zeroed reserved fields and strict semantic correctness; malformed control payloads can fail decode or cause hard-to-debug output errors.
- Standalone inclusion risk: this file references concepts/macros usually provided by broader V4L2 header set.

**Study notes**
- Treat as UAPI schema, not business logic.
- For stateless codecs, focus on CID-to-struct mapping and timestamp/reference semantics first.
- Build a per-codec checklist (required controls, ordering, per-frame invariants) when auditing pipeline integration.

