# Research: sources/virtualization-containers/qemu/include/system/block-backend-global-state.h

Source group: `group-036462-8a223b09dac3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/system/accel-blocker.h`
- Purpose: Declares an accelerator ioctl blocking/inhibit API to stop new accel ioctls and wait for in-flight ones.
- Important symbols/configuration: `accel_ioctl_begin/end`, `accel_cpu_ioctl_begin/end(CPUState*)`, `accel_ioctl_inhibit_begin/end`, `accel_blocker_init`.
- Dependencies: `system/cpus.h` for `CPUState`.
- Integration role: Synchronization primitive for accel paths needing critical sections without releasing BQL (explicitly contrasted with `pause/resume_all_vcpus()`).
- Risks: Deadlock/starvation if `*_begin`/`*_end` pairing or inhibit begin/end pairing is broken; CPU kick/wait behavior is timing-sensitive.
- Study notes: Trace callsites around long-running ioctls and migration/reset flows to confirm proper begin/end discipline.

### `sources/virtualization-containers/qemu/include/system/accel-irq.h`
- Purpose: Unified accelerated irqchip helper API across KVM and MSHV.
- Important symbols/configuration: inline selectors `accel_msi_via_irqfd_enabled()`, `accel_irqchip_is_split()`, route/irqfd APIs like `accel_irqchip_add_msi_route`, `accel_irqchip_add_irqfd_notifier_gsi`.
- Dependencies: `hw/pci/msi.h`, `system/kvm.h`, `system/mshv.h`.
- Integration role: Abstracts accelerator-specific IRQ route management for device code.
- Risks: Inline policy mixes KVM/MSHV behavior; backend capability mismatches can cause silent feature gaps.
- Study notes: Compare implementations to ensure consistent semantics for route commit/release and irqfd notifier lifecycle.

### `sources/virtualization-containers/qemu/include/system/address-spaces.h`
- Purpose: Internal bridge header for core memory/exec/vl components.
- Important symbols/configuration: `get_system_memory()`, `get_system_io()`, globals `address_space_memory`, `address_space_io`.
- Dependencies: `MemoryRegion`, `AddressSpace` types (from broader memory subsystem).
- Integration role: Exposes root memory and I/O address spaces for legacy/internal consumers.
- Risks: Comment warns interface is temporary; overuse can entrench non-bus-aware code.
- Study notes: Audit new users; prefer proper bus interfaces when possible.

### `sources/virtualization-containers/qemu/include/system/balloon.h`
- Purpose: Balloon device callback registration interface.
- Important symbols/configuration: callback typedefs `QEMUBalloonEvent`, `QEMUBalloonStatus`; APIs `qemu_add_balloon_handler`, `qemu_remove_balloon_handler`.
- Dependencies: `system/ram_addr.h`, `qapi/qapi-types-machine.h` (`BalloonInfo`).
- Integration role: Lets a backend/device register target-change and status reporting hooks.
- Risks: Handler lifecycle correctness (`opaque` ownership) and unregister timing during hot-unplug/shutdown.
- Study notes: Inspect implementation for singleton vs multi-handler behavior and thread/BQL assumptions.

### `sources/virtualization-containers/qemu/include/system/block-backend-common.h`
- Purpose: Shared public pieces for block backend APIs, especially device callback contract.
- Important symbols/configuration: `BlockDevOps` callbacks (media change/eject/lock/drain/tray/resize), `BlockBackendPublic` with `ThrottleGroupMember`.
- Dependencies: `qemu/iov.h`, `block/throttle-groups.h`, and currently `block/block.h` (explicit TODO about over-inclusion).
- Integration role: Common type layer used by both GS and I/O block backend headers.
- Risks: Callback threading domains differ (GS under BQL vs I/O thread-safe); misuse can race.
- Study notes: Follow callback docs carefully; map each callback to its locking/execution context.

