# Research: sources/virtualization-containers/qemu/pc-bios/pxe-virtio.rom

Source group: `group-036540-44b2d3f2d7c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/pc-bios/pxe-virtio.rom`

**Purpose**
- Binary PCI option ROM used for network boot on `virtio-net` devices in QEMU guests.
- Contains an embedded iPXE image (`iPXE v1.0.0-591-g7aee315`) and PXE boot UX strings (`Press Ctrl-B to configure`, `Press N to skip booting`).

**Important symbols / configuration observed**
- PCI/ROM metadata markers: `PCIR`, `$PnP`, `PCI`, `PnP`, `PMM`, `INT19`.
- Device-facing string: `virtio-ne` (strong hint this ROM targets virtio-net).
- iPXE protocol/features strings visible in blob: `PXE`, `TFTP`, `HTTP`, `iSCSI`, `VLAN`, `DNS`, `DHCP`, command/help text fragments.
- Branding/version strings: `iPXE`, `http://ipxe.org`, explicit iPXE git-style version tag.

**Dependencies**
- BIOS/CSM option-ROM execution path (real-mode x86 boot environment).
- PCI option ROM loading by firmware.
- Network infrastructure for PXE/iPXE flows (DHCP + next-stage boot transport).

**Integration role in repo**
- Sits under QEMU `pc-bios` assets and is consumed as prebuilt firmware payload, not normal host-side executable code.
- Enables boot-from-network specifically for virtio NICs without relying on guest disk boot media.

**Risks**
- Very old embedded iPXE version string suggests potential security/compatibility debt.
- Binary-only artifact limits auditability and patch review in source research.
- Firmware behavior depends on legacy boot path details; regressions are hard to diagnose from blob diffs alone.

**Study notes**
- For deeper analysis, inspect corresponding build source/config in QEMU/roms (not present in this blob view).
- If security posture matters, map this exact iPXE commit/version against known advisories and supported protocol hardening.

---

## `sources/virtualization-containers/qemu/pc-bios/qboot.rom`

**Purpose**
- Binary ROM for QEMU’s lightweight BIOS implementation (`qboot`), used to initialize guest boot state and hand off to bootable devices.
- Identifies itself with strings: `QBOOT`, `qboot`, version/date `0.1`, `11/11/2019`.

**Important symbols / configuration observed**
- Firmware table and loader strings: `etc/e820`, `etc/table-loader`, `etc/smbios/smbios-anchor`, `etc/smbios/smbios-tables`, `RSD PTR`.
- Hardware/firmware context markers: `ISA`, `_32_`, `PCI`, `PAMS`-like and other low-level signatures.
- ELF-like metadata/debug/unwind remnants in blob (`GNU`, frame/unwind records), indicating compiled firmware image with linked sections.

**Dependencies**
- Strong dependency on QEMU fw_cfg-provided data entries (`etc/*` strings are a direct clue).
- ACPI/SMBIOS table handoff expectations between emulator firmware producer and guest firmware consumer.
- x86 boot conventions (BIOS INT services, memory map publication via e820).

**Integration role in repo**
- Prebuilt firmware artifact under `pc-bios`, selected as machine firmware in relevant QEMU boot configurations.
- Acts as the first-stage execution environment before guest OS/kernel bootloader logic.

**Risks**
- Binary blob status reduces transparency for behavior changes and security review.
- Version/date indicate aging firmware; potential mismatch with newer guest expectations or newer QEMU table layouts.
- Tight coupling to fw_cfg table contracts means subtle breakage risk if producer/consumer assumptions drift.

**Study notes**
- Follow-up should correlate this ROM with qboot source tree and build scripts to recover symbol-level understanding.
- Validate which QEMU machine types/defaults actually load `qboot.rom` vs alternatives (e.g., SeaBIOS/OVMF) before prioritizing changes.

