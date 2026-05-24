# Research: sources/virtualization-containers/qemu/docs/system/ppc/powermac.rst

Source group: `group-036184-ecf62a544ee4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/docs/system/ppc/amigang.rst`

- **Purpose**: Documents QEMU emulation for AmigaNG-oriented PPC boards (`amigaone`, `pegasos1`, `pegasos2`, `sam460ex`) with Linux-focused boot guidance.
- **Important symbols/config**:
  - Machine types: `-machine amigaone|pegasos1|pegasos2|sam460ex`
  - Firmware inputs: external ROMs for `amigaone`/Pegasos; bundled ROM for `sam460ex`
  - Notable device overrides: `-device ati-vga,model=rv100,romfile=...`, `-device VGA,romfile=""`
  - Optional persistent NVRAM/MTD usage (e.g., `-drive if=mtd,...` for `amigaone`)
- **Dependencies**:
  - External firmware binaries (Hyperion AmigaOne updater; Pegasos updater via archive)
  - Alternative VGA BIOS (`VGABIOS-lgpl-latest.bin`) due to firmware BIOS emulator limits
  - Guest media/images (Debian/PPC netinst, CruxPPC ISO, extracted kernel/initrd for VOF path)
- **Integration role**: Serves as board-specific operational doc bridging machine models, firmware provenance, and boot command lines for usable guest bring-up.
- **Risks/limitations**:
  - Firmware sources unavailable/lost for some boards; legal/redistribution constraints
  - `ati-vga` RV100 is incomplete (framebuffer only; no DRM/3D)
  - Some distro guidance is explicitly untested (Sam460ex alternatives)
  - Boot flows include manual firmware menu steps and long load times
- **Study notes**:
  - Compare firmware-heavy boot (`-bios`) vs VOF direct kernel boot on Pegasos.
  - Track chipset differences (`Articia S` vs `MV64361`) and guest implications.
  - Useful for legacy/retro PPC guest validation, not feature-complete graphics testing.

## FILE: `sources/virtualization-containers/qemu/docs/system/ppc/embedded.rst`

- **Purpose**: Index page for PPC embedded-family machine docs.
- **Important symbols/config**: Lists machine identifiers: `bamboo`, `mpc8544ds`, `ppce500`, `sam460ex`, `virtex-ml507`.
- **Dependencies**: Depends on per-machine documentation existing elsewhere; this file itself has no boot/runtime details.
- **Integration role**: Navigation anchor in QEMU docs taxonomy (quick mapping of embedded board names to doc pages).
- **Risks/limitations**:
  - Minimal content; no capability matrix, firmware notes, or constraints.
  - Possible drift risk if machine list changes elsewhere and index is not updated.
- **Study notes**: Treat as a table-of-contents artifact, not a technical reference.

## FILE: `sources/virtualization-containers/qemu/docs/system/ppc/powermac.rst`

- **Purpose**: Overview of legacy PowerMac machine emulation (`g3beige`, `mac99`) in `qemu-system-ppc`.
- **Important symbols/config**:
  - Machine types: `g3beige`, `mac99`
  - Peripheral set includes UniNorth/Grackle PCI bridge, PMAC IDE, NE2000, NVRAM, VIA-CUDA ADB input
  - Firmware: OpenBIOS (IEEE 1275/Open Firmware target)
- **Dependencies**:
  - OpenBIOS project for firmware implementation
  - QEMU PPC system emulator and built-in device models listed above
- **Integration role**: Baseline doc for old-world/new-world style PowerMac guest support and firmware expectations.
- **Risks/limitations**:
  - “Missing devices” section is unresolved (“To be identified”), signaling incomplete documentation and possible emulation gaps.
  - Sparse operational examples (no concrete boot command sequence).
- **Study notes**:
  - Cross-check with PREP (`40p`) docs to distinguish firmware/input/peripheral model differences.
  - Use as compatibility inventory, not as full setup guide.

## FILE: `sources/virtualization-containers/qemu/docs/system/ppc/powernv.rst`

- **Purpose**: Describes `powernv*` machines as bare-metal-style OpenPOWER/IBM Power platform emulation at skiboot/OPAL level.
- **Important symbols/config**:
  - Machine types: `powernv8`, `powernv9`, `powernv10`, `powernv11`
  - CPU/interrupt generations: POWER8/9/10/11 with XICS/XIVE/XIVE2
  - Firmware and storage concepts: `skiboot`, `skiroot`, PNOR/MTD, default PNOR behavior
  - Explicit accel guidance: `-accel tcg,...`; KVM intentionally unsupported for this machine
  - Advanced configs: PHB/PCIe topology, BMC (`ipmi-bmc-sim`, `ipmi-bmc-extern`), NVRAM/PNOR drive wiring
- **Dependencies**:
  - OpenPOWER firmware artifacts (`op-build` releases) or QEMU-provided skiboot image
  - QEMU device models for PHB3/PHB4, IPMI, PCIe bridges/controllers, virtio/e1000e, etc.
