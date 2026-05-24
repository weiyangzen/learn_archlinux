# Research: sources/virtualization-containers/qemu/include/standard-headers/drm/drm_fourcc.h

Source group: `group-036457-ec77991c0fb1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/standard-headers/drm/drm_fourcc.h`

**Purpose**
- Authoritative DRM pixel-format and format-modifier definitions used to describe framebuffer memory layout as `fourcc + modifier`.
- Encodes both uncompressed pixel formats (RGB/YUV/etc.) and vendor-specific tiling/compression schemes in a stable UAPI-style header.
- Includes extensive contract comments: modifiers must uniquely describe layout, avoid aliases, and be treated as opaque tokens by higher layers.

**Important symbols / configuration**
- Core constructors and helpers:
- `fourcc_code(a,b,c,d)` builds 32-bit format IDs.
- `DRM_FORMAT_BIG_ENDIAN` marks big-endian variants.
- `fourcc_mod_code(vendor, val)`, `fourcc_mod_get_vendor()`, `fourcc_mod_is_vendor()` build/inspect 64-bit modifier IDs (top 8 bits vendor, lower 56 bits payload).
- Sentinel/common modifiers:
- `DRM_FORMAT_INVALID`, `DRM_FORMAT_MOD_INVALID`, `DRM_FORMAT_MOD_LINEAR`, legacy `DRM_FORMAT_MOD_NONE`.
- Large format namespace:
- Hundreds of `DRM_FORMAT_*` macros covering indexed, grayscale/channel-only, RGB(A) integer/float, packed and planar YUV, high bit-depth and multi-plane variants.
- Vendor namespaces and modifier ecosystems:
- Vendor IDs: `INTEL`, `AMD`, `NVIDIA`, `SAMSUNG`, `QCOM`, `VIVANTE`, `BROADCOM`, `ARM`, `ALLWINNER`, `AMLOGIC`, `MTK`, `APPLE`.
- Intel `I915_FORMAT_MOD_*` families (tiling + CCS/compression plane conventions).
- NVIDIA block-linear parameterized macros + `drm_fourcc_canonicalize_nvidia_format_mod()` compatibility helper.
- ARM AFBC/AFRC bitfield flags (`AFBC_FORMAT_MOD_*`, `AFRC_FORMAT_MOD_*`).
- AMD packed bitfield schema (`AMD_FMT_MOD_*`, `AMD_FMT_MOD_SET/GET/CLEAR`).
- Others: Broadcom SAND/UIF, Vivante tiling/TS/compression extension bits, Amlogic FBC layout/options, MediaTek tile/compression/10-bit layout, Apple GPU tiled(+compressed).

**Dependencies**
- Uses `uint32_t`/`uint64_t` types; expects fixed-width integer typedefs from including context.
- C/C++ compatibility guards via `extern "C"`.
- No runtime dependencies; all compile-time constants/macros plus one small inline function.

**Integration role**
- Shared ABI vocabulary between kernel DRM, userspace graphics/media stacks, and virtualization components.
- In QEMU’s `standard-headers` tree, this is effectively a synchronized external contract header used to interpret/advertise guest/host buffer formats and modifiers consistently.
- Critical for dma-buf/scanout/import-export interoperability where both format and exact memory layout must match.

**Risks / gotchas**
- Alias/interoperability risk: using non-canonical format+modifier pairs can break cross-driver sharing.
- Plane semantics risk: many modifiers redefine plane count/order/alignment; assuming base fourcc plane rules can be wrong.
- Bitfield misuse risk: vendor modifiers (notably AMD/NVIDIA/ARM) pack multiple constraints; invalid combinations may compile but fail at runtime.
- Endianness risk: presence of `DRM_FORMAT_BIG_ENDIAN` means byte-order assumptions must be explicit.
- Drift risk: since this is authoritative and frequently extended, stale copies in vendored trees can cause capability mismatches.

**Study notes**
- Read this header as a spec, not just constants: comments encode layout rules and validity constraints.
- When debugging format negotiation, verify all three together: `fourcc`, `modifier`, and plane metadata (count/stride/alignment).
- For vendor-specific debugging, decode modifier payload fields instead of treating values as opaque integers in logs.

