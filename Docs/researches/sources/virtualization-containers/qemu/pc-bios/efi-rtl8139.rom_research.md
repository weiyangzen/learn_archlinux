# Research: sources/virtualization-containers/qemu/pc-bios/efi-rtl8139.rom

Source group: `group-036534-f9d0bc50010e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/pc-bios/efi-rtl8139.rom`

**Purpose**
- PCI option ROM blob for **Realtek RTL8139** virtual NIC boot support in QEMU.
- Contains iPXE-based network boot code (`http://ipxe.org`, `iPXE`, `UNDI`, `INT19`, `Press Ctrl-B to configure`, `Press N to skip booting from`).

**Important Symbols / Configuration (from binary headers/strings)**
- ROM signature: `0x55 0xAA`.
- `PCIR` data shows vendor/device IDs `0x10ec:0x8139` (Realtek RTL8139).
- First image length byte `0x87` => `0x87 * 512 = 69120` bytes (`0x10e00`).
- Second image starts exactly at `0x10e00` with another `0x55AA` header, length `0xB3 * 512 = 91648`.
- Total file size `69120 + 91648 = 160768` bytes (`0x27400`), indicating a **multi-image ROM** package.
- PnP/boot metadata present in first image (`$PnP`, IPL/bootable flags visible via `file` output).

**Dependencies**
- Relies on firmware PCI option-ROM execution path (SeaBIOS/legacy BIOS and/or UEFI firmware ROM handling).
- Tied to RTL8139 PCI ID matching for activation.
- iPXE runtime expects NIC/PXE/UNDI handoff environment from firmware.

**Integration Role**
- Acts as the network-boot ROM artifact under QEMU `pc-bios/`, used when a virtual RTL8139 device exposes this ROM to guest firmware.
- Bridges firmware boot phase to network boot (PXE/iPXE flow) before OS bootloader.

**Risks**
- Opaque binary artifact (no source in this file), hard to audit/reproduce.
- Potential stale iPXE code/security exposure if not version-tracked.
- Device-ID-specific coupling (`8139`) can silently fail if NIC model/ROM pairing changes.
- Multi-image ROM layout means truncation/offset corruption can break one boot path while leaving another seemingly intact.

**Study Notes**
- This file is binary data, not directly source-readable; header-level inspection is reliable, deep behavior needs disassembly or upstream build provenance.
- Good next verification steps: map ROM selection behavior in QEMU for RTL8139, and trace where this blob is produced/updated in the build/import pipeline.

