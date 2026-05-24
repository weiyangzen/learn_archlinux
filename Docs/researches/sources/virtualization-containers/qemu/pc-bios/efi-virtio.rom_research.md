# Research: sources/virtualization-containers/qemu/pc-bios/efi-virtio.rom

Source group: `group-036535-58a1d5ff46d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/pc-bios/efi-virtio.rom`

### Purpose
- Binary PCI option ROM used for network boot on virtio NICs, embedding iPXE logic.
- `file` identifies it as a legacy BIOS IA-32 ROM extension (`BIOS ROM Ext.`), bootable via IPL/`INT19`.

### Important Symbols / Configuration Signals
- Detected strings and headers indicate:
  - `iPXE (http://ipxe.org)`
  - `Press Ctrl-B to configure`
  - `Press N to skip booting from`
  - `starting execution...`
  - `Installation failed - cannot continue`
- ROM metadata from `file` output:
  - PnP network controller entry
  - PCI virtio device marker (`device=0x1000`, `ProgIF=2`)
  - Bootable/cacheable/shadowable flags
  - Bootstrap offset (`0x385`)
- Artifact identity:
  - Size: `160,768 bytes`
  - SHA-256: `26be36901db7f8181c306cc62bd74891d8646528965a78e40cceadba5dd7c8e7`

### Dependencies
- Runtime dependency on firmware option-ROM execution path (legacy BIOS-style boot flow).
- Functional dependency on iPXE network boot infrastructure (DHCP/TFTP/HTTP, etc.).
- Device-side dependency on virtio PCI NIC presence and ROM loading by VM firmware/QEMU.

### Integration Role
- Lives under QEMU `pc-bios` assets; likely shipped as a prebuilt firmware blob consumed at VM boot.
- Provides NIC boot capability before OS bootloader, enabling PXE/iPXE-based provisioning flows.

### Risks
- Binary blob opacity: hard to audit behavior at source level from this file alone.
- Security drift risk if embedded iPXE code is old relative to current advisories.
- Reproducibility/supply-chain risk unless exact upstream source+build recipe is pinned elsewhere.
- Operational risk: network boot path can fail noisily (`Installation failed - cannot continue`) if infra/config is missing.

### Study Notes
- This file is not human-readable source; analysis is signature/string/header based only.
- Next useful research step is to locate where this ROM is selected/packaged in repo build scripts and firmware wiring (not visible in this artifact alone).
- For deeper binary introspection, parse PCI ROM structures (`PCIR`, PnP) and compare against upstream iPXE option ROM outputs by hash/version.

