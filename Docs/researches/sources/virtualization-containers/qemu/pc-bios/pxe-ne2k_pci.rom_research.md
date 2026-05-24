# Research: sources/virtualization-containers/qemu/pc-bios/pxe-ne2k_pci.rom

Source group: `group-036539-61b27bc1cad6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/pc-bios/pxe-eepro100.rom`

- **Purpose**: PCI option ROM for PXE boot on the `eepro100` NIC model (Intel device `0x1209`), implemented with embedded iPXE.
- **Important symbols/configuration**:
  - ROM type: BIOS IA32 expansion ROM, size `120*512 = 61440` bytes.
  - Key headers/markers: `PCIR`, `UNDI`, PnP/PMM structures, `INT19`.
  - iPXE build string: `iPXE v1.0.0-591-g7aee315`.
  - Interactive/runtime strings: `Press Ctrl-B to configure`, `Press N to skip booting from`.
  - Failure strings: `High memory inaccessible - cannot continue`, `Payload inaccessible - cannot continue`.
- **Dependencies**: Legacy BIOS execution path, PCI option-ROM dispatch, NIC model/PCI ID match, PXE/UNDI handoff environment.
- **Integration role**: Loaded by QEMU firmware path for the `eepro100` virtual NIC to provide network boot before OS bootloader.
- **Risks**: Binary blob (hard to audit/patch), old iPXE revision, runtime dependency on low/high-memory layout and firmware compatibility.
- **Study notes**: Functionally similar to sibling PXE ROMs in this directory; primary differentiator is PCI identity binding, not boot stack behavior.

## FILE: `sources/virtualization-containers/qemu/pc-bios/pxe-ne2k_pci.rom`

- **Purpose**: PXE option ROM for `ne2k_pci` virtual NIC (Winbond device `0x0940`) using embedded iPXE.
- **Important symbols/configuration**:
  - BIOS IA32 ROM, `61440` bytes, bootable IPL image.
  - Core markers: `PCIR`, `UNDI`, PnP/PMM, `INT19`, `!PXEX`.
  - iPXE version string matches other files: `v1.0.0-591-g7aee315`.
  - Same operator controls (`Ctrl-B` config, `N` to skip) and same memory/payload failure messages.
- **Dependencies**: BIOS option-ROM loader, PCI match for ne2k/Winbond identity, PXE UNDI flow.
- **Integration role**: Supplies pre-OS network boot support when QEMU is configured with `-net nic,model=ne2k_pci`.
- **Risks**: Legacy/older boot ROM code path; opaque binary maintenance; brittle behavior if firmware memory map/boot chain is constrained.
- **Study notes**: Near-identical iPXE payload to other ROMs; treat as adapter-specific wrapper around common iPXE logic.

## FILE: `sources/virtualization-containers/qemu/pc-bios/pxe-pcnet.rom`

- **Purpose**: PXE BIOS ROM for the AMD `pcnet` virtual NIC (AMD device `0x2000`).
- **Important symbols/configuration**:
  - BIOS extension ROM (`61440` bytes), PCI + PnP network controller metadata.
  - Symbols/strings: `PCIR`, `UNDI`, `INT19`, `http://ipxe.org`, iPXE version `v1.0.0-591-g7aee315`.
  - Boot interaction strings and memory/payload fatal errors are present, same as siblings.
- **Dependencies**: Legacy BIOS option-ROM entry, PCI device-ID routing to this ROM, UNDI/PXE protocol path.
- **Integration role**: Enables network boot for QEMU `pcnet` model prior to guest storage boot.
- **Risks**: Binary-only artifact, no easy source-level trace from this file alone; potential behavior drift vs newer iPXE builds.
- **Study notes**: `pcnet`-specific ROM identity differs, but the embedded iPXE control flow and operator UX are effectively shared with the other PXE ROMs.

## FILE: `sources/virtualization-containers/qemu/pc-bios/pxe-rtl8139.rom`

- **Purpose**: PXE option ROM for Realtek `rtl8139` virtual NIC (device `0x8139`) with embedded iPXE.
- **Important symbols/configuration**:
  - BIOS IA32 expansion ROM, `61440` bytes, marked bootable IPL.
  - Contains `PCIR`, `UNDI`, PnP/PMM/`INT19`, iPXE strings and PXE protocol markers.
  - iPXE build: `v1.0.0-591-g7aee315`; includes same config/skip prompts and same memory/payload fatal strings.
- **Dependencies**: BIOS ROM initialization, PCI model matching for rtl8139, PXE UNDI execution context.
- **Integration role**: Used by QEMU firmware chain to support network boot when NIC model is `rtl8139`.
- **Risks**: Legacy PXE stack in static blob; firmware-memory sensitivity; limited observability without disassembly or matching source tree build scripts.
- **Study notes**: Strong evidence these ROMs are a common iPXE image retargeted by PCI metadata; verification work should focus on PCI header differences and QEMU model-to-ROM mapping.

