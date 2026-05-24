# Research: sources/virtualization-containers/qemu/pc-bios/bios-microvm.bin

Source group: `group-036528-1c46d6028c96`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/pc-bios/bios-microvm.bin`

**Purpose**
- Prebuilt SeaBIOS ROM variant for QEMU microvm-style guests, focused on minimal boot/runtime services and virtio-centric device init.

**Important symbols / configuration clues (from embedded strings)**
- Virtio/MMIO paths: `init_virtio_blk_mmio`, `init_virtio_scsi_mmio`, `virtio-mmio: ... magic mismatch`, `unknown version`.
- Virtio PCI paths also present: `init_virtio_blk`, `init_virtio_scsi`.
- Firmware config/table loader: `qemu_cfg_write_file`, `romfile_loader_*`, `etc/table-loader`, `etc/e820`, `etc/smbios/*`, `etc/msr_feature_control`.
- Platform/boot flow: `No bootable device`, `Press ESC for boot menu`, ACPI/SMBIOS/MP table setup strings.
- Build metadata: SeaBIOS `rel-1.17.0...`, GCC/binutils toolchain strings.

**Dependencies**
- QEMU fw_cfg files (`etc/*`), ACPI/SMBIOS payloads, ROM file loader inputs.
- Virtio devices (especially MMIO for microvm layouts), optional PCI bridge/device discovery.
- CPU/APIC/KVM feature probing (`KVMKVMKVM`, `invtsc`, CPUID strings).

**Integration role**
- Loaded by QEMU as guest BIOS ROM; performs early hardware/firmware discovery, table installation, boot-device probing, and handoff to boot media.
- Microvm flavor appears optimized for virtio storage paths and reduced legacy peripheral assumptions.

**Risks**
- Binary artifact only: no direct source-level audit or patchability here.
- Boot sensitivity to fw_cfg completeness/matching ACPI tables.
- Virtio-mmio version/feature mismatches can hard-fail storage boot path.
- Potential drift risk if paired with incompatible QEMU machine/device config.

**Study notes**
- For deeper mapping, correlate strings with SeaBIOS source tags around virtio-mmio and romfile loader.
- Compare runtime behavior with `-M microvm` plus virtio-blk/scsi-mmio combinations to validate expected boot paths.

---

## `sources/virtualization-containers/qemu/pc-bios/bios.bin`

**Purpose**
- Full/general SeaBIOS ROM for standard QEMU PC machines (i440fx/q35), including legacy device support and broader boot-media handling.

**Important symbols / configuration clues (from embedded strings)**
- Legacy I/O stacks present: ATA/IDE (`ata_reset`, `await_ide`), floppy (`init_floppy`, `floppyimg/`), PS/2/i8042 (`i8042_wait_write`, keyboard test diagnostics).
- Display/ROM paths: VGA option ROM scan, `bootsplash.jpg` / `bootsplash.bmp`, VBE mode/decode errors.
- Core firmware plumbing: `pci_setup`, `pci_bios_init_bus_rec`, `romfile_loader_*`, `smbios_*`, `mptable_setup`, ACPI table loader.
- QEMU integration strings: fw_cfg detection, PCI reserve caps, i440fx/q35 identification, KVM detection.
- Build metadata: SeaBIOS `rel-1.17.0...`, GCC/binutils strings.

**Dependencies**
- QEMU-provided fw_cfg entries (`etc/*`), ACPI/SMBIOS/MP tables, optional VGA/option ROM assets.
- Legacy and PCI buses/devices: IDE/ATAPI, floppy controller, PS/2 controller, serial/LPT, VGA.
- Optional bootsplash assets and VBE support for graphical boot menu.

**Integration role**
- Default BIOS for many QEMU PC guests; handles broad hardware emulation matrix and multiple boot transports (floppy, HDD, CD/DVD, ROM, PCI option ROM chainloading).

**Risks**
- Large legacy surface area increases compatibility burden and attack/debug surface.
- Binary-only artifact limits direct review of control flow and hardening details.
- Boot behavior strongly coupled to machine type and correct fw_cfg/table population.
- Optional graphics/bootsplash paths add additional failure modes (decode/mode selection).

**Study notes**
- Use this as the “full-feature” baseline when comparing with `bios-microvm.bin` minimal behavior.
- If troubleshooting boot differences, prioritize: storage stack selected (virtio vs ATA), machine type (microvm/i440fx/q35), and fw_cfg/table inputs.

