# Research: sources/graphics/drm/include/drm/drm_fourcc.h

Source group: `group-020521-fb94aaeb7ed3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/drm/include/drm/README`
- **Purpose:** Process/policy document for libdrm’s `include/drm` UAPI headers; establishes that these headers are kernel-derived and must not diverge locally.
- **Important symbols/configuration:** No code symbols; key operational rules are `make headers_install`, sourcing from non-rebased kernel branches (example: `drm-next`), and required commit message metadata (`Generated using make headers_install`, source commit SHA).
- **Dependencies:** Organizational dependency on Linux kernel UAPI headers and upstream review flow (`dri-devel`, `git send-email`).
- **Integration role:** Governance layer preventing libdrm/kernel UABI skew; defines what gets installed as public API versus driver-private headers.
- **Risks:** Header drift, accidental ABI breaks, legacy UMS/DRI1 compatibility traps, platform-local forks that become unsupportable.
- **Study notes:** The “Outdated or Broken Headers” list is a live risk register; useful for spotting historical ABI debt and where libdrm intentionally abstracts kernel ABI (e.g., nouveau).

## `sources/graphics/drm/include/drm/amdgpu_drm.h`
- **Purpose:** AMDGPU userspace UAPI: ioctl numbers, request/response structs, flags, and enums for memory management, command submission, sync/fences, VM, scheduling, info queries, and user queues.
- **Important symbols/configuration:**  
  `DRM_AMDGPU_*` ioctl IDs; `DRM_IOCTL_AMDGPU_*`; memory domains (`AMDGPU_GEM_DOMAIN_*`); BO create flags (`AMDGPU_GEM_CREATE_*`); VA/map flags (`AMDGPU_VA_OP_*`, `AMDGPU_VM_PAGE_*`); CS chunk IDs (`AMDGPU_CHUNK_ID_*`); info queries (`AMDGPU_INFO_*`); hardware IP IDs (`AMDGPU_HW_IP_*`); format/tiling bitfield helpers (`AMDGPU_TILING_SET/GET`).
- **Dependencies:** Includes `drm.h`; relies on fixed-width UAPI types (`__u32`, `__u64`, etc.), DRM ioctl encoding macros, and generic syncobj/DRM concepts.
- **Integration role:** Driver-specific extension layer on top of DRM core; this is the contract Mesa/compute runtimes use to talk to amdgpu kernel driver.
- **Risks:**  
  ABI fragility from bitfield misuse, strict alignment/size requirements, 32/64 userspace pointer handling in structs, privilege-sensitive ops (priority overrides), and userptr/user queue paths with explicit reliability/security caveats.
- **Study notes:** Read by subsystem: GEM/BO lifecycle, VA mapping, CS submission model, sync model (fence/syncobj/timeline), then `AMDGPU_INFO_*` capability discovery; many flags are ASIC-generation-sensitive.

## `sources/graphics/drm/include/drm/drm.h`
- **Purpose:** Core DRM UAPI foundation shared across drivers: base ioctls, common structs, capability negotiation, GEM/PRIME/syncobj/event interfaces.
- **Important symbols/configuration:**  
  ioctl encoding (`DRM_IO*`), generic ioctl ranges (`DRM_COMMAND_BASE..END`), capability IDs (`DRM_CAP_*`), client caps (`DRM_CLIENT_CAP_*`), GEM/PRIME structs, syncobj timeline structs, event types (`DRM_EVENT_*`).
- **Dependencies:** Platform split (`__linux__` vs BSD typedef path), includes `drm_mode.h` mid-file, uses libc/open flags and kernel ioctls/types.
- **Integration role:** ABI “spine” between userspace and all DRM drivers; driver-specific headers (like amdgpu) compose on this base.
- **Risks:** Large legacy surface (DMA/AGP/context-era APIs) plus modern APIs; userspace must handle subtle semantics (e.g., GEM handle dedup/close rules, capability-gated behavior, timeline wait flags).
- **Study notes:** Separate mentally into legacy core, modern KMS/GEM/PRIME, syncobj timeline APIs, and event model; understand ioctl namespace boundaries before reading driver headers.

## `sources/graphics/drm/include/drm/drm_fourcc.h`
- **Purpose:** Canonical pixel format (`DRM_FORMAT_*`) and format-modifier (`DRM_FORMAT_MOD_*`) registry for cross-driver buffer sharing.
- **Important symbols/configuration:**  
  `fourcc_code`, `DRM_FORMAT_BIG_ENDIAN`, massive format enums (RGB/YUV/planar/packed), vendor IDs (`DRM_FORMAT_MOD_VENDOR_*`), modifier constructors (`fourcc_mod_code`), and vendor-specific modifier families (Intel/AMD/NVIDIA/ARM/etc).
- **Dependencies:** Includes `drm.h` for types; conceptually tied to KMS framebuffer APIs in `drm_mode.h`.
- **Integration role:** Interop contract for dma-buf/KMS/GBM/EGL/Vulkan paths; formats plus modifiers must uniquely describe layout for import/export.
- **Risks:** Interop breakage if modifiers alias or are misinterpreted; plane-count/layout changes under modifiers; vendor-specific bitfields easy to misuse; incorrect canonicalization can block sharing.
- **Study notes:** Learn modifier model first (vendor namespace, uniqueness), then deep-dive only relevant vendor blocks; AMD and NVIDIA sections encode substantial layout metadata in packed bits.

## `sources/graphics/drm/include/drm/drm_mode.h`
- **Purpose:** KMS/atomic modesetting UAPI: resources, CRTCs/connectors/planes, properties/blobs, framebuffers, page flips, atomic commits, leases.
- **Important symbols/configuration:**  
  mode flags (`DRM_MODE_FLAG_*`), object types (`DRM_MODE_OBJECT_*`), property flags/types (`DRM_MODE_PROP_*`), FB structs (`drm_mode_fb_cmd2` + modifiers), atomic flags (`DRM_MODE_ATOMIC_*`), page flip flags, blob/lease ioctls structs.
- **Dependencies:** Includes `drm.h`; references `drm_fourcc.h` formats/modifiers semantically.
- **Integration role:** Primary userspace interface for display pipeline control and atomic state programming.
- **Risks:** Two-call “count then fetch” patterns are racy on hotplug; legacy assumptions around mode flags/xrandr compatibility; misuse of atomic flags causes `EINVAL`/visual artifacts; strict per-plane metadata requirements.
- **Study notes:** Build mental model around object/property graph and atomic commit payload (`objs_ptr`, `props_ptr`, `prop_values_ptr`); treat connector probing and property enumeration as retry loops.

## `sources/graphics/drm/include/drm/drm_sarea.h`
- **Purpose:** Legacy SAREA shared-memory definitions (DRI1-era coordination structures).
- **Important symbols/configuration:**  
  `SAREA_MAX` per-arch, `SAREA_MAX_DRAWABLES`, `drm_sarea{_drawable,_frame}` and `drm_sarea` containing `drm_hw_lock` objects.
- **Dependencies:** Includes `drm.h`; tightly coupled to old lock/context/drawable model.
- **Integration role:** Backward-compat interface for very old userspace/driver paths; largely superseded by modern GEM/KMS/sync mechanisms.
- **Risks:** Legacy locking/shared-memory semantics, architecture-specific sizing, and stale assumptions; minimal modern maintenance interest.
- **Study notes:** Useful mainly for historical compatibility analysis and understanding why README warns about UMS/DRI1 de-emphasis.