### `sources/virtualization-containers/qemu/include/system/block-backend-global-state.h`
- Purpose: BlockBackend GS API declarations (BQL-oriented management/control plane).
- Important symbols/configuration: creation/open (`blk_new*`, `blk_*open`), refcount (`blk_ref/unref`), graph ops (`blk_insert_bs`, `blk_set_perm`), device attach, drain, throttling, vmstate, notifiers, root-state helpers.
- Dependencies: `block-backend-common.h`; many block graph types/macros (`GRAPH_RDLOCK`, `GRAPH_UNLOCKED`, coroutine wrappers).
- Integration role: Main orchestration API for configuring block backends and block graph relationships.
- Risks: API surface is large with mixed lock annotations; incorrect lock/coroutine context can corrupt graph state.
- Study notes: Classify functions by annotation (GS vs graph lock vs coroutine wrapper) before modifying callsites.

### `sources/virtualization-containers/qemu/include/system/block-backend-io.h`
- Purpose: Thread-safe BlockBackend data-path and mixed I/O-or-GS API declarations.
- Important symbols/configuration: async AIO ops (`blk_aio_*`), coroutine/native wrappers (`blk_co_*`, `co_wrapper_mixed`), request accounting (`blk_inc_in_flight`), media/tray helpers, alignment/limits queries, ioctl/flush/truncate/zone ops.
- Dependencies: `block-backend-common.h`, `block/accounting.h`.
- Integration role: Core block I/O interface consumed by device models and subsystem code.
- Risks: Very easy context misuse (coroutine-only vs wrapper); partial reads/writes and zone APIs need careful error handling.
- Study notes: Build a cheat-sheet of sync vs coroutine entrypoints and required lock/thread context.

### `sources/virtualization-containers/qemu/include/system/block-backend.h`
- Purpose: Umbrella include for block backend APIs.
- Important symbols/configuration: Includes only `block-backend-global-state.h` and `block-backend-io.h`; explicit “do not add”.
- Dependencies: Transitive from included headers.
- Integration role: Stable include point for users needing both GS and I/O APIs.
- Risks: Adding symbols here would blur layering; comment forbids it.
- Study notes: Keep new declarations in the proper split headers.

### `sources/virtualization-containers/qemu/include/system/block-ram-registrar.h`
- Purpose: Tracks registration of RAMBlocks with a `BlockBackend` for registered-buffer I/O.
- Important symbols/configuration: `BlockRAMRegistrar { blk, notifier, ok }`, init/destroy APIs, inline `blk_ram_registrar_ok`.
- Dependencies: `system/ramlist.h`; uses `BlockBackend`, `RAMBlockNotifier`.
- Integration role: Supports `BDRV_REQ_REGISTERED_BUF` workflows, including hotplugged memory.
- Risks: Registration failures degrade to `ok=false`; consumers must check before issuing registered-buffer requests.
- Study notes: Verify notifier hooks cover hotplug/unplug and cleanup paths reliably.

### `sources/virtualization-containers/qemu/include/system/blockdev.h`
- Purpose: Legacy host block device/drive model API (GS).
- Important symbols/configuration: `BlockInterfaceType`, `DriveInfo`, drive creation/query APIs (`drive_add`, `drive_new`, `drive_get*`), legacy `dinfo` bindings, auto-delete helpers.
- Dependencies: `block/block.h`, `qemu/queue.h`.
- Integration role: Connects CLI/options-era drive definitions to BlockBackend/device wiring.
- Risks: Legacy interfaces can conflict with modern block graph management; orphaned drive handling is subtle.
- Study notes: Distinguish legacy `DriveInfo` consumers from newer QAPI/blockdev flows.

### `sources/virtualization-containers/qemu/include/system/confidential-guest-support.h`
- Purpose: QOM base abstraction for confidential guest technologies (SEV/SEV-ES/SEV-SNP etc.).
- Important symbols/configuration: `ConfidentialGuestSupport` object (`require_guest_memfd`, `ready`), enums for platform/memory/page/policy types, class callbacks (`kvm_init/reset`, `check_support`, `set_guest_state`, `set_guest_policy`, `get_mem_map_entry`, `can_rebuild_guest_state`), inline wrappers.
- Dependencies: `qom/object.h`, `exec/hwaddr.h`.
- Integration role: Common contract between machine/arch init code and concrete confidential guest implementations.
- Risks: `ready` is a late sanity gate; failing to set it can abort init; policy/state formats are platform-specific and easy to misapply.
- Study notes: Trace per-platform class implementations and where `ready` is asserted/set.

