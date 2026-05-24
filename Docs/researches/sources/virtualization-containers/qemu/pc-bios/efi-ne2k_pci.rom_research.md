# Research: sources/virtualization-containers/qemu/pc-bios/efi-ne2k_pci.rom

Source group: `group-036532-898366ff5890`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/virtualization-containers/qemu/pc-bios/efi-ne2k_pci.rom](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/pc-bios/efi-ne2k_pci.rom)

- **Purpose**
  - Binary PCI option ROM that embeds **iPXE** network boot logic for a NE2000-compatible PCI NIC target (inferred from filename/path + headers/strings).
  - Provides BIOS-time network boot hooks (not normal application/runtime code).

- **Important symbols/configuration**
  - ROM header signature `0x55 0xAA`; size byte `0x85` => **133 × 512 = 157,696 bytes**.
  - `PCIR` data structure at offset `0x1c`.
  - PCI IDs in header decode to **vendor `0x1050` (Winbond)** and **device `0x0940`**.
  - `$PnP` header at `0x40`, including pointers to:
    - `http://ipxe.org` at `0x60`
    - `iPXE` at `0x70`
  - Notable embedded strings/features: `UNDI`, `PnP`, `PMM`, `INT19`, `Press Ctrl-B to configure`, `Press N to skip booting from`.
  - `file` reports it as **BIOS (ia32) ROM extension**, bootable/cacheable/shadowable; also reports secondary structure around `0x4bf` (VPD/revision metadata).

- **Dependencies**
  - Legacy BIOS option-ROM execution environment.
  - PCI BIOS/PCI option-ROM scanning.
  - BIOS services surfaced in strings: `PnP`, `PMM`, `INT19`.
  - iPXE UNDI path for NIC abstraction/boot.

- **Integration role**
  - Firmware blob shipped with QEMU BIOS assets; likely attached to emulated NE2K PCI path so guest firmware can PXE/network-boot.

- **Risks**
  - Opaque binary: hard to audit/review compared with source-built artifacts.
  - Behavioral/security updates require replacing blob, not patching locally.
  - Device-ID coupling risk: wrong emulated NIC/firmware pairing can break PXE boot path.
  - Legacy BIOS-focused behavior may differ from pure UEFI flows despite filename prefix `efi-`.

- **Study notes**
  - Fast triage commands already useful: `file`, `wc -c`, `strings -a`, `xxd`.
  - For deeper reverse-engineering: disassemble with 16-bit aware tooling (`ndisasm`/`r2`), map call paths around PnP/INT19 entry logic, and compare against adjacent QEMU ROMs (e.g., `pxe-ne2k_pci.rom`) for variant behavior.

