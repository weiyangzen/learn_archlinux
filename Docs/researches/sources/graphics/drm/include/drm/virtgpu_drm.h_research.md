# Research: sources/graphics/drm/include/drm/virtgpu_drm.h

Source group: `group-020523-ea66d6be1126`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/drm/include/drm/vc4_drm.h`
- **Purpose:** VC4 (Broadcom/Raspberry Pi-era) DRM UAPI header defining userspace-kernel ABI for command submission, BO lifecycle, tiling, hang-state capture, memory advice, and perf counters.
- **Important symbols/config:**  
  `DRM_VC4_*` ioctl numbers + `DRM_IOCTL_VC4_*` macros; core submit struct `drm_vc4_submit_cl`; wait structs (`drm_vc4_wait_seqno`, `drm_vc4_wait_bo`); BO/shader BO creation/mmap; capability params (`DRM_VC4_PARAM_*`); tiling (`drm_vc4_get_tiling`, `drm_vc4_set_tiling`); MADVISE states (`VC4_MADV_*`); perfmon API and counter enum (`VC4_PERFCNT_*`).
- **Dependencies:** `drm.h` types/macros (`DRM_IOWR`, `__u*`, `DRM_COMMAND_BASE`), plus C/C++ extern guard.
- **Integration role:** Primary userspace contract for Mesa/driver stacks submitting VC4 CL workloads. Notable design point: command/state passed from plain memory for kernel copy+validation because VC4 lacks an MMU.
- **Risks:** ABI is fixed-width and pointer-by-`__u64`; misuse of reserved/pad fields or flags can break compatibility. Shader BO immutability is security-critical. Perfmon reads are explicitly unsynchronized; caller must fence/wait first.
- **Study notes:** Focus first on `drm_vc4_submit_cl` layout and flag semantics (`VC4_SUBMIT_CL_*`), then map each optional feature via `GET_PARAM` (`MADVISE`, `PERFMON`, fixed RCL order) before using related ioctls.

### FILE: `sources/graphics/drm/include/drm/via_drm.h`
- **Purpose:** Legacy VIA/S3 DRM UAPI for memory allocation, AGP/FB/map init, command buffers, IRQ wait, DMA blit, and shared SAREA state.
- **Important symbols/config:**  
  `DRM_VIA_*` ioctl IDs and `DRM_IOCTL_VIA_*`; upload/dirty flags (`VIA_UPLOAD_*`); memory classes (`VIA_MEM_*`); init/dma/futex op enums inside `drm_via_init_t`, `drm_via_dma_init_t`, `drm_via_futex_t`; shared `drm_via_sarea_t`; IRQ wait types (`via_irq_seq_type_t`, `drm_via_irqwait_t`); blit structs.
- **Dependencies:** `drm.h`, and importantly `via_drmclient.h` (shared client-side definitions). ABI coupling warning with Xserver is explicit.
- **Integration role:** Bridge between old Xorg DRI/XvMC userspace and VIA kernel driver; SAREA and constants must match userspace exactly.
- **Risks:** Strong cross-project ABI lockstep (header warns Xserver must match). Uses `unsigned long` in multiple structs, creating 32/64-bit sensitivity in old interfaces. `NOT_USED` placeholders and legacy paths increase maintenance ambiguity.
- **Study notes:** Treat as historical/compat UAPI: verify matching userspace headers first, then trace `drm_via_sarea_t` and IRQ/blit paths, since these are common breakpoints in mixed old/new environments.

### FILE: `sources/graphics/drm/include/drm/virtgpu_drm.h`
- **Purpose:** virtio-gpu/virtgpu UAPI for virtual GPU command submission, resource management, host transfers, capability querying, blob resources, and context initialization.
- **Important symbols/config:**  
  Ioctls `DRM_VIRTGPU_*` + `DRM_IOCTL_VIRTGPU_*`; exec flags (`VIRTGPU_EXECBUF_*`) and syncobj descriptors; feature params (`VIRTGPU_PARAM_*`); classic resource create/info + transfer structs; capset IDs (`VIRTGPU_DRM_CAPSET_*`); blob create (`drm_virtgpu_resource_create_blob` with `VIRTGPU_BLOB_MEM_*` / `VIRTGPU_BLOB_FLAG_*`); context params (`VIRTGPU_CONTEXT_PARAM_*`).
- **Dependencies:** `drm.h`; strict ABI note in-file: no raw pointers, use `__u64`, preserve alignment/backward compatibility.
- **Integration role:** Central UAPI for virgl/venus/gfxstream-style virtualization stacks: userspace probes capabilities, initializes context/rings, submits command buffers with fences/syncobjs, and manages host-visible resources.
- **Risks:** Capability negotiation is mandatory (features are optional). Blob memory/flag combinations are constrained; invalid combos fail. Fence FD and syncobj directionality (in/out) is easy to misuse. `WAIT_NOWAIT` changes blocking behavior and must be handled explicitly.
- **Study notes:** Learn in order: `GETPARAM`/`GET_CAPS` negotiation, `CONTEXT_INIT`, `EXECBUFFER` sync model, then blob resource lifecycle.

### FILE: `sources/graphics/drm/include/drm/vmwgfx_drm.h`
- **Purpose:** VMware SVGA/vmwgfx DRM UAPI covering contexts, surfaces, execbuf/fencing, DMA buffers, overlays/streams, present/readback, layout update, shaders, guest-backed surfaces, CPU sync, and extended contexts.
- **Important symbols/config:**  
  Large ioctl index set `DRM_VMW_*`; device param queries `DRM_VMW_PARAM_*`; execbuf version/flags (`DRM_VMW_EXECBUF_VERSION`, import/export fence FD flags); fence APIs (`*_WAIT`, `*_SIGNALED`, `*_EVENT`); surface create/ref unions; GB surface create/ref structs; sync CPU enums (`drm_vmw_synccpu_*`); event code `DRM_VMW_EVENT_FENCE_SIGNALED`; handle-close overlay with unref-dmabuf layout compatibility.
- **Dependencies:** `drm.h` and `drm_event`/vblank-related base structures through DRM core; C/C++ ABI guards.
- **Integration role:** Full virtualization graphics control plane for userspace drivers (Mesa vmwgfx path), from command submission and synchronization to presentation and resource lifetime management.
- **Risks:** High ABI complexity with many unions/in-out structs and versioned behavior. Multiple features are gated by queried params (3D, streams, DX, etc.). Fence wait restart semantics (`cookie_valid`/`kernel_cookie`) are subtle. Ioctl aliasing (`HANDLE_CLOSE` over `UNREF_DMABUF`) requires exact struct layout handling.
- **Study notes:** Build a feature matrix from `GET_PARAM` first, then trace the main execution path: `EXECBUF` -> fence handling -> surface/buffer refs -> present/readback; keep a separate map for legacy vs GB surface flows.