### `sources/virtualization-containers/qemu/include/system/cpu-throttle.h`
- Purpose: API for vCPU throttling and dirty-sync timer coupling.
- Important symbols/configuration: `cpu_throttle_set(1..99)`, `cpu_throttle_stop`, `cpu_throttle_active`, `cpu_throttle_get_percentage`, dirty sync timer hooks.
- Dependencies: `qemu/timer.h`.
- Integration role: Runtime performance control, often used by migration/dirty-rate limiting logic.
- Risks: Aggressive throttling impacts guest responsiveness; invalid percentage handling must be enforced by implementation.
- Study notes: Check interaction with dirty-limit logic and timing granularity under different accelerators.

### `sources/virtualization-containers/qemu/include/system/cpu-timers-internal.h`
- Purpose: Internal shared timer/icount state definition.
- Important symbols/configuration: `TimersState` fields for tick offsets, seqlock/spinlock, icount shift/bias, warp timers, global `timers_state`, `cpu_get_clock_locked()`.
- Dependencies: QEMU locking/timer primitives (`QemuSeqLock`, `QemuSpin`, `QEMUTimer`).
- Integration role: Low-level state used by cpu-timers and icount implementations.
- Risks: Mixed lock domains (BQL + seqlock/spinlock + TCG-thread-only fields) are concurrency-sensitive.
- Study notes: Map each field’s writer/reader constraints before changing timer logic.

### `sources/virtualization-containers/qemu/include/system/cpu-timers.h`
- Purpose: Public CPU timers API (ticks, virtual clock, init).
- Important symbols/configuration: `cpu_timers_init`, tick enable/disable (BQL-required), `cpu_get_ticks`, `cpu_get_clock`, `cpus_get/set_virtual_clock`, `cpus_get_elapsed_ticks`.
- Dependencies: `qemu/timer.h`.
- Integration role: Shared timekeeping interface for VM runtime and accelerators.
- Risks: Misuse without BQL where required can race timer state.
- Study notes: Verify which callers run under BQL vs accelerator threads.

### `sources/virtualization-containers/qemu/include/system/cpus.h`
- Purpose: Accelerator-agnostic CPU thread/control API.
- Important symbols/configuration: accel registration/get (`cpus_register_accel`, `cpus_get_accel`), thread kick/idle/event helpers, pause/resume, synchronization helpers (`cpu_synchronize_all_*`), `VCPU_THREAD_NAME_SIZE`.
- Dependencies: `CPUState`, `AccelOpsClass` (via included contexts).
- Integration role: Central coordination surface between machine core and accelerator CPU threads.
- Risks: Stop/resume/sync ordering bugs can create hard-to-reproduce races.
- Study notes: Cross-reference with accel-specific implementations (KVM/HVF/TCG) for semantic differences.

### `sources/virtualization-containers/qemu/include/system/cryptodev-vhost-user.h`
- Purpose: vhost-user-specific extension for crypto backend vhost objects.
- Important symbols/configuration: key length caps (`VHOST_USER_MAX_AUTH_KEY_LEN`, `VHOST_USER_MAX_CIPHER_KEY_LEN`), `cryptodev_vhost_user_get_vhost`.
- Dependencies: `system/cryptodev-vhost.h`.
- Integration role: Queue-specific vhost-user crypto backend object retrieval/creation path.
- Risks: Key-size constants must align with backend and virtio-crypto expectations.
- Study notes: Compare with generic `cryptodev_get_vhost` behavior and queue indexing.

### `sources/virtualization-containers/qemu/include/system/cryptodev-vhost.h`
- Purpose: Common vhost integration API for cryptodev backends.
- Important symbols/configuration: `CryptoDevBackendVhostOptions`, `CryptoDevBackendVhost` (`vhost_dev`, `vqs[1]` flexible tail pattern), lifecycle/start-stop/virtqueue mask/pending helpers.
- Dependencies: `hw/virtio/vhost*.h`, `chardev/char.h`, `system/cryptodev.h`.
- Integration role: Bridges virtio-crypto frontends with vhost backend queues.
- Risks: Queue count/`vqs[1]` allocation discipline is critical; mask/unmask ordering can lose events.
- Study notes: Validate per-queue object ownership and stop/cleanup sequencing.

