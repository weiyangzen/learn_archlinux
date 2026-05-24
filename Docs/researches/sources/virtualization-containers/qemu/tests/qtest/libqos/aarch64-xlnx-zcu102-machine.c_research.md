# Research: sources/virtualization-containers/qemu/tests/qtest/libqos/aarch64-xlnx-zcu102-machine.c

Source group: `group-036898-ad76b134aa02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/aarch64-xlnx-zcu102-machine.c`
- **Purpose:** Registers libqos machine node `aarch64/xlnx-zcu102` with guest RAM allocator and one memory-mapped SDHCI device.
- **Key symbols/config:** `XLNX_ZCU102_RAM_ADDR/SIZE`, `ARM_PAGE_SIZE`, `qos_init_sdhci_mm(..., 0xff160000, QSDHCIProperties{...})`.
- **Dependencies:** `libqtest`, `libqos-malloc`, `qgraph`, `sdhci`.
- **Integration role:** Supplies `"memory"` driver interface and `"generic-sdhci"` contained device for qgraph path construction.
- **Risks:** Hard-coded MMIO base/capability register assumptions tied to board model and QEMU device behavior.
- **Study notes:** Pattern matches other machine wrappers; useful reference for adding new board nodes.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/ahci.c`
- **Purpose:** Full AHCI qtest helper/driver: PCI discovery, HBA/port init, command construction/issue/verification, ATAPI helpers.
- **Key symbols/config:** `AHCICommandProp` table, `AHCICommand`, `ahci_hba_enable`, `ahci_exec`, `ahci_command_*`, error/interrupt checks.
- **Dependencies:** `ahci.h`, PCI helpers (`pci-pc.h`, `pci.h` path), qtest memory/QMP APIs, endianness helpers.
- **Integration role:** Core storage test abstraction for AHCI-backed tests on PC-like machines.
- **Risks:** Many `g_assert*` hard-fail paths; polling/waits (`usleep`) and device-model assumptions can cause flaky failures on timing/model changes.
- **Study notes:** Command lifecycle is cleanly layered: create/adjust/commit/issue/wait/verify/free.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/ahci.h`
- **Purpose:** AHCI public test API and register/bitfield definitions.
- **Key symbols/config:** AHCI/HBA register macros, FIS/command structs, `AHCIQState`, `AHCIOpts`, helper inlines for MMIO/port register access.
- **Dependencies:** `libqos.h`, `pci.h`, `malloc-pc.h`.
- **Integration role:** Contract header for AHCI test code and any callers building AHCI commands.
- **Risks:** Very large macro surface; misuse of bit masks or offsets can silently break tests.
- **Study notes:** Header codifies much of AHCI 1.3 model semantics used by `ahci.c`.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/arm-imx25-pdk-machine.c`
- **Purpose:** Registers `arm/imx25-pdk` machine with RAM allocator and i.MX I2C controller object.
- **Key symbols/config:** RAM range `0x80000000..0x88000000`, I2C base `0x43f80000`, edge option `bus=i2c-bus.0`.
- **Dependencies:** `libqos-malloc`, `qgraph`, `i2c`, `hw/i2c/imx_i2c.h`.
- **Integration role:** Provides `"memory"` and contains `TYPE_IMX_I2C` for I2C-based tests.
- **Risks:** Board-specific bus wiring (`extra_device_opts`) must match machine topology.
- **Study notes:** Good example of using `QOSGraphEdgeOptions` for bus attachment.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/arm-raspi2-machine.c`
- **Purpose:** Registers `arm/raspi2b` machine with allocator and SDHCI device.
- **Key symbols/config:** RAM allocator skips first 1 MiB; SDHCI MMIO `0x3f300000`, version 3, baseclock 52.
- **Dependencies:** `sdhci`, `qgraph`, allocator infra.
- **Integration role:** Enables generic SDHCI tests on Raspberry Pi 2 machine path.
- **Risks:** Capability register constants may drift from model behavior.
- **Study notes:** Same boilerplate as other ARM machine wrappers.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/arm-sabrelite-machine.c`
- **Purpose:** Registers `arm/sabrelite` with RAM allocator and SDHCI.
- **Key symbols/config:** RAM `0x10000000..0x30000000`; SDHCI at `0x02190000`.
- **Dependencies:** `sdhci`, `qgraph`, allocator.
- **Integration role:** Provides `"generic-sdhci"` child for this machine.
- **Risks:** Fixed MMIO/capability values assume stable sabrelite device model.
- **Study notes:** Straightforward board adapter.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/arm-smdkc210-machine.c`
- **Purpose:** Registers `arm/smdkc210` with RAM allocator and SDHCI.
- **Key symbols/config:** RAM start `0x40000000`, size `0x40000000`; SDHCI v2 at `0x12510000`.
- **Dependencies:** same machine-wrapper stack.
- **Integration role:** Exposes memory + SDHCI node in qgraph.
- **Risks:** 64-bit constants and capability assumptions must match emulated SoC.
- **Study notes:** Another template variant for board-specific constants.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/arm-virt-machine.c`
- **Purpose:** Registers ARM/AArch64 `virt` machine nodes with virtio-mmio and generic PCI host bridge.
- **Key symbols/config:** RAM `0x40000000..+0x20000000`, virtio-mmio base `0x0A003E00`, size `0x200`; aarch64 node adds `-cpu max`.
- **Dependencies:** `virtio-mmio`, `generic-pcihost`, `qgraph`.
- **Integration role:** Bridge node for both MMIO virtio and PCI test paths on virt machines.
- **Risks:** Static virtio MMIO address may not cover all configs.
- **Study notes:** Demonstrates multi-device machine node (`get_device` returns by name).

### `sources/virtualization-containers/qemu/tests/qtest/libqos/arm-xilinx-zynq-a9-machine.c`
- **Purpose:** Registers `arm/xilinx-zynq-a9` with allocator and SDHCI.
- **Key symbols/config:** RAM starts at 0 with 1 MiB offset for alloc start; SDHCI base `0xe0100000`.
- **Dependencies:** `sdhci`, `qgraph`, allocator.
- **Integration role:** Supplies `"generic-sdhci"` interface for Zynq A9 tests.
- **Risks:** Datasheet-derived caps can diverge from emulation implementation.
- **Study notes:** Mirrors zcu102 pattern for another Xilinx board.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/e1000e.c`
- **Purpose:** libqos PCI driver for Intel e1000e NIC tests.
- **Key symbols/config:** `E1000E_IVAR_TEST_CFG`, ring setup length `0x1000`, start/reset/MSI-X init path, TX/RX ring push helpers.
- **Dependencies:** `e1000e.h`, PCI APIs, qtest memory/clock APIs, Intel reg headers.
- **Integration role:** qgraph driver node `"e1000e"` consuming `"pci-bus"` and producing `"e1000e-if"`/`"pci-device"`.
- **Risks:** Requires external `-netdev socket,id=hs0` (explicit FIXME); aggressive assertions/timeouts.
- **Study notes:** Shares structure with `igb.c`; useful to compare register programming differences.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/e1000e.h`
- **Purpose:** Public structures/helpers for e1000e/igb-style ring manipulation.
- **Key symbols/config:** `QE1000E`, `QE1000E_PCI`, MSI-X message IDs, inline `e1000e_macreg_read/write`.
- **Dependencies:** `qgraph`, `pci`.
- **Integration role:** Common interface used by `e1000e.c` and reused by `igb.c`.
- **Risks:** Minimal abstraction; callers must know exact register semantics.
- **Study notes:** Intentional lightweight wrapper around PCI BAR access.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/fw_cfg.c`
- **Purpose:** fw_cfg access helpers (I/O and MMIO), including DMA-based file read/write support.
- **Key symbols/config:** `qfw_cfg_get_*`, `qfw_cfg_get_file`, `qfw_cfg_read_file`, `qfw_cfg_write_file`, `find_pdir_entry`, DMA transfer logic.
- **Dependencies:** `fw_cfg.h`, qtest I/O/mem APIs, `hw/nvram/fw_cfg.h`, guest allocator.
- **Integration role:** Used by alloc init and tests that inspect firmware-provided blobs.
- **Risks:** DMA path assumes proper allocator init and fw_cfg DMA capability; asserts on misuse.
- **Study notes:** Distinguishes non-DMA “get file slice” from DMA read/write API with stricter preconditions.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/fw_cfg.h`
- **Purpose:** fw_cfg API and `QFWCFG` abstraction definition.
- **Key symbols/config:** function pointers `select/read`, init/uninit for MMIO/IO, `pc_fw_cfg_init()` convenience on port `0x510`.
- **Dependencies:** `libqtest`, `libqos`.
- **Integration role:** Shared header for platform allocators and tests needing fw_cfg.
- **Risks:** Caller must pick correct transport (MMIO vs I/O) per machine.
- **Study notes:** Clean split: transport-specific init, transport-agnostic get/read/write helpers.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/generic-pcihost.c`
- **Purpose:** Generic PCI host/bus implementation (PIO/MMIO/config via ECAM) for non-PC machines.
- **Key symbols/config:** `qpci_init_generic`, hard-coded defaults (`gpex_pio_base`, ECAM base, mmio/pio windows), config read/write through `ecam_alloc_ptr`.
- **Dependencies:** `generic-pcihost.h`, `libqtest`, `qgraph`, endianness helpers.
- **Integration role:** Backbone PCI bus driver for ARM virt, LoongArch virt, etc.
- **Risks:** Address window constants are platform assumptions; incorrect overrides break device enumeration.
- **Study notes:** LoongArch machine explicitly overrides these defaults.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/generic-pcihost.h`
- **Purpose:** Declarations for generic PCI bus/host objects.
- **Key symbols/config:** `QGenericPCIBus`, `QGenericPCIHost`, `qpci_init_generic`, `qos_create_generic_pcihost`.
- **Dependencies:** `pci.h`, allocator, qgraph.
- **Integration role:** Interface consumed by machine wrappers.
- **Risks:** Small API surface; correct lifecycle/ownership stays with machine object.
- **Study notes:** Struct embeds both graph object and bus state.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/i2c-imx.c`
- **Purpose:** i.MX I2C adapter implementation for qtest bus operations.
- **Key symbols/config:** `imx_i2c_send/recv`, register sequencing with `I2CR/I2SR/I2DR`, interrupt-ack and ACK/NACK checks.
- **Dependencies:** `i2c.h`, `hw/i2c/imx_i2c.h`, qtest MMIO API.
- **Integration role:** Driver node `TYPE_IMX_I2C` producing `"i2c-bus"`.
- **Risks:** Strict status bit assertions; sensitive to controller timing/model behavior.
- **Study notes:** Good reference for protocol-level scripted MMIO transactions.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/i2c-omap.c`
- **Purpose:** OMAP I2C adapter backend for generic I2C helper API.
- **Key symbols/config:** OMAP register offsets, `omap_i2c_send/recv`, `omap_i2c_start_hw` signature check (`REV == 0x34`).
- **Dependencies:** `i2c.h`, qtest MMIO API.
- **Integration role:** Registers `"omap_i2c"` driver producing `"i2c-bus"`.
- **Risks:** Assumes specific revision and controller behavior; no retry paths.
- **Study notes:** Uses 16-bit data register access and packed transfer behavior.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/i2c.c`
- **Purpose:** Generic I2C convenience helpers (send/recv, register read/write, device object creation).
- **Key symbols/config:** `qi2c_send/recv`, `i2c_get8/get16`, `i2c_set8/set16`, `i2c_device_create`.
- **Dependencies:** `i2c.h`, qtest base.
- **Integration role:** Shared utility layer used by concrete adapters and tests.
- **Risks:** Allocates temp buffer on writes; assumes bus callbacks are valid.
- **Study notes:** Thin wrapper; transport logic lives in adapter-specific files.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/i2c.h`
- **Purpose:** I2C adapter/device abstractions and API declarations.
- **Key symbols/config:** `I2CAdapter` function pointers, `QI2CDevice`, address structs, adapter structs for OMAP/i.MX.
- **Dependencies:** `libqtest`, `qgraph`.
- **Integration role:** Common type contract across I2C libs and machine drivers.
- **Risks:** No generic “i2c-device” interface; tests rely on concrete `QI2CDevice`.
- **Study notes:** Comment explains why `QI2CDevice` embeds `QOSGraphObject` directly.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/igb.c`
- **Purpose:** libqos driver for Intel igb (82576) NIC, structurally parallel to e1000e.
- **Key symbols/config:** `IGB_IVAR_TEST_CFG`, link setup via MDIC write and clock step, queue 0 ring programming, receive address config.
- **Dependencies:** igb/e1000 register headers, PCI/qtest APIs, `e1000e.h` shared structs/helpers.
- **Integration role:** qgraph driver `"igb"` consuming `"pci-bus"` and exposing `"igb-if"` plus `"pci-device"`.
- **Risks:** Also requires `-netdev socket,id=hs0`; timing-based link setup via `qtest_clock_step`.
- **Study notes:** Reuses QE1000E container type intentionally to share ring manipulation helpers.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/libqos-malloc.c`
- **Purpose:** Guest memory allocator implementation for libqos (free/used lists, page alignment, migration support).
- **Key symbols/config:** `guest_alloc/free`, `alloc_init/destroy`, `migrate_allocator`, `ALLOC_*` behaviors.
- **Dependencies:** `libqos-malloc.h`, GLib/QTAILQ, host utils.
- **Integration role:** Fundamental allocation service used by virtually all device helpers.
- **Risks:** Assertion-driven failure on corruption/OOM; address-space correctness relies on platform allocator init.
- **Study notes:** Simple first-fit with coalescing; supports leak detection/assert modes.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/libqos-malloc.h`
- **Purpose:** Allocator types/flags and public API.
- **Key symbols/config:** `QAllocOpts`, `QGuestAllocator`, `guest_alloc/free`, `alloc_init/destroy`, `migrate_allocator`.
- **Dependencies:** queue macros, qtest base types.
- **Integration role:** Included by most libqos modules to allocate guest buffers/tables.
- **Risks:** Caller must pass valid region bounds/page size.
- **Study notes:** Flags combine runtime diagnostics with strictness.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/libqos-pc.c`
- **Purpose:** PC-specific boot/shutdown wrappers using common `qtest_vboot` flow.
- **Key symbols/config:** `QOSOps` with `pc_alloc_init`, `qpci_new_pc`, `qpci_free_pc`; IRQ intercept on `"ioapic"` in `qtest_pc_boot`.
- **Dependencies:** `malloc-pc`, `pci-pc`, `libqos`.
- **Integration role:** Convenience entrypoint for PC qtests.
- **Risks:** Assumes IOAPIC intercept applies to target PC tests.
- **Study notes:** Thin adapter layer; core logic in `libqos.c`.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/libqos-pc.h`
- **Purpose:** Declares PC boot/shutdown wrappers.
- **Key symbols/config:** `qtest_pc_vboot`, `qtest_pc_boot`, `qtest_pc_shutdown`.
- **Dependencies:** `libqos.h`.
- **Integration role:** API surface for tests choosing PC environment.
- **Risks:** None beyond underlying implementations.
- **Study notes:** Standard `G_GNUC_PRINTF` annotations retained.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/libqos-spapr.c`
- **Purpose:** sPAPR-specific boot/shutdown wrappers.
- **Key symbols/config:** `QOSOps` with `spapr_alloc_init`, `qpci_new_spapr/free`.
- **Dependencies:** `malloc-spapr`, `pci-spapr`, `libqos`.
- **Integration role:** Entrypoint for Power pseries/sPAPR libqos tests.
- **Risks:** Inherits spapr PCI limitations (buggy MSI flag).
- **Study notes:** Similar to PC wrapper but without IOAPIC intercept behavior.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/libqos-spapr.h`
- **Purpose:** Declares sPAPR boot/shutdown wrappers.
- **Key symbols/config:** `qtest_spapr_vboot`, `qtest_spapr_boot`, `qtest_spapr_shutdown`.
- **Dependencies:** `libqos.h`.
- **Integration role:** Public API for spapr-oriented tests.
- **Risks:** None standalone.
- **Study notes:** Minimal header.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/libqos.c`
- **Purpose:** Core libqos runtime: boot helpers, shutdown, migration helper, misc utilities.
- **Key symbols/config:** `qtest_vboot/boot`, `qtest_common_shutdown`, `migrate`, `mkqcow2`, `prepare_blkdebug_script`, `generate_pattern`.
- **Dependencies:** `libqtest`, `libqos.h`, `pci.h`, QMP dict APIs.
- **Integration role:** Central lifecycle coordinator for all libqos tests.
- **Risks:** Migration path uses event/poll mix and asserts hard on unexpected statuses.
- **Study notes:** `migrate_allocator` handoff is key to preserving guest allocations across migration tests.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/libqos.h`
- **Purpose:** Core state/ops definitions and common APIs.
- **Key symbols/config:** `QOSOps`, `QOSState`, boot/shutdown helpers, `qmalloc/qfree` inlines.
- **Dependencies:** base qtest, PCI API, allocator API.
- **Integration role:** Shared root header for platform/device layers.
- **Risks:** Misconfigured `QOSOps` can produce partial runtime setup.
- **Study notes:** Distinguishes platform policy (`QOSOps`) from common engine (`libqos.c`).

