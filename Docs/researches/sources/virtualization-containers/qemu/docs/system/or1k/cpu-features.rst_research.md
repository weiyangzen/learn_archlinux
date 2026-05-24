# Research: sources/virtualization-containers/qemu/docs/system/or1k/cpu-features.rst

Source group: `group-036183-b391ab9d5f61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/docs/system/or1k/cpu-features.rst`
- **Purpose:** Lists default CPU-level features exposed by QEMU’s OpenRISC emulation and how to confirm them.
- **Important symbols/configuration:** `UPR` (Unit Presence Register) and `CPUCFGR` (CPU Configuration Register) are the documented verification points; built-ins include Shadow GPRs, 128-entry 1-way MMU TLB, PM, PIC, Tick Timer.
- **Dependencies:** Depends on OpenRISC register model visibility in guest software/debug tooling.
- **Integration role:** Baseline capability reference used by OS bring-up and low-level debugging to confirm emulated CPU units.
- **Risks:** Very high-level; no per-feature caveats, revision differences, or behavior limits are documented here.
- **Study notes:** Cross-check register bit definitions and expected values against OpenRISC spec and QEMU OpenRISC CPU implementation for exact feature semantics.

## `sources/virtualization-containers/qemu/docs/system/or1k/emulation.rst`
- **Purpose:** Defines the scope of OpenRISC CPU ISA support in QEMU TCG.
- **Important symbols/configuration:** Targets `or1200`; instruction subset coverage includes `ORBIS32` and `ORFPX32`; “most” Class II optional instructions are supported.
- **Dependencies:** QEMU TCG backend for OpenRISC; external OpenRISC architecture manual for full ISA details.
- **Integration role:** Compatibility contract for what guest binaries/instruction usage should run under QEMU.
- **Risks:** “Most Class II” is non-exhaustive and can hide unsupported edge instructions; docs defer specifics to external architecture reference.
- **Study notes:** Build a concrete supported/unsupported instruction matrix from implementation/tests before relying on optional instruction-heavy workloads.

## `sources/virtualization-containers/qemu/docs/system/or1k/or1k-sim.rst`
- **Purpose:** Documents the `or1k-sim` machine model (Or1ksim-style standard OpenRISC SoC) and guest boot flow.
- **Important symbols/configuration:** Machine `-M or1k-sim`, CPU example `-cpu or1220`, devices (16550A UART, ETHOC, SMP via `ompic`), Linux defconfigs (`or1ksim_defconfig`, `simple_smp_defconfig`), DTB pointer passed in register `r3`.
- **Dependencies:** `qemu-system-or1k`, compatible Linux OpenRISC kernel/initrd, guest DTB parsing at boot.
- **Integration role:** Reference platform for realistic OpenRISC board emulation and SMP/network-capable guest testing.
- **Risks:** Device support list is limited; success depends on guest kernel config matching documented drivers/SoC expectations.
- **Study notes:** Verify generated DTB contents and SMP interrupt controller wiring when debugging boot or multicore issues.

## `sources/virtualization-containers/qemu/docs/system/or1k/virt.rst`
- **Purpose:** Describes the generic `virt` OpenRISC platform intended for VM use rather than hardware-faithful emulation.
- **Important symbols/configuration:** `-M virt` conceptually; supports PCI/PCIe, 8 virtio-mmio transports, UART, Goldfish RTC, SiFive test device, SMP via `ompic`; Linux `virt_defconfig`; DTB pointer in `r3`.
- **Dependencies:** Virtio-capable guest kernel, QEMU device model stack (virtio/mmio/PCI), DTB-driven guest hardware discovery.
- **Integration role:** Preferred machine for practical Linux guest runs where portability and virtual-device support matter more than board quirks.
- **Risks:** Boot example appears inconsistent (`-M or1k-sim` inside `virt` doc), which can mislead users; docs do not enumerate exact virtio-mmio address/IRQ layout here.
- **Study notes:** Confirm intended launch command for `virt` machine and validate device tree-described topology for virtio and PCI paths.

