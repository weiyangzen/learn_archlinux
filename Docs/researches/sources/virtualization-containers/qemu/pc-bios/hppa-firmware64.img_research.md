# Research: sources/virtualization-containers/qemu/pc-bios/hppa-firmware64.img

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/qemu/pc-bios/hppa-firmware64.img`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/qemu/pc-bios/hppa-firmware64.img/chunk-dc8a13bb0b20-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/qemu/pc-bios/hppa-firmware64.img/chunk-dc8a13bb0b20-00002-of-00003_research.md` |
| 3 | 524288-665208 | `Docs/researches/chunks/sources/virtualization-containers/qemu/pc-bios/hppa-firmware64.img/chunk-dc8a13bb0b20-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-dc8a13bb0b20-00001-of-00003`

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

### Chunk 2: `chunk-dc8a13bb0b20-00002-of-00003`

### CHUNK `chunk-dc8a13bb0b20-00002-of-00003`  
**Source:** `sources/virtualization-containers/qemu/pc-bios/hppa-firmware64.img` (bytes `262144-524288`)

**Purpose (inferred from chunk contents)**
- This slice appears to be mostly **string/symbol/debug tables** from an HPPA firmware image, not pure executable instructions.
- It contains build metadata and many symbol names tied to a SeaBIOS-HPPA style firmware runtime used by QEMU HPPA machines.

**Important symbols / configuration surfaced**
- Build provenance is explicit:
  - `src/parisc/head.S`
  - `/home/cvs/qemu/qemu/roms/seabios-hppa`
  - `GNU AS 2.44`, `GNU C23 15.2.1 ... -Os ... -ffreestanding ... -fno-pie ...`
- Very broad firmware subsystems are visible via symbols:
  - Boot/BIOS flow: `parisc_iodc_*`, `start_parisc_firmware`, `boot_*`, `pdc_*`
  - Storage: `ahci_*`, `nvme_*`, `virtio_blk_*`, `megasas_*`, `scsi_*`, `ata_*`, `floppy_*`
  - Bus/devices: `pci_*`, `usb_*` (`uhci/ohci/ehci/xhci`), `virtio_*`
  - Video: `stdvga_*`, `bochsvga_*`, `cirrus_*`, `cbvga_*`
  - Security: `tpm12_*`, `tpm20_*`, `TCG_*`
  - Platform/ACPI/SMBIOS: `acpi_*`, `smbios_*`, `mptable_*`

**Dependencies and coupling signals**
- Strong coupling to QEMU firmware environment and emulated hardware models.
- Depends on architecture-specific PARISC/HPPA boot interfaces (`IODC`, `PDC`) plus many virtual device stacks.
- Toolchain-specific build output indicates cross-compilation and low-level freestanding firmware assumptions.

**Integration role in repository/runtime**
- This image is likely the **boot firmware artifact** consumed by QEMU HPPA emulation (`pc-bios/hppa-firmware64.img`).
- It acts as a central integration point for early boot, hardware discovery, console/video, storage boot paths, and TPM/ACPI exposure.

**Risks / concerns from this chunk**
- Presence of dense symbol/build strings suggests the binary may be **partially unstripped**, increasing size and metadata leakage.
- Extremely broad subsystem surface implies high regression risk from firmware rebuilds (many boot/device paths can be affected).
- Embedded absolute build path (`/home/cvs/...`) may hurt reproducibility/privacy expectations for released artifacts.

**Study notes / next steps**
- Verify whether this image intentionally retains symbol/debug strings (release vs debug artifact).
- In adjacent chunks, confirm where code/data boundaries are and whether relocation/symbol sections dominate.
- Cross-check firmware generation scripts in repo to trace exact source-to-image pipeline and stripping policy.

### Chunk 3: `chunk-dc8a13bb0b20-00003-of-00003`

## CHUNK: `sources/virtualization-containers/qemu/pc-bios/hppa-firmware64.img` (bytes `524288-665208`)

### Purpose
This chunk is the tail metadata-heavy portion of the HPPA 64-bit firmware image, not primary code paths. It contains large symbol/string tables, unwind/debug section names, and build-identification artifacts that describe the firmware’s compiled components and runtime surface.

### Important symbols and configuration cues
- Boot/entry and platform flow:
  - `start_parisc_firmware`, `startup`, `start_kernel`, `parisc_pdc_entry`, `iodc_entry`, `pdc_entry_64_64`, `pdc_entry_64_32`
  - Indicates PA-RISC PDC/IODC style boot and firmware-call interfaces.
- Device/boot stack coverage:
  - Storage and bus: `ahci_*`, `scsi_*`, `mpt_*`, `lsi_*`, `megasas_*`, `pci_*`, `boot_*`
  - USB host stacks: `ohci_*`, `ehci_*`, `xhci_*`
  - Video/console: `stdvga_*`, `cirrus_*`, `bochsvga_*`, `sercon_*`
- TPM/security path:
  - `tpm12_*`, `tpm20_*`, `tis_*`, `crb_*`, `tpm_log_event`, `hash_log_extend`
  - Hash primitives present: `sha1_*`, `sha256_*`, `sha512_*`.
- Hardware/platform constants:
  - Many `mod_path_hpa_*`, `mod_info_hpa_*`, `iodc_data_hpa_*` symbols imply fixed HPPA hardware-path/device-layout mappings.
- Build/toolchain provenance:
  - Embedded compiler strings show `GCC 15.2.1` cross toolchain (`hppa64-linux-gnu`), with debug/unwind content enabled.
- Section names visible:
  - `.symtab`, `.strtab`, `.debug_*`, `.eh_frame`, `.PARISC.unwind`, etc., confirming rich symbolic/debug metadata in-image.

### Dependencies inferred
- QEMU firmware config channel (`qemu_cfg_*`), SMBIOS/ACPI parsing (`smbios_*`, `acpi_*`), PCI init stack.
- Multiple storage/controller backends and boot-priority logic.
- libgcc runtime helpers (`__udivdi3`, `__umoddi3`, `__muldi3`, etc.) for low-level arithmetic support.

### Integration role
This chunk supports firmware introspection, exception/unwind behavior, and debug traceability for the HPPA BIOS payload used by QEMU. It reflects a monolithic firmware build integrating boot manager, hardware init, device enumeration, TPM measurement, and console/video handling.

### Risks and caveats
- Large exposed symbol/debug surface suggests non-stripped firmware; useful for debugging but increases image size and reverse-engineering visibility.
- Numerous legacy/heterogeneous device paths (IDE/AHCI/SCSI/USB variants) imply broad attack/bug surface in early boot code.
- Hardcoded HPA/module-path assumptions can be brittle across machine variants or future refactors.
- TPM code paths are extensive; misconfiguration in locality/physical-presence/timeout handling could impact measured-boot reliability.

### Study notes
- Treat this as metadata-rich tail content; functional control-flow reconstruction requires earlier chunks/disassembly.
- Next high-value step is extracting and mapping symbols to upstream SeaBIOS/QEMU HPPA firmware sources, then correlating `start_*`, `pdc_*`, `boot_*`, `tpm*`, and `pci_*` paths to actual code bodies.
- Presence of full debug sections means `readelf/objdump`-based analysis should be productive without heavy symbol recovery.
