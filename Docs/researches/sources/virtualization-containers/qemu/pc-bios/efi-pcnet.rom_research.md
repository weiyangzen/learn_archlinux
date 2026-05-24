# Research: sources/virtualization-containers/qemu/pc-bios/efi-pcnet.rom

Source group: `group-036533-d67d3f80439e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/pc-bios/efi-pcnet.rom`

### Purpose
Binary PCI option ROM used for QEMU’s `pcnet` virtual NIC boot path.  
From embedded strings (`iPXE`, `UNDI`, `INT19`, `Press Ctrl-B to configure`), this is an iPXE-based network boot ROM payload.

### Important symbols / configuration hints
- `PCIR` header is present (PCI expansion ROM structure).
- Embedded identifiers/modules visible in strings:
  - `iPXE`
  - `UNDI`
  - `PCI`
  - `PnP`
  - `PMM`
  - `INT19`
- User-facing boot-time controls/messages:
  - `Press Ctrl-B to configure`
  - `Press N to skip booting from ...`
- `http://ipxe.org` and `Installation failed - cannot continue` strings confirm iPXE runtime/error paths.
- The early `PCIR` bytes appear consistent with an AMD PCnet-class ROM (inference from path + header bytes), but exact device mapping should be confirmed from decoded headers.

### Dependencies
- Loaded by BIOS/firmware as a PCI option ROM.
- Depends on QEMU exposing a compatible `pcnet` PCI device and ROM mapping.
- Relies on BIOS interrupt/boot hooks (`INT19`) and PXE/UNDI interfaces.

### Integration role
- Firmware asset in QEMU `pc-bios` set.
- Enables guest network boot for the emulated PCnet NIC without requiring guest OS drivers first.

### Risks
- Opaque binary blob: no source-level audit in this artifact alone.
- Hard to patch/debug behavior directly; requires rebuilding/regenerating ROM from upstream iPXE/QEMU firmware toolchain.
- Potential architecture/boot-mode mismatch risk (legacy BIOS-focused strings/hook usage visible).
- Security/compliance risk if ROM provenance/version isn’t tracked (supply-chain + vuln backport visibility).

### Study notes
- Best next inspection steps:
  - Parse ROM headers (`rom-parser`/custom PCIR parser) to confirm vendor/device/class and code type.
  - Extract strings more cleanly to map feature flags/menu paths.
  - Compare hash/version against known QEMU release artifacts and upstream iPXE builds.
- Treat this file as generated/release firmware, not hand-edited source.