### `sources/virtualization-containers/qemu/include/system/cryptodev.h`
- Purpose: Core QOM interface and data model for cryptodev backends.
- Important symbols/configuration: object/class (`TYPE_CRYPTODEV_BACKEND`, class ops `init/cleanup/create_session/close_session/do_op`), rich session/op structs for sym/asym, peer/config/stat structs, throttle fields, helper macros for stats, backend API functions.
- Dependencies: `qemu/queue.h`, `qemu/throttle.h`, `qom/object.h`, `qapi/qapi-types-cryptodev.h`.
- Integration role: Common abstraction used by virtio-crypto and concrete backend providers.
- Risks: Variable-length/key buffers and callback async completion require strict lifetime management.
- Study notes: Track who allocates/frees op/session buffers and callback execution context.

### `sources/virtualization-containers/qemu/include/system/device_tree.h`
- Purpose: Device tree manipulation helpers around libfdt and sysfs loading.
- Important symbols/configuration: create/load APIs, node path queries (`qemu_fdt_node_path`, `qemu_fdt_node_unit_path`), set/get property helpers, phandle helpers, sized-cell macros, seed randomization, PCI range flag constants.
- Dependencies: libfdt-facing types/functions, `Error`.
- Integration role: Shared DTB construction/patching utility for board/machine code.
- Risks: Endianness/cell-width mistakes can silently generate invalid DT; error handling varies by function.
- Study notes: Prefer typed helpers/macros over raw blob writes; validate produced DTB with tooling.

### `sources/virtualization-containers/qemu/include/system/dirtylimit.h`
- Purpose: Dirty-page-rate limit control and per-vCPU throttle interfaces.
- Important symbols/configuration: `DIRTYLIMIT_CALC_TIME_MS`, start/stop/init/finalize APIs, state lock/unlock, per-vCPU/all-vCPU quota setters, process hooks (`dirtylimit_process`, `dirtylimit_vcpu_execute`), timing query helpers.
- Dependencies: `CPUState` (via consumers/includes).
- Integration role: Enforcement plane for dirty-rate-based throttling (migration-related control).
- Risks: Incorrect locking/state transitions can throttle wrong CPUs or oscillate aggressively.
- Study notes: Pair with `dirtyrate.h` to understand measurement vs enforcement split.

### `sources/virtualization-containers/qemu/include/system/dirtyrate.h`
- Purpose: Dirty page rate measurement helpers.
- Important symbols/configuration: `VcpuStat` with `DirtyRateVcpu *rates`, `vcpu_calculate_dirtyrate`, `global_dirty_log_change`.
- Dependencies: `qapi/qapi-types-migration.h`.
- Integration role: Provides metrics consumed by dirty-limit or migration policy code.
- Risks: Sampling interval (`calc_time_ms`) and flags heavily affect stability/accuracy.
- Study notes: Inspect flag definitions/callers to map available measurement modes.

### `sources/virtualization-containers/qemu/include/system/dma.h`
- Purpose: Core DMA helpers for address-space access, SG lists, and block-DMA bridging.
- Important symbols/configuration: `DMADirection`, `dma_addr_t`/format bits, barriered vs relaxed RW helpers, map/unmap API, endian load/store macros, `QEMUSGList`, `dma_blk_{read,write}`, `dma_buf_{read,write}`, accounting, `dma_aligned_pow2_mask`.
- Dependencies: `system/memory.h`, `system/address-spaces.h`, `block/block.h`, `block/accounting.h`.
- Integration role: Common data path for emulated DMA-capable devices.
- Risks: Ordering semantics differ between relaxed/non-relaxed APIs; map/unmap misuse can miss dirtying or corrupt data.
- Study notes: Confirm each device’s required barrier semantics and IOMMU attributes (`MemTxAttrs`).

### `sources/virtualization-containers/qemu/include/system/dump-arch.h`
- Purpose: Architecture-specific hooks/metadata contract for dump generation.
- Important symbols/configuration: `ArchDumpInfo` fields and function pointers for section add/write/cleanup; `cpu_get_dump_info`, `cpu_get_note_size`.
- Dependencies: `DumpState`, guest physical block list forward decl.
- Integration role: Lets generic dump code delegate arch-specific ELF/kdump details.
- Risks: Incorrect page size/endian/class metadata breaks dump consumers.
- Study notes: Compare per-arch implementations for section layout and note sizing.