- **Integration role**: Primary operational reference for non-pSeries Power emulation and complex PCI/BMC/firmware experiments.
- **Risks/limitations**:
  - Many missing hardware blocks (I2C, NPU*, NX, VAS, chipTOD, SBE, FSI, etc.)
  - No KVM accel path; performance constrained to TCG
  - Default PNOR behavior can confuse persistence expectations across runs
- **Study notes**:
  - Focus on PCIe layout semantics (no default layout for POWER9 PHBs).
  - Understand BMC modes early (embedded simulator vs external BMC).
  - Separate “booting with firmware image” from “kernel/initrd direct” workflows.

## FILE: `sources/virtualization-containers/qemu/docs/system/ppc/ppce500.rst`

- **Purpose**: Detailed guide for generic `ppce500` emulation used for Book-E virtualization/emulation scenarios.
- **Important symbols/config**:
  - Machine: `-M ppce500`; CPUs: `e500v2`, `e500mc`, `e5500`, `e6500` via `-cpu`
  - Auto-generated DTB behavior unless `-dtb` provided; DTB constraints tied to `-smp` and `-m`
  - Boot-selection truth table for `-bios`/`-kernel` interaction
  - Device coverage: MPIC/MSI, UART, I2C+RTC, GPIO(poweroff), PCI host, eSDHC, eTSEC, virtio
  - Rootfs options: initrd, pflash CFI, SD card
- **Dependencies**:
  - Default firmware: `pc-bios/u-boot.e500` when `-bios` omitted
  - Guest artifacts: Linux kernel/initrd, optional U-Boot image, storage images (ext2 power-of-two sizing constraints)
- **Integration role**: Canonical how-to for kernel/U-Boot bring-up and device-tree-aware PPC embedded testing in QEMU.
- **Risks/limitations**:
  - CPU core-only modeling can expose unrealistic SVR behavior in U-Boot (`Unknown` CPU metadata)
  - Real SoC coverage is skewed to e500v2 MPC85xx; limited realism for higher-core families in some cases
  - Boot format caveat: when both `-bios` and `-kernel`, kernel must be legacy `uImage` for U-Boot `bootm`
- **Study notes**:
  - Internalize DTB invariants first; many boot failures in this class are DTB mismatch issues.
  - Clarify network model defaults (virtio PCI) vs explicit `e1000`/`eTSEC` paths.
  - Keep separate 32-bit vs 64-bit kernel config workflows (`corenet32/64_*_defconfig`).

## FILE: `sources/virtualization-containers/qemu/docs/system/ppc/prep.rst`

- **Purpose**: Short reference for PREP `40p` machine support in `qemu-system-ppc`.
- **Important symbols/config**:
  - Machine: `40p`
  - Peripheral list: PCI bridge, VGA, IDE, floppy, PCnet NIC, serial, PREP NVRAM, PC keyboard/mouse
- **Dependencies**: QEMU’s legacy PREP platform/device models; no external firmware/boot specifics documented here.
- **Integration role**: Legacy board capability snapshot; useful as quick hardware support checklist.
- **Risks/limitations**:
  - No firmware section, no example invocation, no known-missing-devices list.
  - High ambiguity for modern guest boot workflows due to brevity.
- **Study notes**: Pair with source code or other PPC docs for practical usage details; this page alone is insufficient for full bring-up.

## FILE: `sources/virtualization-containers/qemu/docs/system/ppc/pseries.rst`

- **Purpose**: Comprehensive reference for `pseries` (sPAPR/LoPAR) paravirtualized Power guests, including firmware, devices, KVM modes, nesting, and PEF secure guest support.
- **Important symbols/config**:
  - Machine selection: `-M pseries`; optional `x-vof=on`
  - Firmware options: SLOF (full OF behavior) vs VOF (minimal shim requiring newer Linux/kernel boot path assumptions)
  - Default built-ins: `spapr-nvram`, `spapr-vty`, `spapr-pci-host-bridge`
  - sPAPR device classes: `spapr-vlan`, `spapr-vscsi`, `spapr-rng`, TPM devices, etc.
  - KVM mode switch: `kvm-type=PR|HV`; PR caveat on POWER9 may need `kernel_irqchip=off`
  - PEF launch: `-object pef-guest,... -machine confidential-guest-support=...`
- **Dependencies**:
  - LoPAR spec and QEMU ppc-spapr spec docs
  - SLOF project; QEMU-provided SLOF images
  - Host kernel modules `kvm_pr.ko` / `kvm_hv.ko` and host platform/page-table constraints
- **Integration role**: Central architectural doc for POWER virtualization in QEMU, spanning from basic booting to nested virtualization policy and secure execution mode.
- **Risks/limitations**:
  - No SPICE support
  - VOF lacks PCI allocation/device drivers; depends on suitable kernel behavior
  - Complex host/guest compatibility matrix for KVM PR/HV and radix/hash modes
  - PEF guests cannot live migrate (migration blocked when enabled)
- **Study notes**:
  - Treat firmware choice (SLOF vs VOF) as a major design decision.
  - Prefer virtio over legacy sPAPR devices for Linux performance unless compatibility testing requires sPAPR-native devices.
  - Keep KVM module/platform matrix handy when diagnosing nested or accel failures.

