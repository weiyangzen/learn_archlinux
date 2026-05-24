# Research: sources/multimedia/libcamera/include/linux/bcm2835-isp.h

Source group: `group-025366-72696a6cf104`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/include/linux/README`
**Purpose**
- Declares this directory as imported Linux UAPI material (kernel v7.0 snapshot) and explicitly non-editable by hand.

**Important symbols/configuration**
- No code symbols; policy-only file.

**Dependencies**
- Process dependency: update should come from upstream import workflow, not ad-hoc edits.

**Integration role**
- Guards ABI consistency for libcamera’s vendored Linux headers.

**Risks**
- Manual edits can silently diverge from upstream kernel UAPI and break compatibility/debuggability.

**Study notes**
- Treat files under this directory as generated/vendor-imported artifacts in reviews.

---

## FILE: `sources/multimedia/libcamera/include/linux/bcm2835-isp.h`
**Purpose**
- UAPI for Raspberry Pi BCM2835 ISP V4L2 controls and ISP statistics payloads.

**Important symbols/configuration**
- Custom control IDs: `V4L2_CID_USER_BCM2835_ISP_*` (CC matrix, lens shading, black level, GEQ, gamma, denoise, sharpen, DPC, CDN).
- Parameter structs: `bcm2835_isp_custom_ccm`, `bcm2835_isp_lens_shading`, `bcm2835_isp_gamma`, `bcm2835_isp_denoise`, etc.
- Statistics ABI: `bcm2835_isp_stats` plus fixed region/bin constants (`NUM_HISTOGRAM_BINS`, `AWB_REGIONS`, etc.).
- Explicit note: structs are mapped to MMAL firmware parameter structs.

**Dependencies**
- `#include <linux/v4l2-controls.h>` and V4L2 user-control base IDs.
- Runtime coupling to firmware/MMAL layout expectations.

**Integration role**
- Defines the binary contract between userspace camera stack (e.g., libcamera pipeline components) and bcm2835 ISP driver nodes.

**Risks**
- ABI/packing mismatch is high-impact (wrong struct layout => corrupted controls/statistics).
- `dmabuf` field in lens shading requires valid DMA-BUF lifetime/ownership handling.
- Comment notes unsupported `ref_transform`; non-zero may be undefined behavior.
- Fixed-point/rational fields need careful scaling and denominator handling.

**Study notes**
- Validate each control payload size against kernel expectations before `VIDIOC_S_EXT_CTRLS`.
- Treat stats dimensions as compile-time contract; avoid hardcoding alternative grid sizes unless driver confirms.

---

## FILE: `sources/multimedia/libcamera/include/linux/dma-buf.h`
**Purpose**
- UAPI for DMA-BUF synchronization and sync-file import/export interop.

**Important symbols/configuration**
- CPU map coherency sync: `DMA_BUF_IOCTL_SYNC` with `struct dma_buf_sync` and flags `DMA_BUF_SYNC_START/END`, `READ/WRITE`.
- Explicit sync interop: `DMA_BUF_IOCTL_EXPORT_SYNC_FILE` / `DMA_BUF_IOCTL_IMPORT_SYNC_FILE`.
- Naming ioctl defines: `DMA_BUF_SET_NAME*` variants (32/64 ABI history note).

**Dependencies**
- `linux/ioctl.h`, `linux/types.h`.
- Interacts with poll/fence/sync_file mechanisms and GPU/media drivers’ sync models.

**Integration role**
- Bridge between shared buffer allocation/mapping and correctness of producer-consumer ordering across devices/CPU.

**Risks**
- Sync ioctls only guarantee cache coherency, not mutual exclusion/order by themselves.
- Missing START/END bracketing can produce stale/corrupt CPU-visible data.
- Export/import fence sequence is non-atomic; userspace must serialize around races.

**Study notes**
- Document per-buffer sync protocol in calling code; pair every START with END using same RW flags.

---

## FILE: `sources/multimedia/libcamera/include/linux/dma-heap.h`
**Purpose**
- UAPI for allocating DMA-BUFs from named DMA heaps.

**Important symbols/configuration**
- `struct dma_heap_allocation_data` and `DMA_HEAP_IOCTL_ALLOC`.
- Validation masks: `DMA_HEAP_VALID_FD_FLAGS`, `DMA_HEAP_VALID_HEAP_FLAGS` (currently zero heap flags).

**Dependencies**
- `linux/ioctl.h`, `linux/types.h`; requires userspace `O_*` fd flags semantics.

**Integration role**
- Standard allocator entry point for dmabuf-backed memory later shared via DRM/V4L2/etc.

**Risks**
- Wrong `fd_flags` or non-zero unsupported `heap_flags` cause allocation failure.
- Caller must handle returned fd lifecycle and error paths robustly.

**Study notes**
- Keep allocation wrappers strict on allowed flags and alignment/size expectations from downstream consumers.

---

## FILE: `sources/multimedia/libcamera/include/linux/drm.h`
**Purpose**
- Core DRM userspace API header: object types, capabilities, syncobj, events, and ioctl numbers.

