# Research: sources/graphics/mesa/include/drm-uapi/drm_fourcc.h

Source group: `group-020658-21b98c153b0a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/include/drm-uapi/README`
- **Purpose:** Defines policy for updating Mesa’s vendored DRM UAPI headers from upstream kernel sources.
- **Important symbols/configuration:** Requires updates only after landing in `drm-next`; recommends generating headers from a **merge commit**; uses `make headers_install INSTALL_HDR_PATH=...`.
- **Dependencies:** Upstream DRM kernel repo (`gitlab.freedesktop.org/drm/kernel`) or tagged Linux releases.
- **Integration role:** Acts as provenance/process guardrail so Mesa userspace ABI matches kernel UAPI.
- **Risks:** Pulling headers from the wrong branch/commit can create ABI drift; missing commit provenance in Mesa commit messages reduces traceability.
- **Study notes:** Keep the exact upstream commit hash/merge metadata in update commits (`git log -1 --pretty=short --no-decorate`).

### FILE: `sources/graphics/mesa/include/drm-uapi/amdgpu_drm.h`
- **Purpose:** Full AMDGPU userspace/kernel UAPI contract (ioctl IDs, flags, structs, query schemas).
- **Important symbols/configuration:** `DRM_AMDGPU_*` ioctl IDs/macros; GEM domains and `AMDGPU_GEM_CREATE_*` flags; context ops/priorities; VM/VA map flags; CS chunk IDs and IB flags; `AMDGPU_INFO_*` query families; tiling and format bitfield helpers.
- **Dependencies:** Includes `drm.h`; relies on DRM core concepts (GEM handles, syncobj/timeline sync, ioctl encoding).
- **Integration role:** Primary API surface used by Mesa AMD drivers for memory management, submission, synchronization, and capability discovery.
- **Risks:** Strict ABI layout requirements (in/out unions, padding, bitfields); invalid flag combinations can fail silently or be rejected; `USERPTR` explicitly documented as unreliable; architecture-specific tiling/MTYPE misuse can cause correctness/perf issues.
- **Study notes:** Map each ioctl to its in/out struct first, then track lifecycle flows: BO create/map/VA bind -> CS submit -> fence/wait -> info queries. Pay extra attention to newer `USERQ` paths and timeline sync fields.

### FILE: `sources/graphics/mesa/include/drm-uapi/asahi_drm.h`
- **Purpose:** Asahi GPU UAPI definition for VM, GEM, queueing, submission, and command payload formats.
- **Important symbols/configuration:** `enum drm_asahi_ioctl_id` + `DRM_IOCTL_ASAHI_*`; extensibility rules (MBZ padding, size/stride-based forward compatibility); `drm_asahi_params_global`; VM/GEM bind APIs; queue priority model; `drm_asahi_submit` with `drm_asahi_cmd_header`, render/compute command structs, barriers, attachments, timestamps.
- **Dependencies:** Includes `drm.h` for ioctl/type machinery.
- **Integration role:** Stable userspace-facing ABI for Asahi Mesa driver to marshal firmware-facing rendering/compute state.
- **Risks:** Non-zero MBZ/padding fields are rejected; incorrect `size`/`stride` breaks extensibility path; barrier indices and command counts must obey strict rules; VM kernel-reserved VA window constraints are mandatory.
- **Study notes:** Understand expected call order: `GET_PARAMS` -> `VM_CREATE` -> `GEM_CREATE/BIND` -> `QUEUE_CREATE` -> `SUBMIT`. Treat command buffer as strict binary protocol (header + payload stream).

