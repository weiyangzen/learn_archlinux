# Research: sources/virtualization-containers/qemu/hw/pci-host/xilinx-pcie.c

Source group: `group-036303-08f76c4ddbe6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/pci-host/q35.c`
- **Purpose**: Implements Q35/ICH9 host bridge emulation for x86 (`TYPE_Q35_HOST_DEVICE`) plus the MCH PCI function at `00:00.0` (`TYPE_MCH_PCI_DEVICE`), including PCI config access, MMCONFIG, PAM, SMRAM/TSEG behavior, and migration hooks.
- **Important symbols/configuration**:
  - Host setup: `q35_host_realize()`, `q35_host_initfn()`, `q35_host_props[]`.
  - 64-bit PCI hole logic: `q35_host_get_pci_hole64_start_value()`, `q35_host_get_pci_hole64_end()`, prop `x-pci-hole64-fix`.
  - MCH register handlers: `mch_update_pciexbar()`, `mch_update_pam()`, `mch_update_smram()`, `mch_update_ext_tseg_mbytes()`, `mch_update_smbase_smram()`.
  - Defaults/props: `PCIE_HOST_MCFG_BASE`, `PCI_HOST_PROP_PCI_HOLE64_SIZE`, `extended-tseg-mbytes`, `smbase-smram`.
- **Dependencies & integration role**:
  - Depends on QOM device model, PCI host core, memory regions/aliases, migration (`vmstate_mch`), and x86 platform helpers like `pc_pci_hole64_start()`, `IO_APIC_DEFAULT_ADDRESS`.
  - Central chipset component for `pc-q35` machine memory map and firmware-visible host bridge registers.
- **Risks**:
  - SMRAM/TSEG logic is stateful and lock-sensitive (`wmask` changes), easy to break with reset/migration ordering bugs.
  - 64-bit hole fixup can alter guest-visible resource windows; compatibility-sensitive.
  - Uses QEMU-specific hacks (`smbase_blackhole`) that may diverge from hardware behavior.
- **Study notes**:
  - Trace register lifecycles: reset → guest writes → `mch_update*()` recomputation.
  - Verify post-migration invariants via `mch_post_load()` and `mch_update()`.

---

### `sources/virtualization-containers/qemu/hw/pci-host/raven.c`
- **Purpose**: Emulates Motorola Raven PReP PCI host bridge and its address/IRQ topology.
- **Important symbols/configuration**:
  - Address transforms: `raven_idsel_to_addr()`, `raven_io_address()`.
  - Non-contiguous I/O mapping toggle via GPIO: `raven_change_gpio()`, field `contiguous_map`.
  - IRQ aggregation through OR-IRQ (`TYPE_OR_IRQ`) per PReP routing requirement.
  - Bus-master address space split (`bm`) with aliases for PCI memory and system RAM.
- **Dependencies & integration role**:
  - Integrates with PCI core, ISA PIC (`pic_read_irq(isa_pic)`), sysbus MMIO, and `pci_setup_iommu()` returning `bm_as`.
  - Supplies root bus plus host-facing config/MMCFG/intack regions for PReP machines.
- **Risks**:
  - Re-entrancy caveat explicitly handled (`disable_reentrancy_guard`); regressions here could deadlock or recurse.
  - Endianness switching is marked FIXME in I/O path.
  - Non-contiguous I/O decode is nontrivial and fragile for guest compatibility.
- **Study notes**:
  - Validate config path (`0xcf8/0xcfc`) vs MMCFG behavior.
  - Confirm IRQ fan-in behavior matches spec assumptions (all PCI IRQs via IRQ15).

---

### `sources/virtualization-containers/qemu/hw/pci-host/remote.c`
- **Purpose**: Minimal “fake” PCIe host for multi-process QEMU devices; guest does not directly see host bridge registers.
- **Important symbols/configuration**:
  - `remote_pcihost_realize()` creates root bus `"remote-pci"` from provided memory regions (`mr_pci_mem`, `mr_sys_io`).
  - `root_bus_path` fixed to `"0000:00"`.
- **Dependencies & integration role**:
  - Depends on PCI/PCIe host abstractions and remote host state definition (`remote.h`).
  - Acts as infrastructure container so remote process devices can attach to a valid PCI bus model.
- **Risks**:
  - Intentionally sparse; correctness depends on external wiring of memory regions and process boundaries.
  - Easy to misuse if treated as hardware-faithful host bridge.
- **Study notes**:
  - Review call sites creating `TYPE_REMOTE_PCIHOST` to understand lifecycle and cross-process plumbing.

---

