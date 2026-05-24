# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/ext/drm_fourcc.h

Source group: `group-024786-04e160651820`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/ext/drm_fourcc.h`

**Purpose**
- Defines canonical DRM pixel format FourCC constants and format modifier constants/macros used to describe framebuffer memory layout (linear, tiled, compressed, vendor-specific).
- Serves as an interoperability contract between kernel/user-space graphics/video stacks (KMS/GBM/EGL/Vulkan/media pipelines).

**Important symbols / configuration**
- Core encoding:
  - `fourcc_code(a,b,c,d)` builds 32-bit FourCC.
  - `DRM_FORMAT_BIG_ENDIAN` marks endianness flag bit.
  - `DRM_FORMAT_INVALID` sentinel format.
- Format families:
  - RGB/RGBA variants (`DRM_FORMAT_XRGB8888`, `DRM_FORMAT_ARGB2101010`, etc.).
  - Packed and planar YUV (`YUYV`, `NV12`, `P010`, `YUV420`, etc.).
  - High bit depth / float / multi-plane alpha variants.
- Modifier framework:
  - Vendor namespace constants `DRM_FORMAT_MOD_VENDOR_*`.
  - `fourcc_mod_code(vendor,val)`, `fourcc_mod_get_vendor`, `fourcc_mod_is_vendor`.
  - Generic modifier sentinels: `DRM_FORMAT_MOD_INVALID`, `DRM_FORMAT_MOD_LINEAR`, legacy `DRM_FORMAT_MOD_NONE`.
- Major vendor modifier blocks:
  - Intel `I915_FORMAT_MOD_*` (tiling + CCS/DCC-like metadata layouts).
  - NVIDIA block-linear helpers + canonicalizer `drm_fourcc_canonicalize_nvidia_format_mod`.
  - Samsung/QCOM/Vivante/Broadcom/Arm/Amlogic/MTK/Apple/AMD families.
- Bitfield helper APIs:
  - Broadcom parameter packing helpers.
  - Arm AFBC/AFRC feature bits.
  - AMD modifier field masks/shifts + `AMD_FMT_MOD_SET/GET/CLEAR`.

**Dependencies**
- Only direct include is `<glib.h>` for `guint32`/`guint64`.
- C/C++ compatibility via `extern "C"` guards.
- No runtime linkage; mostly compile-time constants/macros plus one `static inline` helper.

**Integration role**
- Shared low-level schema used by GStreamer video code when importing/exporting DMA-BUF/DRM-backed frames and negotiating exact buffer layouts across components/drivers.
- Enables safe matching on `(format, modifier)` pairs rather than format-only matching, which is critical for zero-copy interoperability.

**Risks / pitfalls**
- Divergence risk from upstream Linux `drm_fourcc.h` can cause mismatched format/modifier IDs and negotiation failures.
- Modifier misuse risk: many formats require specific plane counts/order/alignment; wrong assumptions break rendering/decoding or cause subtle corruption.
- Legacy ambiguity: confusing `DRM_FORMAT_MOD_NONE` with “unspecified modifier” semantics can produce incorrect layout assumptions.
- Vendor bitfield complexity (especially AMD/NVIDIA/Arm) raises chance of incorrectly composed modifiers if helpers are bypassed.

**Study notes**
- Treat modifiers as opaque unless handling a specific vendor definition.
- Always reason on full `(fourcc, modifier)` compatibility, not FourCC alone.
- For debugging negotiation bugs, verify:
  - plane count/order expectations per format/modifier comment,
  - modifier vendor and encoded fields,
  - linear vs implicit-layout API semantics.