### `sources/virtualization-containers/qemu/include/system/dump.h`
- Purpose: Main dump subsystem types/constants for ELF/kdump/makedumpfile formats.
- Important symbols/configuration: format signatures/flags, packed header structs (`DiskDumpHeader*`, `KdumpSubHeader*`, etc.), `DumpState` (progress, filter area, thread/detach, notes, mappings), endian conversion helpers and filtered memblock helpers.
- Dependencies: QAPI dump types, threading, `dump-arch.h`, `memory_mapping.h`.
- Integration role: Shared state schema for dump creation pipeline.
- Risks: Packed/on-disk structure compatibility is strict; filter offsets/sizes and detached-thread progress handling are failure-prone.
- Study notes: Validate versioned header fields against external tooling expectations.

### `sources/virtualization-containers/qemu/include/system/event-loop-base.h`
- Purpose: QOM base class for event-loop backends.
- Important symbols/configuration: `EventLoopBase` fields for AIO batch and thread-pool params; class methods `init`, `update_params`, `can_be_deleted`.
- Dependencies: `qom/object.h`, `qemu/aio.h`.
- Integration role: Shared base used by concrete event-loop objects like `IOThread`.
- Risks: Parameter updates at runtime need synchronization with active loop/threads.
- Study notes: Inspect subclasses for property wiring and update semantics.

### `sources/virtualization-containers/qemu/include/system/host_iommu_device.h`
- Purpose: Abstract host IOMMU device object and capability query interface.
- Important symbols/configuration: `HostIOMMUDevice` fields (`agent`, aliased PCI info, Linux caps), Linux-only `HostIOMMUDeviceCaps`/`VendorCaps`, `PasidInfo`, class callbacks (`realize`, `get_cap`, `get_iova_ranges`, `get_page_size_mask`, `get_pasid_info`), cap IDs.
- Dependencies: `qom/object.h`, `qapi/error.h`, Linux `iommufd.h` when enabled.
- Integration role: Common API for VFIO/VDPA-style host devices to expose IOMMU capabilities.
- Risks: Optional callbacks may be absent; caller must handle unsupported capability queries safely.
- Study notes: Check concrete subclasses for backend-specific behavior and PASID semantics.

### `sources/virtualization-containers/qemu/include/system/hostmem.h`
- Purpose: Host memory backend object model (RAM/file/memfd backends).
- Important symbols/configuration: backend type constants, `HostMemoryBackendClass::alloc`, `HostMemoryBackend` fields (size, mapping/share/prealloc/policy/NUMA nodes, `guest_memfd`, `MemoryRegion mr`), helper queries/setters.
- Dependencies: NUMA, machine QAPI types, QOM, memory API, bitmap, thread context.
- Integration role: Configurable memory providers for guest RAM and related memory-region setup.
- Risks: Preallocation/threading/policy interactions can impact startup performance and correctness.
- Study notes: Trace property-to-field mapping for each backend subtype (`ram`, `file`, `memfd`).

### `sources/virtualization-containers/qemu/include/system/hvf.h`
- Purpose: Non-HVF-specific exposure of HVF enablement and basic type hooks.
- Important symbols/configuration: compile-time gates (`CONFIG_HVF_IS_POSSIBLE`), runtime flags/macros (`hvf_enabled`, `hvf_irqchip_in_kernel`, `hvf_nested_virt_enabled`), `hvf_nested_virt_enable`, `TYPE_HVF_ACCEL`, `HVFState` checker.
- Dependencies: `qemu/accel.h`.
- Integration role: Lets generic code query/use HVF without pulling internal HVF details.
- Risks: Compile-time gating means macros can become constant zero depending on build target.
- Study notes: Distinguish “possible in build” vs “enabled at runtime” checks.