### `sources/virtualization-containers/qemu/tests/qtest/libqos/loongarch-virt-machine.c`
- **Purpose:** Registers `loongarch64/virt` machine with allocator and generic PCI host, plus LoongArch-specific bus window config.
- **Key symbols/config:** RAM range `0x100000..0x10000000`; PCI PIO/ECAM/MMIO constants; machine arg `-cpu la464`.
- **Dependencies:** generic PCI host, allocator, qgraph.
- **Integration role:** Enables PCI-based test paths on LoongArch virt.
- **Risks:** Correctness depends on address window constants matching machine model.
- **Study notes:** Adds post-init bus reconfiguration hook unlike ARM virt file.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/malloc-pc.c`
- **Purpose:** PC allocator init using fw_cfg RAM size.
- **Key symbols/config:** Reads `FW_CFG_RAM_SIZE`; alloc region `[1MiB, min(ram_size, 0xE0000000))`.
- **Dependencies:** `fw_cfg`, allocator API, Linux fw_cfg header.
- **Integration role:** Platform-specific memory policy for PC tests.
- **Risks:** Assumes fw_cfg availability and conventional PC low-memory layout.
- **Study notes:** Explicitly avoids below-1MiB regions.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/malloc-pc.h`
- **Purpose:** Declares PC allocator init function.
- **Key symbols/config:** `pc_alloc_init`.
- **Dependencies:** allocator header.
- **Integration role:** Included by PC boot wrapper.
- **Risks:** None standalone.
- **Study notes:** Minimal API boundary.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/malloc-spapr.c`
- **Purpose:** sPAPR allocator init with fixed minimum memory layout assumptions.
- **Key symbols/config:** `SPAPR_MIN_SIZE 0x10000000`, start at 1MiB, page size 4096.
- **Dependencies:** allocator API.
- **Integration role:** Supplies allocator policy for sPAPR tests.
- **Risks:** Ignores runtime machine RAM sizing; assumes at least 256MB.
- **Study notes:** Simpler than PC due to known sPAPR constraints comment.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/malloc-spapr.h`
- **Purpose:** Declares sPAPR allocator init.
- **Key symbols/config:** `spapr_alloc_init`.
- **Dependencies:** allocator header.
- **Integration role:** Used by sPAPR wrappers/machines.
- **Risks:** None standalone.
- **Study notes:** Trivial declaration.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/meson.build`
- **Purpose:** Build manifest for static `libqos` and conditional source inclusion.
- **Key symbols/config:** `libqos_srcs`, conditionals for `virtfs`, `CONFIG_RISCV_IOMMU`, `CONFIG_VTD`, `CONFIG_TPCI200`.
- **Dependencies:** Meson variables `config_all_devices`, `genh`.
- **Integration role:** Defines compilation unit composition; links qgraph machines/drivers into test library.
- **Risks:** Missing new source in this file means dead code not built/tested.
- **Study notes:** Good checklist when adding new libqos module.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/pci-pc.c`
- **Purpose:** PC-specific PCI bus backend (config through 0xCF8/0xCFC, PIO via in/out).
- **Key symbols/config:** accessor callbacks, alloc windows (`pio_alloc_ptr=0xc000`, `mmio_alloc_ptr=0xE0000000`), `qpci_unplug_acpi_device_test`.
- **Dependencies:** qtest I/O/mem APIs, PCI regs, qgraph.
- **Integration role:** Concrete `QPCIBus` implementation for x86 PC tests.
- **Risks:** Legacy config mechanism assumptions; fixed windows may conflict with unusual machine configs.
- **Study notes:** ACPI hot-unplug helper couples QMP `device_del` with eject register poke.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/pci-pc.h`
- **Purpose:** Declarations/types for PC PCI bus wrapper.
- **Key symbols/config:** `QPCIBusPC`, `qpci_init_pc`, `qpci_new_pc`, `qpci_free_pc`.
- **Dependencies:** generic PCI API, allocator, qgraph.
- **Integration role:** Consumed by PC platform wrapper and device helpers.
- **Risks:** None standalone.
- **Study notes:** `qpci_new_pc` returns embedded `QPCIBus*`.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/pci-spapr.c`
- **Purpose:** sPAPR PCI backend using RTAS for config space and endian-swapped data paths.
- **Key symbols/config:** bswap-based PIO accessors, `qrtas_ibm_{read,write}_pci_config`, fixed PHB windows/buid defaults.
- **Dependencies:** `rtas.h`, qtest APIs, PCI regs, qgraph.
- **Integration role:** Enables PCI tests on pseries machines through sPAPR host semantics.
- **Risks:** Hard-coded PHB location/window assumptions; marks MSI support buggy.
- **Study notes:** Explicit endian handling is the major distinction from PC/generic backends.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/pci-spapr.h`
- **Purpose:** Type definitions for sPAPR PCI bus/window model and API declarations.
- **Key symbols/config:** `QPCIWindow`, `QPCIBusSPAPR` fields (`buid`, pio/mmio windows).
- **Dependencies:** allocator, PCI API, qgraph.
- **Integration role:** Shared contract for spapr machine and PCI backend.
- **Risks:** Caller must keep window/base values coherent with machine.
- **Study notes:** Documents origin from `hw/pci-host/spapr.h`.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/pci.c`
- **Purpose:** Architecture-agnostic PCI utility layer (device scan/find/init, BAR mapping, MSI-X helpers, generic config/io wrappers, secondary-bus init).
- **Key symbols/config:** `qpci_device_foreach`, `qpci_iomap`, `qpci_msix_*`, `qpci_secondary_buses_init`, `qpci_device_enable`.
- **Dependencies:** `pci.h`, PCI core headers, qgraph.
- **Integration role:** Shared core used by all bus backends and drivers (ahci/e1000e/etc.).
- **Risks:** Heavy assertion behavior; `qpci_iounmap` is stub (`FIXME`), so resource lifecycle is partial.
- **Study notes:** BAR allocation uses bus-maintained alloc pointers; important for address-space planning.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/pci.h`
- **Purpose:** Public PCI abstraction types and API.
- **Key symbols/config:** `QPCIBus` callback vtable, `QPCIDevice`, `QPCIBar`, `QPCIAddress`, all helper prototypes.
- **Dependencies:** `libqtest`, `qgraph`.
- **Integration role:** Foundational interface every PCI-related libqos module uses.
- **Risks:** Backends must implement callbacks consistently (endianness, addressing).
- **Study notes:** `has_buggy_msi` and `not_hotpluggable` flags influence test behavior/skips.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/ppc64_pseries-machine.c`
- **Purpose:** Registers `ppc64/pseries` machine and nested `spapr-pci-host-bridge` node.
- **Key symbols/config:** Composite structs embedding `QPCIBusSPAPR`; `spapr_alloc_init`.
- **Dependencies:** `pci-spapr`, `malloc-spapr`, `qgraph`.
- **Integration role:** Connects machine -> bridge -> `pci-bus-spapr` edges in graph.
- **Risks:** Graph naming must stay aligned (`spapr-pci-host-bridge`).
- **Study notes:** Demonstrates multi-level contains chain via intermediate bridge node.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/qgraph.c`
- **Purpose:** Runtime graph engine for libqos nodes/edges/path discovery and object lifecycle.
- **Key symbols/config:** hash tables (`node_table`, `edge_table`), edge creation/options, DFS traversal (`qos_traverse_graph`), node registration APIs, availability propagation.
- **Dependencies:** `qgraph_internal.h`, `libqtest`, GLib hash/list, queue macros.
- **Integration role:** Central orchestrator turning registered machine/driver/test metadata into executable test paths.
- **Risks:** Uses fixed-size path stack (`QOS_PATH_MAX_ELEMENT_SIZE`); abort-heavy on graph inconsistencies.
- **Study notes:** Command-line composition is edge-aware (`before`, `extra_device_opts`, `after`).

### `sources/virtualization-containers/qemu/tests/qtest/libqos/qgraph.h`
- **Purpose:** Public qgraph API and core object/callback types.
- **Key symbols/config:** `QOSGraphObject` hooks (`get_driver/get_device/start_hw/destructor`), node/edge/test option structs, node creation and traversal APIs.
- **Dependencies:** `gmodule`, `qemu/module`, allocator.
- **Integration role:** Contract every libqos machine/driver registration file implements.
- **Risks:** Incorrect hook implementation breaks path allocation at runtime.
- **Study notes:** Rich doc comments explain intended graph semantics and edge option usage.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/qgraph_internal.h`
- **Purpose:** Internal qgraph node/edge type definitions and helper declarations (not for tests).
- **Key symbols/config:** `QOSEdgeType`, `QOSNodeType`, `QOSGraphNode` internals, debug print macros.
- **Dependencies:** `qgraph.h`.
- **Integration role:** Shared private contract for qgraph internals and related framework code.
- **Risks:** Internal-only; external inclusion would couple tests to unstable internals.
- **Study notes:** Clarifies machine name format requirement `<arch>/<machine>`.

### `sources/virtualization-containers/qemu/tests/qtest/libqos/qos-intel-iommu.c`
- **Purpose:** VT-d (Intel IOMMU) test helper for building translation structures and running DMA translation test cases.
- **Key symbols/config:** translation modes (legacy/scalable PT/translated/first-level), root/context/PASID builders, page table setup, register programming (`DMAR_RTADDR/GCMD/GSTS`), `qvtd_run_translation_case`.
- **Dependencies:** VT-d internal headers, PCI API, iommu testdev helper, qtest memory/register APIs.
- **Integration role:** Specialized module used by VT-d qtests to script deterministic IOVA->GPA behaviors.
- **Risks:** Highly spec/bitfield-sensitive; hard-coded table base constants and strict asserts can fail with model/spec changes.
- **Study notes:** Clearly separates build tables vs program registers vs run/validate DMA scenario.

