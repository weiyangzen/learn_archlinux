# Research: sources/virtualization-containers/qemu/tests/qtest/libqos/riscv-virt-machine.c

Source group: `group-036899-7add66fd4314`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/qos-intel-iommu.h`
- **Purpose:** Declares Intel VT-d test helpers for libqos/qtest, including full translation setup, register programming, and per-case execution.
- **Important symbols/configuration:** `QVTD_MEM_BASE` layout, root/context/PT bases, IQ/IRQ constants, `QVTDTransMode` (legacy/scalable variants), `QVTDTestConfig`, `QVTDTestContext`, and helpers like `qvtd_is_scalable()`.
- **Dependencies:** `iommu-testdev` register contract plus Intel internal VT-d definitions (`intel_iommu_internal.h`).
- **Integration role:** Serves as the contract used by Intel IOMMU test implementation and shared DMA test flow (`qos-iommu-testdev`).
- **Risks / study notes:** Hard-coded guest physical layout and mode semantics must stay aligned with emulated VT-d model; scalable-mode bit handling (`SMT`) and PASID table constants are easy drift points.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/qos-iommu-testdev.c`
- **Purpose:** Generic DMA trigger/poll helper and single-translation orchestration for IOMMU tests.
- **Important symbols/configuration:** Programs `ITD_REG_DMA_*`, rings doorbell, polls `ITD_REG_DMA_RESULT` up to 1000 iterations with `g_usleep(1000)`, returns `ITD_DMA_ERR_TX_FAIL` on timeout.
- **Dependencies:** `QPCIDevice`/`QPCIBar` I/O accessors and `iommu-testdev.h` register/result constants.
- **Integration role:** Common harness used by Intel/RISC-V/SMMUv3 test modules via setup/attrs/validate/report callbacks.
- **Risks / study notes:** Busy-loop timeout assumptions are timing-sensitive; one-size poll budget may be flaky across slow hosts.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/qos-iommu-testdev.h`
- **Purpose:** Interface for generic IOMMU test-device DMA helpers.
- **Important symbols/configuration:** Callback typedefs (`SetupFn`, `AttrsFn`, `ValidateFn`, `ReportFn`) and `QOSIOMMUTestdevDmaCfg`.
- **Dependencies:** PCI abstractions plus iommu-testdev constants.
- **Integration role:** Decouples architecture-specific translation setup from common DMA execution logic.
- **Risks / study notes:** Callback contract assumes synchronous setup/validation and `setup_fn==0` success convention.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/qos-riscv-iommu.c`
- **Purpose:** Implements RISC-V IOMMU translation structure building, register programming, and full DMA test-case execution.
- **Important symbols/configuration:** SV39 index math, PTE encoding, DC population by `QRIOMMUTransMode` (BARE/S/G/NESTED), CQ/FQ setup and DDTP programming, `QRIOMMU_SPACE_OFFS` mapping policy.
- **Dependencies:** `riscv-iommu-bits.h`, qtest memory/MMIO helpers, generic iommu-testdev wrapper.
- **Integration role:** Architecture-specific backend behind `qriommu_run_translation_case()`.
- **Risks / study notes:** Nested mode mixes “raw” vs offset-adjusted addresses carefully; queue activation waits rely on monotonic-time assertions and can expose emulator timing regressions.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/qos-riscv-iommu.h`
- **Purpose:** Public constants/types/prototypes for RISC-V IOMMU qtest helper module.
- **Important symbols/configuration:** MMIO base, queue bases/sizes, IOVA/table constants, PTE masks, `QRIOMMUTransMode`, `QRIOMMUTestConfig/Context`.
- **Dependencies:** iommu-testdev data pattern/return codes.
- **Integration role:** Shared contract for tests and `qos-riscv-iommu.c`.
- **Risks / study notes:** Constants encode assumed virt memory map and mode bits (e.g., SV39 mode value `8`); mismatches with device model will silently break translations.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/qos-smmuv3.c`
- **Purpose:** Implements Arm SMMUv3 translation/table construction, register bank programming, and DMA validation flow.
- **Important symbols/configuration:** `QSMMUSpace` offseting, DMA attrs from security space, STE/CD construction (`STE_SET_*`, `CD_SET_*`), nested S1+S2 table synthesis helpers, CR0/CR1/CMDQ/EVENTQ/STRTAB register programming.
- **Dependencies:** `hw/arm/smmuv3-common.h`, iommu-testdev helpers, qtest MMIO/memory I/O.
- **Integration role:** Arm-specific backend used by SMMUv3 qtests via `qsmmu_run_translation_case()`.
- **Risks / study notes:** Currently only non-secure space is implemented; nested translation logic is complex and easy to misread (S1 table accesses themselves mapped through S2 walks).