**Important symbols/configuration**
- Core ioctls: `DRM_IOCTL_*` for GEM, PRIME, modeset hooks, syncobj, leases, events.
- Capability querying: `DRM_CAP_*`, client caps `DRM_CLIENT_CAP_*`.
- PRIME sharing contract: `drm_prime_handle`, import/export ioctls.
- Sync object/timeline structs: `drm_syncobj_*`.
- Event ABI: `drm_event`, `drm_event_vblank`, `drm_event_crtc_sequence`.

**Dependencies**
- Linux/BSD conditional type setup, includes `drm_mode.h`.
- Tightly coupled with KMS/driver implementations and userspace (libdrm, compositors, media stacks).

**Integration role**
- Primary ioctl ABI surface for display/GPU buffer/resource management and synchronization.

**Risks**
- Handle lifecycle pitfalls (`GEM_CLOSE` semantics, duplicate handles via imports).
- Capability assumptions can break on older/newer kernels; must probe via `GET_CAP`/`SET_CLIENT_CAP`.
- Legacy and modern APIs coexist; mixing incorrectly can cause subtle regressions.

**Study notes**
- Treat all object IDs/handles as scoped resources with explicit close paths.
- Use feature probing, not kernel-version guessing.

---

## FILE: `sources/multimedia/libcamera/include/linux/drm_fourcc.h`
**Purpose**
- Authoritative DRM pixel format FourCC and format-modifier definitions.

**Important symbols/configuration**
- `fourcc_code()` and many `DRM_FORMAT_*` pixel formats (RGB, YUV, Bayer, compressed, HDR/floating-point, etc.).
- Modifier framework: vendor namespace in upper bits, `fourcc_mod_code()`, `DRM_FORMAT_MOD_*`.
- Large vendor-specific modifier sets (Intel, AMD, NVIDIA, Broadcom, ARM AFBC/AFRC, etc.).

**Dependencies**
- Includes `drm.h`; consumed by KMS framebuffer APIs (`ADDFB2`, plane format negotiation).

**Integration role**
- Canonical format/layout token system for cross-driver and cross-subsystem buffer sharing.

**Risks**
- Wrong format/modifier pairing causes import failure or silent misinterpretation.
- Multi-plane layout assumptions must follow FourCC definition exactly.
- Snapshot appears to include vendor alias overlaps (`MTK`/`MIPI`, `APPLE`/`RPI`) and potential Intel modifier value reuse; verify upstream intent before relying on uniqueness assumptions.

**Study notes**
- In negotiation code, treat modifiers as opaque equality tokens; avoid deriving semantics unless vendor docs explicitly require it.

---

## FILE: `sources/multimedia/libcamera/include/linux/drm_mode.h`
**Purpose**
- DRM/KMS mode-setting UAPI: modes, connectors, properties, framebuffers, planes, atomic commits, blobs, leasing.

**Important symbols/configuration**
- Core structs: `drm_mode_modeinfo`, `drm_mode_get_connector`, `drm_mode_fb_cmd2`, `drm_mode_atomic`.
- Flags: mode flags (`DRM_MODE_FLAG_*`), page flip flags, atomic flags, FB modifier flag.
- Property system and object model constants (`DRM_MODE_OBJECT_*`).
- Dumb buffer/legacy structs and modern atomic pathways coexist.

**Dependencies**
- Includes `drm.h`; relies on FourCC/modifier definitions from `drm_fourcc.h` for `fb_cmd2.pixel_format/modifier`.

**Integration role**
- Defines the userspace contract for display topology discovery and state programming.

**Risks**
- Two-phase “count then fetch” ioctls are racy; must retry on hotplug changes.
- Atomic commits need correct object/property arrays and capability enabling.
- Misusing FB modifiers (`DRM_MODE_FB_MODIFIERS` + per-plane identical modifier requirement) can fail or render incorrectly.

**Study notes**
- Prefer atomic KMS flow with explicit capability enabling and robust re-query loops after hotplug.
- Keep strict handling of blob lifetimes and object ID ownership.

---

## FILE: `sources/multimedia/libcamera/include/linux/dw100.h`
**Purpose**
- Minimal V4L2 UAPI extension for DW100 dewarping control.

**Important symbols/configuration**
- Control ID: `V4L2_CID_DW100_DEWARPING_16x16_VERTEX_MAP` (`V4L2_CID_USER_DW100_BASE + 1`).

**Dependencies**
- `#include <linux/v4l2-controls.h>`.
- External documentation pointer: `Documentation/userspace-api/media/drivers/dw100.rst`.

**Integration role**
- Adds one driver-specific control hook used by userspace to provide dewarping vertex map data.

**Risks**
- This header alone does not define payload format; callers must follow external driver doc precisely.
- Driver-specific user control base/version mismatches can break control dispatch.

**Study notes**
- Pair this control with kernel doc and runtime control introspection (`VIDIOC_QUERYCTRL`/`QUERY_EXT_CTRL`) before issuing payloads.

