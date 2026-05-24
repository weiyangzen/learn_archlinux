# Research: sources/virtualization-containers/qemu/linux-headers/linux/virtio_config.h

Source group: `group-036481-e35277334070`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/linux-headers/linux/bits.h`
- **Purpose:** Low-level bitmask construction helpers used by other UAPI/kernel headers.
- **Important symbols:** `__GENMASK(h,l)`, `__GENMASK_ULL(h,l)`, `__GENMASK_U128(h,l)` generate inclusive bit ranges.
- **Dependencies:** Relies on `_UL`, `_ULL`, `_BIT128`, `__BITS_PER_LONG`, `__BITS_PER_LONG_LONG` from companion headers (`const.h`, arch/compiler defs).
- **Integration role:** Shared primitive for flag/range macros across many subsystems.
- **Risks/study notes:** Shift bounds must be valid; undefined behavior if `h/l` are out of type width or inverted.

## `sources/virtualization-containers/qemu/linux-headers/linux/const.h`
- **Purpose:** Type-safe constants/macros that work in both C and assembly contexts.
- **Important symbols:** `_AC`, `_AT`, `_UL`, `_ULL`, `_BITUL`, `_BITULL`, `_BIT128`, `__ALIGN_KERNEL*`, `__KERNEL_DIV_ROUND_UP`.
- **Dependencies:** `__ASSEMBLY__` toggles behavior; compiler support for `unsigned __int128`.
- **Integration role:** Foundation header used by many other UAPI headers for width-correct constants.
- **Risks/study notes:** 128-bit constants explicitly not asm-safe; alignment/div-round macros assume sane non-zero divisors/masks.

## `sources/virtualization-containers/qemu/linux-headers/linux/iommufd.h`
- **Purpose:** UAPI for `/dev/iommu`-style iommufd object model (IOAS, HWPT, vIOMMU, faults, invalidation, dirty tracking).
- **Important symbols/config:**  
  - Global ioctl type: `IOMMUFD_TYPE` and `IOMMUFD_CMD_*` command IDs.  
  - Core lifecycle ioctls: `IOMMU_DESTROY`, `IOMMU_IOAS_ALLOC`, `IOMMU_IOAS_MAP/UNMAP/COPY`, `IOMMU_OPTION`.  
  - Advanced features: `IOMMU_HWPT_ALLOC`, `IOMMU_GET_HW_INFO`, dirty tracking ioctls, invalidate ioctls, vIOMMU/vDEVICE/vEVENTQ/HW queue allocation.
- **Dependencies:** `linux/ioctl.h`, `linux/types.h`; tightly coupled with VFIO/iommufd kernel object IDs and architecture-specific IOMMU features.
- **Integration role:** Modern DMA address-space and nested-IOMMU control path used by VMMs/device assignment stacks.
- **Risks/study notes:**  
  - Strict struct extensibility contract (`size` first, unknown tail must be zero).  
  - Many `__reserved` fields must be zero.  
  - Frequent capability/feature probing needed (`EOPNOTSUPP`, `EMSGSIZE`, type enums).  
  - Complex arch-specific data layouts (Intel VT-d, ARM SMMUv3, Tegra CMDQV) demand spec-aligned userspace.

## `sources/virtualization-containers/qemu/linux-headers/linux/kvm.h`
- **Purpose:** Main KVM userspace ABI (`/dev/kvm`, VM fd, vCPU fd ioctls, structs, caps, exits).
- **Important symbols/config:**  
  - `KVM_API_VERSION`, memory region structs (`kvm_userspace_memory_region{,2}`), `KVM_MEM_*` flags.  
  - `struct kvm_run` + `KVM_EXIT_*` reasons (core vCPU run loop contract).  
  - Massive capability namespace `KVM_CAP_*`.  
  - IOCTL families for system/vm/vcpu/device (`KVM_CREATE_VM`, `KVM_RUN`, `KVM_SET_USER_MEMORY_REGION*`, etc.).
- **Dependencies:** `linux/const.h`, `linux/types.h`, `linux/ioctl.h`, `asm/kvm.h` (arch-specific struct fragments and ioctls).
- **Integration role:** Central ABI QEMU/VMMs bind to for CPU execution, MMIO exits, interrupts, migration, memory attributes.
- **Risks/study notes:**  
  - ABI stability is strict; many fields are arch/feature-gated.  
  - Must gate behavior via `KVM_CHECK_EXTENSION`.  
  - `kvm_run` union interpretation depends on `exit_reason`; mismatch causes logic bugs.  
  - Multiple generations of APIs coexist (`*_2`, deprecated caps/ioctls).

## `sources/virtualization-containers/qemu/linux-headers/linux/kvm_para.h`
- **Purpose:** Thin include bridge to standard and arch paravirt KVM headers.
- **Important symbols:** None defined locally; imports from `standard-headers/linux/kvm_para.h` and `asm/kvm_para.h`.
- **Dependencies:** Generated/packaged standard headers plus arch-specific asm header.
- **Integration role:** Keeps QEMU-side header tree aligned with kernel paravirt definitions.
- **Risks/study notes:** Actual ABI details live in included files; this wrapper’s correctness depends on include path consistency.

## `sources/virtualization-containers/qemu/linux-headers/linux/memfd.h`
- **Purpose:** UAPI constants for `memfd_create(2)` and hugepage-size encoding.
- **Important symbols:** `MFD_CLOEXEC`, `MFD_ALLOW_SEALING`, `MFD_HUGETLB`, `MFD_NOEXEC_SEAL`, `MFD_EXEC`, `MFD_HUGE_*`.
- **Dependencies:** `asm-generic/hugetlb_encode.h` for hugepage bit encodings.
- **Integration role:** Used by VMM memory backend setup (including guest memfd workflows).
- **Risks/study notes:** Hugepage flags express desired size, but runtime support is system-dependent.

## `sources/virtualization-containers/qemu/linux-headers/linux/mman.h`
- **Purpose:** Memory-management UAPI constants/types used around `mmap/mremap` plus cache stat structs.
- **Important symbols:** `MREMAP_*`, overcommit constants, `MAP_*`, `MAP_HUGE_*`, `struct cachestat_range`, `struct cachestat`.
- **Dependencies:** `asm/mman.h`, `asm-generic/hugetlb_encode.h`, `linux/types.h`.
- **Integration role:** Generic mapping flag definitions referenced by userspace memory managers/VMMs.
- **Risks/study notes:** Some flags are architecture/kernel-version dependent; hugetlb encodings still require kernel/system support.

## `sources/virtualization-containers/qemu/linux-headers/linux/mshv.h`
- **Purpose:** Userspace ABI for Microsoft Hypervisor device nodes (`/dev/mshv*`) and derived fds.
- **Important symbols/config:**  
  - Partition lifecycle: `MSHV_CREATE_PARTITION`, `MSHV_INITIALIZE_PARTITION`, `MSHV_CREATE_VP`.  
  - Memory/irq/eventfd mapping structs (`mshv_user_mem_region`, `mshv_user_irqfd`, `mshv_user_ioeventfd`).  
  - VP runtime/state ioctls (`MSHV_RUN_VP`, `MSHV_GET/SET_VP_STATE`).  
  - Additional VTL/VMBus/hvcall interfaces.
- **Dependencies:** `linux/types.h`; semantics likely tied to Hyper-V hypercall/message formats.
- **Integration role:** Alternative hypervisor backend ABI alongside KVM for compatible VMM implementations.
- **Risks/study notes:** Many MBZ/reserved fields and flag masks; cross-arch conditionals (`__x86_64__`) affect struct layouts.

## `sources/virtualization-containers/qemu/linux-headers/linux/nvme_ioctl.h`
- **Purpose:** NVMe passthrough/user I/O ioctl ABI.
- **Important symbols:** `nvme_user_io`, `nvme_passthru_cmd`, `nvme_passthru_cmd64`, `nvme_uring_cmd`, `NVME_IOCTL_*`, `NVME_URING_CMD_*`.
- **Dependencies:** `linux/types.h`; command field semantics depend on NVMe spec/controller behavior.
- **Integration role:** Enables direct admin/io command submission from userspace (including async io_uring path).
- **Risks/study notes:** Correct command dword packing and buffer lengths are critical; mismatch can fail commands or corrupt transfers.

## `sources/virtualization-containers/qemu/linux-headers/linux/psci.h`
- **Purpose:** Shared ARM PSCI function IDs, state encodings, feature bits, return codes.
- **Important symbols:** `PSCI_0_2_FN*`, `PSCI_1_0/1_1/1_3_*`, power-state field masks/shifts, `PSCI_RET_*`, version macros.
- **Dependencies:** Uses `BIT()` macro from surrounding include ecosystem.
- **Integration role:** Used by ARM kernels/KVM/userspace for standardized firmware power-management calls.
- **Risks/study notes:** 32-bit vs 64-bit function IDs must match calling convention; misuse of power-state bitfields leads to rejected PSCI calls.

## `sources/virtualization-containers/qemu/linux-headers/linux/psp-sev.h`
- **Purpose:** Userspace management ABI for AMD SEV/SNP platform firmware commands.
- **Important symbols/config:**  
  - Command enum (`SEV_PLATFORM_STATUS`, `SEV_GET_ID2`, `SNP_*`, etc.).  
  - Firmware return codes `sev_ret_code`.  
  - Command payload structs (`sev_user_data_status`, cert import/export, SNP status/config, VLEK load).  
  - Dispatch ioctl `SEV_ISSUE_CMD`.
- **Dependencies:** `linux/types.h`; firmware ABI/spec-driven binary layouts.
- **Integration role:** Host/VMM control plane for platform provisioning/status, cert flows, SNP platform config.
- **Risks/study notes:** Packed structs and in/out buffer lengths are strict; firmware-specific errors are numerous and need explicit handling paths.

## `sources/virtualization-containers/qemu/linux-headers/linux/stddef.h`
- **Purpose:** Kernel-specific portability helpers for inline, struct grouping, flexible arrays, counted-by annotations.
- **Important symbols:** `__always_inline`, `__struct_group`, `__DECLARE_FLEX_ARRAY`, `__counted_by*`, `__kernel_nonstring`.
- **Dependencies:** C vs C++ compilation mode changes behavior.
- **Integration role:** Shared macro infrastructure for safe UAPI/internal struct definitions.
- **Risks/study notes:** C++ differences (e.g., zero-sized struct semantics) are explicitly handled; macro misuse can affect layout guarantees.

## `sources/virtualization-containers/qemu/linux-headers/linux/userfaultfd.h`
- **Purpose:** Complete userfaultfd UAPI: API negotiation, events, and memory fault-resolution ioctls.
- **Important symbols/config:**  
  - API constants `UFFD_API`, `UFFD_API_FEATURES`, ioctl bitmaps.  
  - Primary ioctls `UFFDIO_API`, `REGISTER`, `COPY`, `ZEROPAGE`, `WRITEPROTECT`, `CONTINUE`, `MOVE`, `POISON`.  
  - Event struct `uffd_msg` + `UFFD_EVENT_*`/pagefault flags.  
  - Mode/feature flags (missing/minor/wp/sigbus/thread-id/etc.).
- **Dependencies:** `linux/types.h`; ioctl macros from broader kernel headers.
- **Integration role:** Live migration/postcopy/checkpoint systems and userspace paging engines.
- **Risks/study notes:**  
  - ABI uses explicit feature negotiation; unsupported mode/feature combinations fail.  
  - Several structs require write-back fields at end for copy_from_user compatibility.  
  - Wake semantics (`DONTWAKE`) and WP/minor behavior are subtle and easy to misuse.

## `sources/virtualization-containers/qemu/linux-headers/linux/vduse.h`
- **Purpose:** UAPI for VDUSE (userspace vDPA device emulation) control and per-device operations.
- **Important symbols/config:**  
  - Control ioctls: API version, `VDUSE_CREATE_DEV`, `VDUSE_DESTROY_DEV`.  
  - Device ioctls for IOTLB mappings, feature/config updates, virtqueue setup/info/eventfds/IRQs.  
  - Request/response message structs for `read()/write()` control channel (`vduse_dev_request/response`).
- **Dependencies:** `linux/types.h`; virtio concepts (features, virtqueues, status model).
- **Integration role:** Lets userspace implement virtio datapath logic while kernel brokers vDPA/device interfaces.
- **Risks/study notes:** Requires careful ordering (vq setup before attach), robust event handling, and correct IOVA memory registration lifecycle.

## `sources/virtualization-containers/qemu/linux-headers/linux/vfio.h`
- **Purpose:** Core VFIO userspace ABI for secure device assignment, IOMMU mapping, IRQ routing, migration, and advanced device features.
- **Important symbols/config:**  
  - Base control: `VFIO_GET_API_VERSION`, `VFIO_CHECK_EXTENSION`, group/container/device ioctls.  
  - Device info/region/IRQ query + capability chains (`vfio_info_cap_header`, region caps).  
  - DMA map/unmap + dirty tracking (`VFIO_IOMMU_MAP_DMA`, `UNMAP_DMA`, `VFIO_IOMMU_DIRTY_PAGES`).  
  - PCI hot reset, gfx plane, ioeventfd.  
  - New cdev+iommufd path: bind/attach/detach ioctls.  
  - Migration FSM and feature framework (`VFIO_DEVICE_FEATURE_*`).
- **Dependencies:** `linux/types.h`, `linux/ioctl.h`, `linux/stddef.h`; interacts heavily with iommufd and bus-specific VFIO drivers.
- **Integration role:** Primary passthrough interface used by QEMU and related VMMs.
- **Risks/study notes:**  
  - `argsz`/flags extensibility contract is mandatory everywhere.  
  - Legacy group/container and cdev/iommufd models coexist; mixed semantics can be error-prone.  
  - Migration and dirty logging APIs are stateful and failure recovery sensitive.

## `sources/virtualization-containers/qemu/linux-headers/linux/vfio_ccw.h`
- **Purpose:** vfio-ccw (s390 channel I/O) region payload structures.
- **Important symbols:** `ccw_io_region`, `ccw_cmd_region` (+ async command flags), `ccw_schib_region`, `ccw_crw_region`.
- **Dependencies:** `linux/types.h`.
- **Integration role:** Defines region data layouts exchanged by userspace managing vfio-ccw devices.
- **Risks/study notes:** Packed fixed-size binary areas mirror hardware blocks; exact sizing/alignment is critical.

## `sources/virtualization-containers/qemu/linux-headers/linux/vfio_zdev.h`
- **Purpose:** VFIO capability payloads for s390 zPCI devices.
- **Important symbols:** Capability structs for base function, group, utility string, and function path (`vfio_device_info_cap_zpci_*`).
- **Dependencies:** `linux/types.h`, `linux/vfio.h` capability header.
- **Integration role:** Supplements `VFIO_DEVICE_GET_INFO` capability chain with zPCI-specific metadata.
- **Risks/study notes:** Versioned struct growth (“End of version N” comments) means userspace must gate fields by `argsz/cap version`.

## `sources/virtualization-containers/qemu/linux-headers/linux/vhost.h`
- **Purpose:** Userspace ABI for in-kernel vhost accelerators (net/scsi/vsock/vdpa and common virtqueue controls).
- **Important symbols/config:**  
  - Ownership/setup: `VHOST_SET_OWNER`, mem table/logging ioctls.  
  - Virtqueue configuration: `SET_VRING_*`, kick/call/err eventfds, worker management.  
  - Backend-specific ioctls: `VHOST_NET_SET_BACKEND`, SCSI/VSOCK, extensive vDPA ioctl set.  
  - Feature negotiation: `VHOST_GET/SET_FEATURES`, array variants.
- **Dependencies:** `linux/vhost_types.h`, `linux/types.h`, `linux/ioctl.h`.
- **Integration role:** High-performance dataplane interface used by hypervisors to offload virtio queue handling to kernel/backend drivers.
- **Risks/study notes:** Strict ownership/order requirements; incorrect vring/address/eventfd setup leads to silent data-path failures.

## `sources/virtualization-containers/qemu/linux-headers/linux/vhost_types.h`
- **Purpose:** Include shim to standardized vhost type definitions.
- **Important symbols:** None local; all definitions come from `standard-headers/linux/vhost_types.h`.
- **Dependencies:** Standard-headers include path availability.
- **Integration role:** Keeps local header tree synced with canonical vhost struct definitions.
- **Risks/study notes:** ABI details are external to this wrapper; track upstream `standard-headers` updates.

## `sources/virtualization-containers/qemu/linux-headers/linux/virtio_config.h`
- **Purpose:** Include shim for standardized virtio config ABI.
- **Important symbols:** Delegated to `standard-headers/linux/virtio_config.h`.
- **Dependencies:** Standard headers package.
- **Integration role:** Re-exports canonical virtio config definitions into this tree.
- **Risks/study notes:** No local logic; correctness depends on synced generated header content.

## `sources/virtualization-containers/qemu/linux-headers/linux/virtio_ring.h`
- **Purpose:** Include shim for standardized virtio ring layout/flags.
- **Important symbols:** Delegated to `standard-headers/linux/virtio_ring.h`.
- **Dependencies:** Standard headers package.
- **Integration role:** Provides canonical virtqueue ring ABI definitions to consumers.
- **Risks/study notes:** Any ABI investigation must inspect the referenced standard header, not this wrapper.