## `sources/virtualization-containers/qemu/tests/qtest/libqos/qos-smmuv3.h`
- **Purpose:** Declares SMMUv3 qtest constants, enums, context structs, and helper APIs.
- **Important symbols/configuration:** Virt base addresses, table/PTE constants, `QSMMUSecSID`, `QSMMUSpace`, `QSMMUTransMode`, `QSMMUTestConfig/Context`.
- **Dependencies:** iommu-testdev register/result conventions.
- **Integration role:** Interface shared by SMMU qtests and implementation module.
- **Risks / study notes:** Comments mention future secure/realm support, but enum/logic currently has only non-secure path; consumers should not assume multi-space readiness.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/qos_external.c`
- **Purpose:** Bridges QMP-discovered machines/types to qgraph availability and allocates object chains along a graph path.
- **Important symbols/configuration:** `machines_apply_to_node()`, `types_apply_to_node()`, and `allocate_objects()` edge traversal over `QEDGE_PRODUCES/CONSUMED_BY/CONTAINS`.
- **Dependencies:** qgraph core, QAPI machine/type lists, libqos allocator plumbing.
- **Integration role:** Core runtime for constructing test object stacks from graph metadata.
- **Risks / study notes:** Path correctness is critical; wrong node/edge sequencing causes assertions. Object lifetime relies on queued destructors.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/qos_external.h`
- **Purpose:** Exposes external graph-availability and object-allocation APIs.
- **Important symbols/configuration:** `machines_apply_to_node`, `types_apply_to_node`, `allocate_objects`.
- **Dependencies:** qgraph, machine/qom QAPI types, guest allocator.
- **Integration role:** Header entry-point for test harness code driving dynamic graph setup.
- **Risks / study notes:** API assumes caller provides a valid `path` format (`path[0]` cmdline + node chain).