### `sources/virtualization-containers/qemu/hw/pci-host/sabre.c`
- **Purpose**: Emulates UltraSPARC Sabre PBM PCI host, including interrupt controller behavior, reset control, PCI config access, and APB/Simba bridges.
- **Important symbols/configuration**:
  - IRQ engine: `sabre_set_request()`, `sabre_check_irqs()`, `sabre_clear_request()`, `pci_sabre_set_irq()`.
  - Config MMIO handlers: `sabre_config_read/write()` with address-range-based register semantics.
  - Reset control bits: `POR`, `SOFT_POR`, `SOFT_XIR`, masks.
  - IOMMU hookup: `sabre_iommu_ops`.
- **Dependencies & integration role**:
  - Integrates with Sun4u IOMMU (`iommu` link), Simba PCI bridges (`bridgeA`, `bridgeB`), system reset API, trace events.
  - Core host bridge for SPARC machine PCI + OBIO interrupt routing.
- **Risks**:
  - Interrupt request bookkeeping is edge-sensitive; missed clear/resubmit logic could stall interrupt delivery.
  - Many register blocks are partially stubbed (“not implemented yet”), potential guest expectation gaps.
  - Big-endian host config region vs little-endian PCI config path requires careful testing.
- **Study notes**:
  - Follow `sabre_init()` defaults and `sabre_reset()` side effects on onboard bridge IO enable.
  - Use tracepoints in `trace-events` for IRQ/config debugging.

---

### `sources/virtualization-containers/qemu/hw/pci-host/sh_pci.c`
- **Purpose**: Emulates SuperH SH7751R on-chip PCI controller and host bridge.
- **Important symbols/configuration**:
  - Register block access: `sh_pci_reg_read/write()` (`par`, `mbr`, `iobr`, config/data at `0x220`).
  - ISA alias window retargeting via `memory_region_set_alias_offset()` when `iobr` changes.
  - IRQ map is slot-based: `sh_pci_map_irq()` returns `PCI_SLOT(devfn)`.
- **Dependencies & integration role**:
  - Uses SH platform headers, PCI host core, sysbus MMIO/IRQ.
  - Creates root bus and a host PCI device `"sh_pci_host"` at `00:00.0`.
- **Risks**:
  - Register access only supports 32-bit aligned operations; guest assumptions outside this may fail.
  - Bitmasking of `mbr/iobr` hard-codes behavior; incorrect values could silently remap ISA window.
- **Study notes**:
  - Track how `par` is written before config data accesses; this mirrors indexed config mechanism.

---

### `sources/virtualization-containers/qemu/hw/pci-host/trace-events`
- **Purpose**: Declares tracepoints for multiple PCI host implementations in this directory.
- **Important symbols/configuration**:
  - Per-file events (notably `sabre_*`, `unin_*`, plus others like `aspeed_pcie_*`, `gt64120_*`).
  - Format strings expose key runtime fields: addr, value, irq level, map decisions.
- **Dependencies & integration role**:
  - Consumed by QEMU tracing infrastructure to generate `trace/trace-hw_pci_host.h`.
  - Primary low-overhead observability surface for host bridge debug.
- **Risks**:
  - Typos/format mismatch can break trace generation or produce misleading telemetry.
  - Event naming stability matters for tooling/scripts.
- **Study notes**:
  - Correlate events with call sites in each host file; useful for migration/reset/IRQ race analysis.

---

### `sources/virtualization-containers/qemu/hw/pci-host/trace.h`
- **Purpose**: Thin include wrapper for generated trace header in this module.
- **Important symbols/configuration**:
  - `#include "trace/trace-hw_pci_host.h"`.
- **Dependencies & integration role**:
  - Binds compiled source files to generated trace stubs from `trace-events`.
- **Risks**:
  - Build/order issues if trace generation is misconfigured.
- **Study notes**:
  - No logic here; value is in build-system wiring and generated artifacts.

---

### `sources/virtualization-containers/qemu/hw/pci-host/uninorth.c`
- **Purpose**: Emulates Apple UniNorth/U3 host bridges (main PCI, AGP, internal PCI) and a minimal UniN sysbus device for Mac99/newer PowerPC machines.
- **Important symbols/configuration**:
  - IRQ swizzle/map: `pci_unin_map_irq()`, `pci_unin_set_irq()`.
  - Config-space address translation logic: `unin_get_config_reg()` (CFA0/CFA1/OpenBIOS hack handling).
  - Variant init/realize paths: `pci_unin_main_*`, `pci_unin_agp_*`, `pci_u3_agp_*`, `pci_unin_internal_*`.
  - OFW integration: `ofw-addr` property and `explicit_ofw_unit_address`.
- **Dependencies & integration role**:
  - Uses PCI host core, sysbus MMIO, unassigned IO ops, OpenFirmware-oriented addressing semantics.
  - Defines both host-facing bridge devices and PCI-facing host-bridge functions (`uni-north-pci`, `u3-agp`, etc.).