### FILE: `sources/graphics/mesa/include/drm-uapi/d3dkmthk.h`
- **Purpose:** Linux-exposed WDDM/Dxgkrnl UAPI mirror (`D3DKMT*`) for Windows graphics compatibility paths.
- **Important symbols/configuration:** Core handle/status types (`d3dkmthandle`, `ntstatus`, `winluid`); extensive device/context/allocation/sync/GPUVA structs; large ioctl surface `LX_DX*` (`_IOWR(0x47, ...)`).
- **Dependencies:** Linux ioctl/type headers; many `#ifdef __KERNEL__` pointer-shape variants; packed sections for clock calibration structs.
- **Integration role:** Provides ABI bridge used by dxgkrnl-style stacks (not native DRM render UAPI), included for broad compatibility in graphics userspace ecosystems.
- **Risks:** High ABI fragility from bitfields, unions, pointer-size dual forms, and packed structs; sequencing is stateful and easy to misuse; many fixed-size arrays/count fields can overflow caller assumptions.
- **Study notes:** Treat as protocol mirror, not idiomatic DRM API. Study lifecycles by operation families: adapter/device/context creation, allocation+VA map, submit, sync objects, residency/memory budget queries.

### FILE: `sources/graphics/mesa/include/drm-uapi/dma-buf.h`
- **Purpose:** UAPI for cross-device buffer sharing and synchronization around CPU and GPU access.
- **Important symbols/configuration:** `struct dma_buf_sync` with `DMA_BUF_SYNC_START/END` + read/write flags; sync-file bridge ioctls (`DMA_BUF_IOCTL_EXPORT_SYNC_FILE`, `DMA_BUF_IOCTL_IMPORT_SYNC_FILE`); `DMA_BUF_SET_NAME*` variants.
- **Dependencies:** Linux types/ioctl macros with BSD fallback typedefs.
- **Integration role:** Common interop layer used by DRM, Vulkan/EGL/GBM/media stacks for explicit/implicit sync bridging on shared buffers.
- **Risks:** `DMA_BUF_IOCTL_SYNC` only handles cache coherency (not ownership exclusion); export/submit/import sequence is non-atomic and race-prone if userspace does not serialize; Android historical 32/64 ioctl-number quirk noted.
- **Study notes:** Always bracket CPU mmap access with START/END using consistent RW flags; use exported sync_file snapshots when integrating explicit-sync pipelines.

### FILE: `sources/graphics/mesa/include/drm-uapi/drm.h`
- **Purpose:** Core DRM userspace API header: base types, generic ioctls, capabilities, GEM/PRIME, syncobj, KMS/modeset, events.
- **Important symbols/configuration:** `DRM_IOCTL_*` namespace and command ranges; `DRM_COMMAND_BASE` for driver-private ioctls; `DRM_CAP_*` and `DRM_CLIENT_CAP_*`; GEM/PRIME handle conversion and lifetime rules; syncobj and timeline wait/query APIs; event structs.
- **Dependencies:** Platform-specific type/ioctl headers and included `drm_mode.h`.
- **Integration role:** Foundation header consumed by all driver-specific UAPIs (`amdgpu_drm.h`, `asahi_drm.h`, etc.) and userspace stacks.
- **Risks:** Legacy and modern APIs coexist (easy to mix wrong paradigms); GEM handle lifetime pitfalls (duplicate handle cases); capability/version assumptions can break portability.
- **Study notes:** Separate study into layers: legacy (AGP/DMA/context lock), GEM/PRIME sharing, modern KMS atomic, syncobj/timeline sync.

### FILE: `sources/graphics/mesa/include/drm-uapi/drm_fourcc.h`
- **Purpose:** Authoritative registry for pixel formats (FourCC) and format modifiers.
- **Important symbols/configuration:** `fourcc_code(...)`, `DRM_FORMAT_*` enums, modifier vendor namespace (`DRM_FORMAT_MOD_VENDOR_*`), modifier composition helpers (`fourcc_mod_code`, vendor checks), large vendor-specific modifier sets (Intel/AMD/ARM/NVIDIA/etc.).
- **Dependencies:** Includes `drm.h` for base integer types.
- **Integration role:** Central negotiation contract for buffer layout interoperability across KMS, GBM, EGL, Vulkan, and drivers.
- **Risks:** Interop breaks if format+modifier pairs are misinterpreted; alias/canonicalization pitfalls (e.g., legacy `MOD_NONE` vs `MOD_LINEAR`, vendor canonical forms); incorrect plane/layout assumptions can corrupt rendering.
- **Study notes:** Always reason in `(fourcc, modifier)` pairs, not fourcc alone. Use helper macros to parse complex modifier bitfields (notably AMD/NVIDIA/ARM families).

