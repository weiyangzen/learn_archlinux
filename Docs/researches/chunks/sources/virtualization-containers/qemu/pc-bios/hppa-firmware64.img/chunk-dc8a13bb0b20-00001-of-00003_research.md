### Chunk `chunk-dc8a13bb0b20-00001-of-00003` — `sources/virtualization-containers/qemu/pc-bios/hppa-firmware64.img` (bytes `0-262144`)

**Purpose**
- This chunk is the start of a **PA-RISC (HPPA) firmware ELF image** used by QEMU (`hppa-firmware64.img`).
- Embedded ID strings identify it as **SeaBIOS HPPA PDC firmware v24** (`PA-RISC/HPPA PDC Firmware 24 (SeaBIOS fork)`), with version tag `seabios-hppa-v23-15-gd9560852`.

**Important symbols / config surfaced in this chunk**
- Firmware identity and build metadata:
  - `seabios-hppa-v23-15-gd9560852`
  - GCC/binutils build strings (cross-compiled HPPA toolchain)
- Boot/runtime console messages:
  - boot failures, boot menu prompts, reboot/poweroff/reset paths
  - PDC/PAT debug and “unimplemented” warnings
- HPPA/QEMU compatibility checks:
  - firmware vs CPU model mismatch messages
  - firmware vs QEMU version mismatch messages
  - min-memory and memory split checks
- Key handler symbols visible:
  - `start_parisc_firmware`, `parisc_pdc_entry`, `pdc_*`, `pdc_pat_*`, `toc_handler`
  - storage/PCI/USB/ACPI/SMBIOS/VGA related symbols
- `fw_cfg`/runtime keys referenced in strings:
  - many `etc/...` paths (e.g. `etc/e820`, `etc/hppa/*`, `etc/qemu-version`, `etc/boot-menu-*`, SMBIOS/ACPI table keys)

**Dependencies inferred from embedded source/object paths**
- Built from SeaBIOS HPPA tree (`roms/seabios-hppa`) with many modules linked:
  - core firmware, PDC/PAT, boot stack, storage stack (SCSI/AHCI/virtio/NVMe), USB, ACPI/SMBIOS, VGA/STI
- Tight runtime dependency on QEMU-provided platform data (`fw_cfg` entries and machine model wiring).

**Integration role**
- Acts as the **platform firmware/boot monitor** for HPPA guests in QEMU.
- Bridges guest boot flow with QEMU hardware model and firmware config channels.
- Provides PDC/PAT interfaces expected by HPPA OS/bootloaders and handles device probing/boot path selection.

**Risks / maintenance concerns**
- **Binary blob coupling risk**: strong dependency on exact QEMU HPPA machine behavior and fw_cfg schema.
- **Compatibility drift**: explicit runtime checks indicate failures when firmware/QEMU or firmware/CPU model diverge.
- **Feature gaps**: embedded “Unimplemented PDC/PAT function” strings suggest known partial coverage paths.
- **Auditability**: hard to review behavior from raw blob; requires symbol/disassembly tooling for code-path certainty.

**Study notes (next steps)**
- Use `readelf`/`objdump`/`strings` to map sections, symbols, and relocation/function boundaries.
- Correlate surfaced symbol names with the listed source files to reconstruct call paths.
- In later chunks, confirm:
  - section boundaries (`.text/.rodata/.symtab/.strtab`),
  - full function table and debug metadata,
  - whether compatibility checks branch to hard-fail vs warning paths.