### `sources/virtualization-containers/qemu/include/system/hvf_int.h`
- Purpose: HVF internal definitions for accelerator implementation code.
- Important symbols/configuration: `HVFState` (caps, vtimer offset, SW breakpoints), `AccelCPUState`, arch hooks (`hvf_arch_*`), debug/breakpoint APIs, `assert_hvf_ok`, `hvf_state`, kernel irqchip override flag.
- Dependencies: Hypervisor.framework headers (`Hypervisor/Hypervisor.h` or `Hypervisor/hv.h`), accel ops, QOM/queues.
- Integration role: Internal contract between generic HVF glue and per-arch HVF backend code.
- Risks: Thread ownership requirements are explicit (“must be called by owning thread”); violating them is dangerous.
- Study notes: Map each `hvf_arch_*` function to lifecycle stage (VM create, vCPU init/exec/destroy, debug).

### `sources/virtualization-containers/qemu/include/system/hw_accel.h`
- Purpose: Generic hardware accelerator helper interface.
- Important symbols/configuration: CPU state sync APIs (`cpu_synchronize_*`), inline `hwaccel_enabled()` combining HVF/KVM/NVMM/WHPX.
- Dependencies: accelerator-specific headers (`kvm.h`, `hvf.h`, `mshv.h`, `whpx.h`, `nvmm.h`, `nitro-accel.h`) and CPU core.
- Integration role: Provides unified checks and synchronization entrypoints for generic code.
- Risks: `hwaccel_enabled()` excludes some accelerators if not represented there; sync direction misuse can overwrite state.
- Study notes: Verify per-accelerator implementations behind each sync function.

### `sources/virtualization-containers/qemu/include/system/igvm-cfg.h`
- Purpose: QOM configuration interface for IGVM file processing.
- Important symbols/configuration: `IgvmCfgClass::process(cfg, machine_state, onlyVpContext, errp)` and `TYPE_IGVM_CFG`.
- Dependencies: boards/machine types, QOM.
- Integration role: Entry point abstraction for loading IGVM-defined guest configuration.
- Risks: Two-phase behavior (`onlyVpContext`) implies partial processing paths that must stay consistent with full processing.
- Study notes: Track callers that invoke VP-context-only mode before full parse.

### `sources/virtualization-containers/qemu/include/system/igvm-internal.h`
- Purpose: Private IGVM data structures tied to external `igvm` library.
- Important symbols/configuration: concrete `IgvmCfg` object fields (`filename`, `file`, `reset_state`), `QIgvm` processing context (machine, CGS class, compatibility mask, parameter data queue, platform/policy/id block/auth, region coalescing trackers), helper APIs `qigvm_file_init`, `qigvm_find_param_entry`.
- Dependencies: confidential guest support, resettable, `<igvm/igvm.h>`.
- Integration role: Internal state carrier while translating IGVM directives into machine/CGS actions.
- Risks: Sensitive state (policy, ID auth, page-region aggregation) can be corrupted by malformed ordering or index handling.
- Study notes: Examine region coalescing logic and parameter-area lookup robustness.

### `sources/virtualization-containers/qemu/include/system/igvm.h`
- Purpose: Public IGVM processing API and selected x86 helpers.
- Important symbols/configuration: `qigvm_process_file`, x86 helpers `qigvm_x86_get_mem_map_entry`, `qigvm_x86_set_vp_context`, directive handler `qigvm_directive_madt`.
- Dependencies: machine board types, confidential guest support, `Error`.
- Integration role: Links IGVM parser flow with arch-specific confidential guest setup.
- Risks: Arch-specific assumptions (x86 helpers) need guarding when reused.
- Study notes: Cross-check which directives are implemented and how errors propagate to `errp`.

### `sources/virtualization-containers/qemu/include/system/iommufd.h`
- Purpose: QOM backend declarations for Linux `iommufd` integration plus host-IOMMU overload.
- Important symbols/configuration: `IOMMUFDBackend` state (`fd`, ownership, CPR blocker, users), object wrappers (`IOMMUFDViommu`, `IOMMUFDVdev`, `IOMMUFDVeventq`), extensive alloc/map/unmap/dirty-tracking/invalidate APIs, process-change helpers, `HostIOMMUDeviceIOMMUFD` subclass and class callbacks `attach_hwpt/detach_hwpt`.
- Dependencies: QOM, hwaddr/ram_addr, `host_iommu_device.h`.
- Integration role: Central userspace interface for mapping memory and managing hardware page tables/vIOMMU objects.
- Risks: Resource ID lifecycle and fd/event sequencing are complex; failures can leak kernel objects.
- Study notes: Build a lifecycle diagram: connect -> alloc objects -> map -> track dirty -> detach/free -> disconnect.