## `sources/virtualization-containers/qemu/tests/qtest/libqos/riscv-iommu.c`
- **Purpose:** Registers a libqos driver node for the PCI RISC-V IOMMU device.
- **Important symbols/configuration:** Vendor/device IDs from header, fixed devfn `01.0`, BAR0 mapping, exposes `"pci-device"` driver.
- **Dependencies:** qgraph node APIs, PCI helpers.
- **Integration role:** Enables qtests to instantiate and access the RISC-V IOMMU PCI function through graph composition.
- **Risks / study notes:** Hard-coded slot/function and address options can conflict with machine/device topology changes.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/riscv-iommu.h`
- **Purpose:** Defines PCI IDs, register offsets/bitfields, and wrapper struct for libqos RISC-V IOMMU device.
- **Important symbols/configuration:** `RISCV_IOMMU_REG_*`, queue CSR bit aliases, `QRISCVIOMMU`.
- **Dependencies:** generic qgraph/pci/bitops headers.
- **Integration role:** Shared register map for tests touching the PCI function.
- **Risks / study notes:** Contains both capability and queue register definitions; ensure alignment with device model revisions.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/riscv-virt-machine.c`
- **Purpose:** Registers `riscv32/virt` and `riscv64/virt` machine nodes for libqos.
- **Important symbols/configuration:** RAM range allocator (`0x80000000..+0x20000000`), MMIO virtio base `0x10008000`, PCI host bus window setup, machine args `"aclint=on,aia=aplic-imsic"`.
- **Dependencies:** generic PCI host, virtio-mmio init, allocator framework.
- **Integration role:** Machine root node that “contains” `virtio-mmio` and `generic-pcihost` for RISC-V tests.
- **Risks / study notes:** Fixed memory and PCI windows are board-specific assumptions; changes in `virt` layout need synchronized updates.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/rtas.c`
- **Purpose:** RTAS helper layer for PowerPC qtests (time-of-day and IBM PCI config calls).
- **Important symbols/configuration:** `qrtas_call()` allocates guest arg/ret buffers, forwards to `qtest_rtas_call`, marshals return words.
- **Dependencies:** qtest RTAS call API, guest allocator.
- **Integration role:** Simplifies common RTAS service invocation in tests.
- **Risks / study notes:** Error handling normalizes failures to `-1` for PCI config helpers; callers lose detailed RTAS status unless they inspect lower layers.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/rtas.h`
- **Purpose:** Declares RTAS helper APIs.
- **Important symbols/configuration:** `qrtas_get_time_of_day`, `qrtas_ibm_read_pci_config`, `qrtas_ibm_write_pci_config`.
- **Dependencies:** guest allocator and `QTestState`.
- **Integration role:** Small utility header for Power qtests.
- **Risks / study notes:** Return conventions differ by function (`int` vs `uint32_t` sentinel), so callers must treat `-1` carefully.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/sdhci-cmd.c`
- **Purpose:** Implements SDHCI command/data path helpers for non-DMA block I/O in tests.
- **Important symbols/configuration:** FIFO read/write packing logic, `sdhci_cmd_regs()`, read/write multiple block commands followed by stop command.
- **Dependencies:** SDHCI register/macro header and qtest MMIO access.
- **Integration role:** Command primitive layer used by SD/MMC functional tests.
- **Risks / study notes:** Limited to at most one block semantics in wrappers; FIFO read stops on `NUL`, which assumes string-like payload use in some test cases.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/sdhci-cmd.h`
- **Purpose:** SDHCI register offsets and command/transfer macro definitions plus API declarations.
- **Important symbols/configuration:** `SDHC_*` offsets, transfer flags, command encodings, clock/reset bits.
- **Dependencies:** `libqtest` types.
- **Integration role:** Shared constants for SDHCI command helper and tests.
- **Risks / study notes:** Macro values mirror internal SDHCI model; drift with `hw/sd/sdhci-internal.h` would cause silent misprogramming.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/sdhci.c`
- **Purpose:** Provides libqos SDHCI abstractions for MMIO and PCI implementations and registers graph nodes.
- **Important symbols/configuration:** `QSDHCI` function-pointer interface, PCI node `sdhci-pci` at `04.0`, generic driver node `"generic-sdhci"`.
- **Dependencies:** qgraph, PCI helpers, qtest MMIO.
- **Integration role:** Lets tests request an `"sdhci"` interface independent of transport (MMIO/PCI).
- **Risks / study notes:** PCI capability properties are hard-coded (`version/baseclock/capab`), so tests may rely on emulated defaults rather than probing dynamically.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/sdhci.h`
- **Purpose:** Defines SDHCI interface structs and MMIO/PCI wrapper types.
- **Important symbols/configuration:** `QSDHCIProperties`, `QSDHCI` ops (`readw/readq/writeq`), `QSDHCI_MemoryMapped`, `QSDHCI_PCI`.
- **Dependencies:** qgraph/pci types.
- **Integration role:** Common interface consumed by SDHCI tests and constructors.
- **Risks / study notes:** Interface exposes only a subset of register ops; extension may be needed for richer tests.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/tpci200.c`
- **Purpose:** Registers a minimal libqos driver for the `tpci200` PCI-IndustryPack bridge.
- **Important symbols/configuration:** Exposes `"ipack"` and `"pci-device"` interfaces, fixed slot `04.0,id=ipack0`.
- **Dependencies:** qgraph and PCI device init helpers.
- **Integration role:** Enables graph-based attachment of IndustryPack-related tests.
- **Risks / study notes:** `QIpack` is placeholder-only; no functional access helpers are provided here.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/usb.c`
- **Purpose:** Shared USB test helpers for PCI HCD setup, UHCI port-state checking, and hotplug cycles.
- **Important symbols/configuration:** `qusb_pci_init_one()`, `uhci_port_test()` mask logic, `usb_test_hotplug()` QMP add/del of `usb-tablet`.
- **Dependencies:** qtest QMP helpers, PCI I/O helpers, UHCI register constants.
- **Integration role:** Reused by USB controller/device tests to reduce boilerplate.
- **Risks / study notes:** `uhci_deinit()` only frees `hc->dev`; lifetime assumptions depend on how `qpci_device_find` allocates.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/usb.h`
- **Purpose:** Declares shared USB helper API and small host-controller context.
- **Important symbols/configuration:** `struct qhc { QPCIDevice *dev; QPCIBar bar; }`.
- **Dependencies:** `pci-pc.h`.
- **Integration role:** Thin interface for USB qtests.
- **Risks / study notes:** API is UHCI-centric naming despite generic hotplug helper.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/vhost-user-blk.c`
- **Purpose:** Registers libqos nodes for vhost-user block backends (virtio-bus and PCI variants).
- **Important symbols/configuration:** Node names `"vhost-user-blk-device"` / `"vhost-user-blk-pci"`, PCI addr `04.0`, extra opts embedding `chardev=char1`.
- **Dependencies:** virtio-pci base helpers, qgraph, virtio block ID checks.
- **Integration role:** Makes vhost-user blk reachable as `"vhost-user-blk"` interface in graph tests.
- **Risks / study notes:** Comments flag required external QEMU setup (`-drive`/backend); node alone is insufficient for bootable test topology.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/vhost-user-blk.h`
- **Purpose:** Struct declarations for vhost-user blk graph objects.
- **Important symbols/configuration:** `QVhostUserBlk`, PCI/device wrapper structs.
- **Dependencies:** virtio core and virtio-pci wrappers.
- **Integration role:** Type layer for driver creators/getters.
- **Risks / study notes:** No queue/lifecycle state tracked here; tests must rely on underlying virtio helpers.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/virtio-9p-client.c`
- **Purpose:** Full 9P client-side protocol helper for qtests over VirtIO 9P, including request packing/unpacking and high-level operations.
- **Important symbols/configuration:** `P9Req` lifecycle (`v9fs_req_init/send/wait/recv/free`), endian-safe field helpers, request families (`tversion`, `tattach`, `twalk`, `tgetattr`, `treaddir`, `tlopen`, writes, links, unlinkat, etc.).
- **Dependencies:** qtest guest memory ops, virtqueue APIs, 9p protocol constants/types.
- **Integration role:** Core protocol harness used by 9p functional tests to script filesystem operations.
- **Risks / study notes:** Global static allocator and fid generator imply non-thread-safe/shared-state behavior; many helpers auto-free requests and enforce strict assert-based failure handling.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/virtio-9p-client.h`
- **Purpose:** Declares 9P client protocol types, option/result structs, and helper APIs.
- **Important symbols/configuration:** `P9_MAX_SIZE`, `P9Req`, `v9fs_attr`, per-request option/result structs with `requestOnly`/`expectErr` patterns.
- **Dependencies:** 9p core headers, virtio-9p wrapper, qgraph/qtest singletons.
- **Integration role:** Public API for constructing concise high-level 9p tests.
- **Risks / study notes:** Large API surface with mixed high-level (`path`) and low-level (`fid`) modes; callers must respect mutual-exclusion constraints documented in assertions.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/virtio-9p.c`
- **Purpose:** Registers virtio-9p device/PCI graph nodes and provides setup/cleanup plus host-local test directory utilities.
- **Important symbols/configuration:** Feature mask negotiation, queue0 setup, local dir lifecycle (`virtio_9p_create_local_test_dir` / remove), cmdline rewriting via `virtio_9p_assign_local_driver()`.
- **Dependencies:** virtio core/PCI helpers, regex utilities, filesystem/system calls.
- **Integration role:** Infrastructure layer enabling 9p tests to run against synth or local backends.
- **Risks / study notes:** Uses global `alloc` and `local_test_path`; `system("rm -fr ...")` cleanup is broad and path-sensitive.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/virtio-9p.h`
- **Purpose:** Declares VirtIO 9P wrapper structs and helper utility APIs.
- **Important symbols/configuration:** `MOUNT_TAG "qtest"`, `QVirtio9P` queue pointer, local-driver preparation helpers.
- **Dependencies:** qgraph, virtio core/pci.
- **Integration role:** Shared interface for 9p driver and client modules.
- **Risks / study notes:** Helpers assume prior global local-test-dir initialization.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/virtio-balloon.c`
- **Purpose:** Registers virtio-balloon graph nodes for virtio-bus and PCI forms.
- **Important symbols/configuration:** `"virtio-balloon-device"` and `"virtio-balloon-pci"` at `04.0`.
- **Dependencies:** virtio-pci initializer and qgraph node APIs.
- **Integration role:** Minimal wiring so tests can request `"virtio-balloon"` interface.
- **Risks / study notes:** No balloon-specific operational helpers; tests must operate via generic virtio/device-specific config access.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/virtio-balloon.h`
- **Purpose:** Type declarations for virtio-balloon wrappers.
- **Important symbols/configuration:** base `QVirtioBalloon` plus PCI/device container structs.
- **Dependencies:** qgraph, virtio, virtio-pci.
- **Integration role:** Struct contract for driver registration code.
- **Risks / study notes:** Intentionally minimal abstraction.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/virtio-blk.c`
- **Purpose:** Registers virtio-blk graph nodes for device and PCI attachment.
- **Important symbols/configuration:** Requires `drive=drive0`, PCI variant uses generated opts `id=drv0,drive=drive0,addr=4.0`.
- **Dependencies:** virtio-pci helpers, virtio block ID constants.
- **Integration role:** Provides `"virtio-blk"` interface endpoint in graph tests.
- **Risks / study notes:** Explicit FIXME: node registration does not include virtio/pci produces edges due external drive prerequisites; test harness must add drive args.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/virtio-blk.h`
- **Purpose:** Struct declarations for virtio-blk wrappers.
- **Important symbols/configuration:** `QVirtioBlk` holds `QVirtioDevice *vdev`; queue management left to tests.
- **Dependencies:** qgraph + virtio + virtio-pci.
- **Integration role:** Shared type definitions for blk node code.
- **Risks / study notes:** By design, no queue state in struct.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/virtio-gpio.c`
- **Purpose:** Registers vhost-user GPIO nodes (mmio/PCI) and performs frontend virtio queue setup/cleanup.
- **Important symbols/configuration:** Two queues allocated, features masked only by `QVIRTIO_F_BAD_FEATURE`, node opts include `chardev=chr-vhost-user-test`.
- **Dependencies:** qvirtio/qvirtqueue APIs, virtio-pci, qgraph.
- **Integration role:** Test harness entry for vhost-user GPIO backend interaction.
- **Risks / study notes:** Global static allocator; assumes exactly 2 queues and required chardev external setup.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/virtio-gpio.h`
- **Purpose:** Declares vhost-user GPIO wrapper structs.
- **Important symbols/configuration:** `QVhostUserGPIO` carries `vdev` and `QVirtQueue **queues`.
- **Dependencies:** virtio and virtio-pci types.
- **Integration role:** Type layer for gpio node implementation/tests.
- **Risks / study notes:** Queue lifecycle must match setup/cleanup exactly to avoid leaks.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/virtio-iommu.c`
- **Purpose:** Registers virtio-iommu PCI node and manages queue setup/teardown with specific feature masking.
- **Important symbols/configuration:** Masks `INDIRECT_DESC`, `EVENT_IDX`, and `VIRTIO_IOMMU_F_BYPASS`; single queue setup.
- **Dependencies:** virtio-pci core, `hw/virtio/virtio-iommu.h` feature bit definitions.
- **Integration role:** Provides `"virtio-iommu"` interface for virtio IOMMU tests.
- **Risks / study notes:** Feature policy intentionally disables bypass; tests expecting passthrough behavior must account for this.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/virtio-iommu.h`
- **Purpose:** Declares virtio-iommu wrapper structs.
- **Important symbols/configuration:** `QVirtioIOMMU` includes `QVirtQueue *vq`.
- **Dependencies:** qgraph + virtio + virtio-pci.
- **Integration role:** Shared type contract for virtio-iommu node code.
- **Risks / study notes:** Single-queue assumption baked into struct.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/virtio-mmio.c`
- **Purpose:** Implements `QVirtioBus` backend for MMIO transport, plus node registration for `"virtio-mmio"`.
- **Important symbols/configuration:** Register map operations (`QVIRTIO_MMIO_*`), feature negotiation split hi/lo for version>=2, queue PFN programming, ISR ack handling, magic/version validation in `qvirtio_mmio_init_device()`.
- **Dependencies:** qtest MMIO I/O, guest allocator/vring helpers, virtio core abstractions.
- **Integration role:** Fundamental transport backend used by non-PCI virtio device tests.
- **Risks / study notes:** Uses legacy PFN queue model and requires correct page size; strict assertions on magic/version can fail early on incompatible devices.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/virtio-mmio.h`
- **Purpose:** Declares MMIO transport register offsets, device wrapper, and init API.
- **Important symbols/configuration:** `QVirtioMMIODevice`, `qvirtio_mmio` bus object, `qvirtio_mmio_init_device`.
- **Dependencies:** virtio core and qgraph.
- **Integration role:** Shared header for machine drivers and tests constructing MMIO virtio paths.
- **Risks / study notes:** `features` stored as 32-bit despite feature operations being 64-bit in code path context.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/virtio-net.c`
- **Purpose:** Registers virtio-net nodes and performs queue provisioning/cleanup for device/PCI variants.
- **Important symbols/configuration:** Feature masking, MQ detection via config offset `8`, queue count = rx/tx pairs + ctrl queue.
- **Dependencies:** virtio core/PCI APIs and net feature constants.
- **Integration role:** Supplies `"virtio-net"` interface for networking qtests.
- **Risks / study notes:** Requires external `-netdev socket,id=hs0`; queue count depends on negotiated features and can surprise tests with fixed assumptions.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/virtio-net.h`
- **Purpose:** Struct declarations for virtio-net wrappers.
- **Important symbols/configuration:** `QVirtioNet` stores `n_queues` and queue array.
- **Dependencies:** qgraph/virtio/virtio-pci.
- **Integration role:** Shared state model for net node implementation/tests.
- **Risks / study notes:** Queue ownership and teardown are explicit caller/module responsibilities.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/virtio-pci-modern.c`
- **Purpose:** Implements modern (virtio 1.0) PCI transport backend and probing logic.
- **Important symbols/configuration:** Common/device/ISR/notify capability discovery, 64-bit feature select/read/write, queue address registers (`queue_desc/avail/used`), MSI-X vector setup ops.
- **Dependencies:** PCI config/capability helpers, virtio PCI spec structs, qtest MMIO accesses for MSI observation.
- **Integration role:** Selected by `qvirtio_pci_init_virtio_1()` when modern capabilities are present.
- **Risks / study notes:** Assumes all virtio capabilities live in same BAR (not universally guaranteed); strict `VIRTIO_F_VERSION_1` assertion enforces spec-correct modern mode.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/virtio-pci-modern.h`
- **Purpose:** Declares modern PCI probe/init entry point.
- **Important symbols/configuration:** `qvirtio_pci_init_virtio_1(QVirtioPCIDevice *dev)`.
- **Dependencies:** virtio-pci core type.
- **Integration role:** Hook used by generic virtio-pci init fallback chain.
- **Risks / study notes:** None beyond parent module behavior.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/virtio-pci.c`
- **Purpose:** Core virtio PCI transport implementation (legacy + modern fallback plumbing), queue management, and MSI-X helpers.
- **Important symbols/configuration:** Legacy bus ops (`VIRTIO_PCI_*`), endianness handling for pre-1.0, common virtqueue setup/cleanup, `qvirtio_pci_init_from_pcidev()` choosing modern then legacy.
- **Dependencies:** PCI/qtest helpers, vring allocator, modern probe module, virtio headers.
- **Integration role:** Base superclass behavior for all `virtio-*-pci` libqos nodes.
- **Risks / study notes:** MSI-X paths rely on guest memory doorbell values and masking semantics; subtle endian handling is critical for legacy big-endian guests.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/virtio-pci.h`
- **Purpose:** Defines core virtio PCI device/queue structs and shared helper API.
- **Important symbols/configuration:** `QVirtioPCIDevice`, `QVirtioPCIMSIXOps`, `QVirtQueuePCI`, setup/teardown and MSI-X APIs.
- **Dependencies:** virtio core, PCI, qgraph.
- **Integration role:** Central interface consumed by virtually all virtio PCI-specific wrappers.
- **Risks / study notes:** Struct fields support both legacy and modern layouts; callers must initialize through provided init functions, not ad-hoc.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/virtio-rng.c`
- **Purpose:** Registers virtio-rng graph nodes for device and PCI variants.
- **Important symbols/configuration:** Standard `get_driver` mapping exposing `"virtio-rng"`/`"virtio"` and PCI `"pci-device"`.
- **Dependencies:** qgraph and virtio-pci utilities.
- **Integration role:** Enables RNG tests to instantiate virtio RNG transports uniformly.
- **Risks / study notes:** Minimal wrapper only; no entropy-request helpers included.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/virtio-rng.h`
- **Purpose:** Struct declarations for virtio-rng wrapper types.
- **Important symbols/configuration:** base `QVirtioRng` + PCI/device containers.
- **Dependencies:** qgraph/virtio/virtio-pci.
- **Integration role:** Shared typing for node creation and tests.
- **Risks / study notes:** No extra state beyond `vdev`.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/virtio-scmi.c`
- **Purpose:** Registers vhost-user SCMI nodes and handles simple virtio queue setup/cleanup (2 queues).
- **Important symbols/configuration:** Node opts include `chardev=chr-vhost-user-test`, mmio path sets `virtio-mmio.force-legacy=false`.
- **Dependencies:** qvirtio/qvirtqueue, virtio-pci, qgraph.
- **Integration role:** Test harness entry point for vhost-user SCMI backend interaction.
- **Risks / study notes:** Same structural constraints as virtio-gpio (global allocator, fixed queue count, external chardev dependency).