- **Risks**:
  - Config-register translation is compatibility-critical; small logic change can break firmware/guest access patterns.
  - Multiple near-duplicate variants increase drift risk.
  - Endianness differences (big-endian unin register block vs little-endian PCI config data).
- **Study notes**:
  - Compare hole aliases (`0x10000000` vs `0x70000000`) across variants.
  - Tracepoints (`unin_*`) are key for diagnosing config access translation.

---

### `sources/virtualization-containers/qemu/hw/pci-host/versatile.c`
- **Purpose**: Emulates ARM Versatile/RealView PCI host controller, including control regs, PCI config windows, IRQ swizzling, and migration state.
- **Important symbols/configuration**:
  - Window mapping via `imap[]`: `pci_vpb_update_window()` with differing RealView vs Versatile semantics.
  - IRQ compatibility state machine: `PCI_VPB_IRQMAP_ASSUME_OK/BROKEN/FORCE_OK`, autodetection in `pci_vpb_config_write()`, helper `pci_vpb_broken_irq()`.
  - Properties: `broken-irq-mapping`.
  - VM state: `pci_vpb_vmstate` with post-load remap refresh.
- **Dependencies & integration role**:
  - Builds internal `PCIBus` + synthetic host `PCIDevice`, exposes multiple sysbus MMIO regions for control/config/io/mem windows.
  - Critical compatibility layer for old Linux kernel IRQ behavior.
- **Risks**:
  - Autodetection heuristic can misclassify and lock behavior for VM lifetime.
  - Mapping semantics diverge by board type (`realview` flag + window size overrides).
  - Alias window updates must stay in sync after migration/reset.
- **Study notes**:
  - Test matrix should include old/new kernels and both Versatile + RealView board types.
  - Focus on first writes to `PCI_INTERRUPT_LINE`, which decide mapping mode.

---

### `sources/virtualization-containers/qemu/hw/pci-host/xen_igd_pt.c`
- **Purpose**: Specialized i440fx host bridge variant for Xen Intel IGD passthrough; mirrors selected host bridge config fields from host machine.
- **Important symbols/configuration**:
  - Whitelist table `igd_host_bridge_infos[]` of copied config offsets/lengths.
  - Host read path: `host_pci_config_read()` reading `/sys/bus/pci/devices/0000:00:00.0/config`.
  - Realize hook: `igd_pt_i440fx_realize()` writes fetched values into emulated device config.
- **Dependencies & integration role**:
  - Extends `TYPE_I440FX_PCI_DEVICE`, relies on host Linux sysfs PCI config access and error propagation.
  - Bridges guest-visible host bridge identity/settings needed by IGD passthrough paths.
- **Risks**:
  - Host-dependent behavior: fails if sysfs path unavailable or permissions insufficient.
  - Limited whitelist may miss platform-specific fields needed by some IGD generations.
  - Reads from real host at runtime can reduce portability/reproducibility.
- **Study notes**:
  - Verify exact offsets used by guest graphics stack for target IGD generation.
  - Ensure error paths surface clear diagnostics.

---

### `sources/virtualization-containers/qemu/hw/pci-host/xilinx-pcie.c`
- **Purpose**: Emulates Xilinx AXI PCIe host controller and root port behavior, including config/MMCFG, MMIO window enable, and interrupt FIFO/mask logic.
- **Important symbols/configuration**:
  - Root cfg regs: `ROOTCFG_*` enums (`INTDEC`, `INTMASK`, `RPSCR`, `RPIFR1/2`, etc.).
  - Interrupt pipeline: `xilinx_pcie_queue_intr()`, `xilinx_pcie_update_intr()`, `xilinx_pcie_set_irq()`.
  - Host properties: `bus_nr`, `cfg_base`, `cfg_size`, `mmio_base`, `mmio_size`, `link_up`.
  - Root config overrides: `xilinx_pcie_root_config_read/write()`.
- **Dependencies & integration role**:
  - Uses `TYPE_PCIE_HOST_BRIDGE`, `pcie_host_mmcfg_init()`, PCI bridge helpers, sysbus MMIO, GPIO interrupt out.
  - Creates root PCI bridge child (`TYPE_XILINX_PCIE_ROOT`) at `00:00.0`.
- **Risks**:
  - Interrupt FIFO overflow handling sets status but may drop events; guest driver robustness required.
  - MMIO visibility gated by bridge-enable bit; mis-sequencing can look like device disappearance.
  - Root cfg emulation is partial and model-specific.
- **Study notes**:
  - Validate driver expectations around `RPSCR` empty/not-empty semantics and FIFO pop-on-write behavior.
  - Check memory base/limit programming in root realize for window correctness.