### `sources/virtualization-containers/qemu/include/system/ioport.h`
- Purpose: I/O port API declarations for port-mapped device emulation.
- Important symbols/configuration: limits (`MAX_IOPORTS`), `MemoryRegionPortio` callbacks, CPU port accessors (`cpu_in/out*`), `PortioList` and management APIs.
- Dependencies: `system/memory.h`.
- Integration role: Maps port I/O callbacks into memory-region framework and CPU emulation helpers.
- Risks: Overlapping ranges or incorrect enable/address updates can misroute guest I/O.
- Study notes: Validate `PortioList` lifecycle (init/add/enable/del/destroy) in device realize/unrealize paths.

### `sources/virtualization-containers/qemu/include/system/iothread.h`
- Purpose: IOThread object and helper APIs for dedicated event loop threads.
- Important symbols/configuration: defaults for polling parameters, `IOThread` fields (thread, `AioContext`, glib context/loop, state flags, poll tuning), lookup/getter APIs, internal create/stop/destroy, `qemu_in_iothread`.
- Dependencies: AIO, thread, QOM, `event-loop-base.h`.
- Integration role: Provides isolated I/O execution contexts for devices/subsystems.
- Risks: Stop/destroy ordering and context affinity bugs can deadlock or leak work.
- Study notes: Check how `run_gcontext` and poll parameters are tuned in practice.

### `sources/virtualization-containers/qemu/include/system/kvm.h`
- Purpose: Primary external and semi-internal API surface for KVM acceleration.
- Important symbols/configuration: runtime capability flags/macros (`kvm_enabled`, irqchip/irqfd/msi/readonly/dirty-ring, etc.), `KVMState` type, route change helpers (`KVMRouteChange`), vm/vcpu/device ioctl helpers, arch hooks (`kvm_arch_*`), IRQ routing APIs, debug breakpoint APIs, vmfd/vcpufd change notifier APIs, guest memfd/private/shared memory attribute helpers.
- Dependencies: memattrs, accel/QOM, optional `<linux/kvm.h>`, many target-specific declarations under `COMPILING_PER_TARGET`.
- Integration role: Backbone interface between generic QEMU code and KVM backend/arch-specific implementations.
- Risks: Huge API with compile-time feature gates; accidental use in wrong build/target context is common.
- Study notes: Separate generic always-available pieces from `COMPILING_PER_TARGET` APIs before refactoring.

### `sources/virtualization-containers/qemu/include/system/kvm_int.h`
- Purpose: Internal KVM backend structures and helpers.
- Important symbols/configuration: `KVMSlot`, `KVMMemoryListener`, `KVMHostTopoInfo`, `KVMMsrEnergy`, dirty-ring reaper state/structs, full `KVMState` internals (fds, memory slots/listeners, irq routes/bitmap, dirty-ring config, parked vCPUs, vmexit settings, xen params, etc.), internal helpers (`kvm_memory_listener_register`, `kvm_set_max_memslot_size`, `kvm_hwpoison_page_add`).
- Dependencies: memory, common QAPI types, accel, queues, kvm.h, board/topology/socket channel headers.
- Integration role: Private state model for KVM implementation internals.
- Risks: Tight coupling and mutable global state; any field semantic change can ripple across migration, irq routing, memory listeners, dirty logging.
- Study notes: Treat as non-public ABI; locate all writers before touching shared fields.

### `sources/virtualization-containers/qemu/include/system/kvm_xen.h`
- Purpose: KVM-side Xen HVM emulation support declarations.
- Important symbols/configuration: constants (`INVALID_GPA/GFN`, `DOMID_QEMU`, special area/page macros), capability helper macro `kvm_xen_has_cap`, APIs for reset/caps/vcpu info/callback vector injection/gnttab/evtchn limits.
- Dependencies: `exec/target_page.h` and KVM Xen config constants.
- Integration role: Enables Xen guest interfaces when running under KVM.
- Risks: Capability-dependent behavior must guard all calls; special page addresses are fixed constants and architecture-sensitive.
- Study notes: Confirm callsites check `kvm_xen_has_cap(...)` before using optional features.