## `sources/virtualization-containers/qemu/tests/qtest/libqos/virtio-scmi.h`
- **Purpose:** Declares wrapper structs for vhost-user SCMI nodes.
- **Important symbols/configuration:** `QVhostUserSCMI` with queue array pointer.
- **Dependencies:** virtio and virtio-pci definitions.
- **Integration role:** Type contract for SCMI test-node implementation.
- **Risks / study notes:** Queue ownership/cleanup discipline required.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/virtio-scsi.c`
- **Purpose:** Registers virtio-scsi nodes for device/PCI and injects baseline backend disk/cmdline requirements.
- **Important symbols/configuration:** `before_cmd_line` adds `-drive ... null-co://`, `after_cmd_line` attaches `scsi-hd`, device id `vs0`.
- **Dependencies:** virtio-pci base helpers, virtio IDs, qgraph edge options.
- **Integration role:** Provides `"virtio-scsi"` (and PCI/virtio for PCI variant) graph interfaces with test-ready default storage wiring.
- **Risks / study notes:** Built-in command-line side effects can interact with test-specific storage topology.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/virtio-scsi.h`
- **Purpose:** Struct declarations for virtio-scsi wrappers.
- **Important symbols/configuration:** base `QVirtioSCSI` plus PCI/device containers.
- **Dependencies:** qgraph/virtio/virtio-pci.
- **Integration role:** Shared types for scsi node implementation/tests.
- **Risks / study notes:** No queue/state helpers beyond base `vdev`.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/virtio-serial.c`
- **Purpose:** Registers virtio-serial nodes (device and PCI) in qgraph.
- **Important symbols/configuration:** Uses id `vser0`, PCI slot `04.0`, exposes `"virtio-serial"` plus `"virtio"`/`"pci-device"` where relevant.
- **Dependencies:** virtio-pci init and qgraph registration APIs.
- **Integration role:** Graph glue for virtio-serial test composition.
- **Risks / study notes:** Thin wrapper only; channel/port semantics are handled elsewhere.

## `sources/virtualization-containers/qemu/tests/qtest/libqos/virtio-serial.h`
- **Purpose:** Declares wrapper structs for virtio-serial.
- **Important symbols/configuration:** `QVirtioSerial`, `QVirtioSerialPCI`, `QVirtioSerialDevice`.
- **Dependencies:** qgraph, virtio, virtio-pci.
- **Integration role:** Type definitions used by registration and tests.
- **Risks / study notes:** No additional config/state beyond base `vdev`.

