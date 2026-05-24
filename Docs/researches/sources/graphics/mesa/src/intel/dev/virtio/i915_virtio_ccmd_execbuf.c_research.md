# Research: sources/graphics/mesa/src/intel/dev/virtio/i915_virtio_ccmd_execbuf.c

Source group: `group-021522-a3d0b6fc47f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/dev/virtio/i915_proto.h`
- Purpose: Defines the guest/host command protocol (`CCMD`) and shared-memory layout for virtio-i915 tunneling.
- Important symbols/configuration: `enum i915_ccmd`, `I915_CCMD(...)`, `struct i915_shmem` with `banned_ctx_mask`, request/response structs for GETPARAM/QUERY/GEM/EXECBUFFER/BUSY/MMAP-mode, `I915_STATIC_ASSERT_SIZE`, `I915_DEFINE_CAST`.
- Dependencies: `vdrm_ccmd_req/rsp`, `vdrm_shmem`, `DEFINE_CAST`, C11 `static_assert`, `alignof`.
- Integration role: ABI contract consumed by `i915_virtio_ccmd.c` and `i915_virtio_ccmd_execbuf.c` when packaging DRM ioctls into virtio commands.
- Risks: ABI drift between guest and host, variable-length payload correctness is caller-dependent, strict padding/alignment constraints can break builds when structs change.
- Study notes: Treat this file as protocol source-of-truth; verify any host-side decoder uses exactly matching struct packing/field order.

### `sources/graphics/mesa/src/intel/dev/virtio/i915_virtio_ccmd.c`
- Purpose: Main ioctl translation/dispatch layer from i915/DRM UAPI calls into virtio/vdrm operations.
- Important symbols/configuration: `intel_virtio_ioctl` dispatcher, `IOC_MASKED` size-agnostic ioctl matching, `i915_virtio_simple_ioctl`, GEM create/create_ext/context handling, busy/wait paths (`vpipe` vs native virtgpu wait), syncobj wrappers, PRIME import/export, reset-stats via `banned_ctx_mask`.
- Dependencies: `intel_virtio_priv.h`, `i915_proto.h`, `vdrm_*` APIs, DRM ioctls and i915 structs, `errno` conventions, atomic helpers.
- Integration role: Central entry point for all virtio-intel userspace ioctl behavior; delegates execbuffer to `i915_virtio_gem_execbuffer2`.
- Risks: Multiple stack VLAs sized from ioctl/ext input, extensive user-pointer copying assumptions, mixed return conventions (`errno` values vs `-1`), unsupported ioctl coverage can cause feature gaps.
- Study notes: Best read top-down from `intel_virtio_ioctl`; map each case to helper and note which are tunneled CCMDs vs direct virtgpu/sync-provider paths.

### `sources/graphics/mesa/src/intel/dev/virtio/i915_virtio_ccmd_execbuf.c`
- Purpose: Implements `DRM_IOCTL_I915_GEM_EXECBUFFER2` tunneling, including buffer/reloc marshaling and fence-to-syncobj translation.
- Important symbols/configuration: `virtio_gem_execbuffer_params`, `i915_virtio_gem_execbuffer2_submit`, allowed exec flags mask, timeline fence extension handling, `vdrm_execbuf` submission params.
- Dependencies: i915 execbuffer UAPI structs, `vdrm_execbuf`, handle translation `vdrm_handle_to_res_id`, shared `banned_ctx_mask`.
- Integration role: Performance-critical submit path called from ioctl dispatcher for command execution.
- Risks: Large stack allocations from `buffer_count`/reloc totals, potential overflow/trust issues on user-provided counts/pointers, possible bug-like error code (`invalid fence flags` returns `ENOMEM`), stack lifetime sensitivity for temporary handle arrays.
- Study notes: Validate assumptions around synchronous `vdrm_execbuf` consumption of passed pointers and audit count/size sanitization boundaries.

### `sources/graphics/mesa/src/intel/dev/virtio/intel_virtio.h`
- Purpose: Public virtio-intel interface exposed to the rest of Mesa.
- Important symbols/configuration: `intel_virtio_init_fd/ref_fd/unref_fd`, `intel_virtio_get_pci_device_info`, `is_intel_virtio_fd`, `intel_virtio_bo_mmap`, `intel_virtio_sync_provider`, `HAVE_INTEL_VIRTIO` stubs.
- Dependencies: `struct intel_device_info`, `struct util_sync_provider`, `MAP_FAILED`.
- Integration role: Compile-time feature gate; provides no-op/failure stubs when virtio-intel support is disabled.
- Risks: Stubbed success/failure behavior can hide missing feature enablement if callers do not check results carefully.
- Study notes: Confirm all call sites are robust both with and without `HAVE_INTEL_VIRTIO`.

### `sources/graphics/mesa/src/intel/dev/virtio/intel_virtio_bo.c`
- Purpose: Minimal BO mmap helper for virtio-intel handles.
- Important symbols/configuration: `intel_virtio_bo_mmap`, `fd_to_intel_virtio_device`, `vdrm_bo_map`.
- Dependencies: private device lookup and vdrm mapping API.
- Integration role: Adapter for mapping buffer objects through virtio backend instead of direct i915 mmap paths.
- Risks: Limited diagnostics and no retry/fallback; mapping failure becomes `MAP_FAILED`.
- Study notes: Behavior is intentionally thin; correctness depends on upstream handle validity and vdrm map semantics.

### `sources/graphics/mesa/src/intel/dev/virtio/intel_virtio_device.c`
- Purpose: Device lifecycle/registry management for FDs bound to virtio-intel state.
- Important symbols/configuration: global `dev_list` + `dev_list_lock`, `fd_to_intel_virtio_device`, `intel_virtio_init_fd`, refcounting (`intel_virtio_ref_fd`/`unref_fd`), `INTEL_VIRTIO_FORCE_VTEST`, PCI info extraction from `caps.u.intel`.
- Dependencies: DRM version query, vdrm connect/close APIs, sync provider (`util_sync_provider_drm` or `vdrm_vpipe_get_sync`), atomics/list/mutex utilities.
- Integration role: Foundation for all ioctl/path redirection; maps process FDs to persistent virtio device objects.
- Risks: `drmGetVersion` null handling is not shown before dereference, linear FD lookup under lock may scale poorly, lifecycle correctness depends on external ref/unref discipline.
- Study notes: Track initialization modes (`vpipe` vs real virtgpu) because many ioctl behaviors branch on `dev->vpipe`.

### `sources/graphics/mesa/src/intel/dev/virtio/intel_virtio_priv.h`
- Purpose: Internal shared header for virtio-intel implementation units.
- Important symbols/configuration: `struct intel_virtio_device` fields (`vdrm`, `sync`, `fd`, `next_blob_id`, `refcnt`, `vpipe`), `virtio_ioctl` tracing macro, prototypes for internal helpers.
- Dependencies: DRM/i915/virtgpu UAPI headers, Mesa util subsystems, `vdrm.h`, `intel_virtio.h`.
- Integration role: Internal contract tying ioctl translation, device management, BO ops, and execbuf code together.
- Risks: Heavy include surface increases coupling; internal mutable struct is shared broadly across C files.
- Study notes: Use this file to understand cross-module ownership and shared state before modifying any virtio-intel path.

