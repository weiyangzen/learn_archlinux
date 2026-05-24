# Research: sources/multimedia/libcamera/include/linux/media-bus-format.h

Source group: `group-025367-dea41fe64acd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/libcamera/include/linux/intel-ipu3.h`
- **Purpose:** UAPI contract for Intel IPU3 camera ISP metadata and parameter blobs (`V4L2_META_FMT_IPU3_PARAMS`, `V4L2_META_FMT_IPU3_STAT_3A`), including 3A stats and full fixed-function tuning blocks.
- **Important symbols/config:** `ipu3_uapi_stats_3a`, `ipu3_uapi_params`, `ipu3_uapi_flags`, and large config trees (`ipu3_uapi_acc_param`, ANR/BNR/SHD/IEFD/TCC/TNR/XNR structs). Heavy use of `__attribute__((packed))`, `aligned(32)`, bitfields, and fixed LUT sizes.
- **Dependencies:** `<linux/types.h>`, V4L2 control/id space and fourcc conventions (`V4L2_CID_INTEL_IPU3_*`, `v4l2_fourcc` expected from V4L2 headers).
- **Integration role:** Userspace (e.g., libcamera pipeline handlers) fills parameter meta-buffers and parses stats buffers exactly per this layout; `ipu3_uapi_flags` gates partial updates per frame.
- **Risks:** ABI fragility from packed bitfields and alignment assumptions; version/hardware differences (e.g., comments note unsupported AE output paths); oversized structs and buffer size macros can cause truncation/overrun if mis-sized; endianness/bitfield ordering sensitivity.
- **Study notes:** Trace `use` flag bits to concrete driver register programming; verify which blocks are actually consumed on target kernel; map per-block defaults/ranges into tuning validation before queueing metadata buffers.

### FILE: `sources/multimedia/libcamera/include/linux/media-bus-format.h`
- **Purpose:** Enumerates media bus pixel/metadata format IDs used between media entities/subdevices.
- **Important symbols/config:** `MEDIA_BUS_FMT_*` constants grouped by class (RGB, YUV, Bayer, JPEG, metadata), plus `MEDIA_BUS_FMT_FIXED` and `MEDIA_BUS_FMT_METADATA_FIXED`.
- **Dependencies:** Standalone macro header; consumed by V4L2 subdev pad-format APIs.
- **Integration role:** Format negotiation key for link validation and pipeline graph configuration in camera stacks.
- **Risks:** Confusing similarly named codes (`*_BE/LE`, `PADHI/PADLO`, Bayer order variants) can silently break color interpretation; numeric values are stable ABI and must never be repurposed.
- **Study notes:** Build a lookup table in tooling for human-readable decode and grouping by bit depth/pattern; double-check Bayer mosaic order and sample packing against sensor datasheets.

### FILE: `sources/multimedia/libcamera/include/linux/media.h`
- **Purpose:** Core Linux Media Controller UAPI for topology discovery, entity/pad/link modeling, and request API ioctls.
- **Important symbols/config:** `media_device_info`, `media_entity_desc`, `media_pad_desc`, `media_link_desc`, v2 topology structs (`media_v2_*`), ioctls (`MEDIA_IOC_*`), request ioctls (`MEDIA_REQUEST_IOC_*`), entity/function/interface enums and flags.
- **Dependencies:** `<linux/ioctl.h>`, `<linux/types.h>`.
- **Integration role:** Fundamental for graph enumeration and routing in libcamera: discover entities, query links, enable dynamic links, allocate/queue media requests.
- **Risks:** Mixing legacy (`MEDIA_IOC_ENUM_ENTITIES`) and v2 topology paths can create compatibility bugs; feature gating by `media_version` macros is mandatory; link-type and flag handling errors can misconfigure pipelines.
- **Study notes:** Prefer `MEDIA_IOC_G_TOPOLOGY` when available, fall back to legacy carefully; normalize entity function handling (legacy aliases vs new function IDs) in one abstraction layer.

