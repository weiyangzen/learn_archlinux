# Research: sources/virtualization-containers/qemu/pc-bios/efi-eepro100.rom

Source group: `group-036531-8b55a143ec79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/pc-bios/efi-eepro100.rom`

- **Purpose**
  - Prebuilt PCI option ROM used by QEMU for the `eepro100` NIC to enable network boot via iPXE (EFI/firmware boot path context from filename and location under `pc-bios`).

- **Important symbols / embedded configuration clues**
  - Clear ROM/PCI markers: `PCIR`, `$PnP`, `$PMM`.
  - iPXE identity strings: `http://ipxe.org`, `iPXE`, `(PCI xx:xx.x)`.
  - Boot-service strings: `UNDI`, `INT19`, `PCI`, `PnP`, `PMM`.
  - User interaction strings: `Press Ctrl-B to configure`, `Press N to skip booting from ...`.
  - Error/runtime strings: `starting execution...`, `ok`, `Installation failed - cannot continue`.

- **Dependencies**
  - Depends on firmware/boot environment consuming PCI option ROMs (QEMU machine firmware path).
  - Depends on eepro100 emulated PCI device attachment so the ROM is relevant.
  - Runtime network boot flow depends on standard PXE/iPXE infra (DHCP/TFTP/HTTP chainload behavior implied by iPXE).

- **Integration role**
  - Sits in QEMU’s bundled firmware assets (`pc-bios`), not normal guest OS files.
  - Loaded at boot-time as NIC option ROM to provide pre-OS network boot capabilities.

- **Risks / maintenance concerns**
  - Opaque binary blob: hard to review, diff, or security-audit from source.
  - Version drift risk: embedded iPXE may become outdated without obvious code-level visibility.
  - Behavioral regressions are hard to pinpoint because changes are binary-only.
  - Boot UX side effects (`Ctrl-B`, `N`) can alter automated boot flows if timing/input handling changes.

- **Study notes**
  - Treat as generated artifact; investigate provenance via QEMU history/commit messages for `ipxe` ROM updates.
  - For deeper analysis, use ROM tooling (`strings`, `rom-parser`, PCI ROM header inspection) to map image types and entry points.
  - Keep this file aligned with sibling ROM assets (e.g., `pxe-*.rom` / other `efi-*.rom`) during firmware refreshes.