### FILE: `sources/multimedia/libcamera/include/linux/rkisp1-config.h`
- **Purpose:** Rockchip ISP1 userspace API for per-frame ISP configuration, measurement setup, and statistics buffers, including newer extensible block-based params.
- **Important symbols/config:** Module bitmasks (`RKISP1_CIF_ISP_MODULE_*`), large config structs (`rkisp1_params_cfg`, `rkisp1_cif_isp_*`), stats buffer (`rkisp1_stat_buffer`), hardware version enum (`RKISP1_V10/V12/...`), extensible block protocol (`rkisp1_ext_params_*`, `RKISP1_EXT_PARAMS_MAX_SIZE`).
- **Dependencies:** `<linux/types.h>`, `<linux/media/v4l2-isp.h>` (for generic block header/version/flags), media device hw revision semantics.
- **Integration role:** Primary tuning/stats ABI for RKISP1 pipeline handlers; supports classic monolithic config and forward-extensible block stream.
- **Risks:** Hardware-version-dependent array lengths (AE/HIST/GOC) can be mishandled; block headers/types/sizes must be exact for extensible params; many fields are packed fixed-point/bit encodings with narrow valid ranges.
- **Study notes:** Centralize helpers for version-conditioned limits and block packing; validate `data_size` and per-block `size/type/flags` before submit; keep strict range-checking for fixed-point fields.

### FILE: `sources/multimedia/libcamera/include/linux/stddef.h`
- **Purpose:** Linux UAPI helper macros for struct layout patterns and attribute annotations in userspace-visible headers.
- **Important symbols/config:** `__struct_group`, `__DECLARE_FLEX_ARRAY`, fallback definitions for `__counted_by*`, `__always_inline`, `__kernel_nonstring`.
- **Dependencies:** None beyond preprocessor/C/C++ mode behavior.
- **Integration role:** Enables portable declaration of mirrored anonymous/named groups and flexible arrays across C/C++ consumers.
- **Risks:** C vs C++ differences (`__DECLARE_FLEX_ARRAY`) can surprise mixed-language builds; macro misuse can change ABI layout unintentionally.
- **Study notes:** Treat as foundational compatibility shim; when reading UAPI structs using these macros, inspect preprocessed output in both C and C++ if ABI is critical.

### FILE: `sources/multimedia/libcamera/include/linux/udmabuf.h`
- **Purpose:** UAPI for creating dma-buf exports from memfd-backed memory via `udmabuf` device ioctls.
- **Important symbols/config:** `udmabuf_create`, `udmabuf_create_list`, `UDMABUF_CREATE`, `UDMABUF_CREATE_LIST`, `UDMABUF_FLAGS_CLOEXEC`.
- **Dependencies:** `<linux/types.h>`, `<linux/ioctl.h>`.
- **Integration role:** Zero-copy/shared-buffer plumbing path useful for camera/video pipelines needing DMA-capable buffers from userspace allocations.
- **Risks:** Offset/size/page-alignment requirements and memfd lifetime rules can cause ioctl failure or invalid sharing; list variant uses flexible array and must be correctly sized.
- **Study notes:** Audit allocator path for alignment and fd ownership; prefer `CLOEXEC` to avoid fd leaks across exec.

### FILE: `sources/multimedia/libcamera/include/linux/v4l2-common.h`
- **Purpose:** Shared V4L2 common definitions, mainly selection target/flag constants and `v4l2_edid`.
- **Important symbols/config:** `V4L2_SEL_TGT_*`, `V4L2_SEL_FLAG_*`, `struct v4l2_edid`, backward-compat aliases for old subdev selection names.
- **Dependencies:** `<linux/types.h>`.
- **Integration role:** Used by both V4L2 node and subdev APIs for crop/compose/selection negotiation and EDID transport.
- **Risks:** Confusing active/default/bounds targets leads to wrong geometry programming; legacy alias usage may hide outdated API paths.
- **Study notes:** Normalize on modern `V4L2_SEL_TGT_*` names in code; keep compatibility aliases only at API boundaries.

