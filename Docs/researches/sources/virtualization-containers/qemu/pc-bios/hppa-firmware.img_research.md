# Research: sources/virtualization-containers/qemu/pc-bios/hppa-firmware.img

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/qemu/pc-bios/hppa-firmware.img`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/qemu/pc-bios/hppa-firmware.img/chunk-7be51441210f-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/qemu/pc-bios/hppa-firmware.img/chunk-7be51441210f-00002-of-00003_research.md` |
| 3 | 524288-632780 | `Docs/researches/chunks/sources/virtualization-containers/qemu/pc-bios/hppa-firmware.img/chunk-7be51441210f-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7be51441210f-00001-of-00003`

## `sources/virtualization-containers/qemu/pc-bios/hppa-firmware.img` (chunk `0-262144`)
### Purpose
This chunk is the start of a **PA-RISC (HPPA) firmware ELF image** used by QEMU (`pc-bios/hppa-firmware.img`).  
Strings identify it as **“PA-RISC/HPPA PDC Firmware 24 (SeaBIOS fork)”** from `seabios-hppa` (`seabios-hppa-v23-15-gd9560852`).

### Important symbols / configuration seen in chunk
- Firmware identity/version strings:
  - `SeaBIOS PA-RISC ... Firmware Version 24`
  - `seabios-hppa-v23-15-gd9560852`
  - GCC/binutils build tags (`gcc 15.2.1`, `binutils 2.44`)
- PDC/IODC interfaces and handlers:
  - Many `PDC_*` procedure names (`PDC_MODEL`, `PDC_MEM`, `PDC_TLB`, etc.)
  - IODC/PDC debug/trap strings and register dump formats
- Boot/runtime config keys (fw_cfg style):
  - `etc/boot-menu-*`, `etc/e820`, `etc/max-cpus`, `etc/numa-*`, `etc/smbios/*`, `etc/irq0-override`, `etc/hppa/*`, `opt/*`
- User-visible boot/menu flows:
  - Boot device menu (`Floppy`, `Hard Disk`, `DVD/CD`, ROM)
  - PA-RISC-style interactive menu (`BOot`, `HElp`, `RESET`, `EXIT`)
  - Error paths (“No bootable device”, checksum/LIF/IPL errors)

### Dependencies and linked subsystems (inferred from strings/symbol names)
- QEMU firmware interfaces (`etc/*` and `opt/*` blobs from host)
- Storage/boot stacks:
  - AHCI, ATA, CDROM/floppy
  - SCSI stacks (`lsi`, `esp`, `mpt`, `ncr710`, `megasas`)
  - Virtio block/SCSI, NVMe
- Platform devices:
  - LASI, DINO, ASTRO, ELROY, PS/2, serial, VGA paths
- TPM support paths (`tcg`, ownership/setup messaging)
- ACPI/SMBIOS/table-loader plumbing

### Integration role
This file is the **machine firmware payload** that QEMU loads for HPPA guests.  
It provides early platform services (PDC/IODC emulation), hardware discovery, console/boot menu, and OS handoff.

### Risks / notable concerns
- **Binary blob risk**: behavior is not directly reviewable like source; deeper audit needs disassembly/debug symbols.
- **Compatibility coupling**: explicit runtime checks indicate strict dependency on QEMU machine model/version/memory layout.
- **Boot-surface complexity**: many boot paths/controllers/protocol parsers increase bug surface in early boot code.
- **Debug verbosity exposure**: rich trap/register/debug strings may leak low-level state in logs.

### Study notes
- This chunk already contains strong attribution and many debug/source path strings, suggesting a **debug-symbol-rich build**.
- Next analysis steps:
  1. Confirm ELF metadata with `readelf -h/-S`.
  2. Extract symbol map (`nm`/`objdump`) to correlate PDC handlers and boot flow.
  3. Diff visible strings against upstream `seabios-hppa` tag `v23-15-gd9560852`.
  4. Validate which `etc/*` keys are consumed at runtime by tracing fw_cfg access paths.

### Chunk 2: `chunk-7be51441210f-00002-of-00003`

## CHUNK: `sources/virtualization-containers/qemu/pc-bios/hppa-firmware.img` (bytes `262144-524288`)

### Purpose
This chunk appears to be the **middle region of a PA-RISC (hppa) firmware image** used by QEMU. It is dominated by symbol/debug/string data rather than human-readable source code.

### Important Symbols / Configuration Seen
- Build/toolchain metadata:
  - `GNU C23 15.2.1 ...`
  - assembler/linker references and `libgcc` paths
  - optimization/config flags like `-Os`, `-ffreestanding`, `-fno-pie`, `-fno-stack-protector`
- Source path hints:
  - `src/parisc/head.S`
  - seabios-hppa build path (`.../qemu/roms/seabios-hppa`)
- Large symbol surface for firmware subsystems:
  - boot/device init, PCI/ACPI/SMBIOS/e820
  - storage: AHCI/NVMe/SCSI/floppy/CD
  - USB stacks (UHCI/OHCI/EHCI/XHCI)
  - VGA/Bochs/Cirrus graphics paths
  - TPM 1.2/2.0 operations and event logging
  - HPPA/PDC/IODC-specific routines (`parisc_*`, `pdc_*`, `iodc_*`)

### Dependencies / Integration Role
- Integrates as QEMU’s **hppa BIOS/firmware payload** in `pc-bios`.
- Likely built from SeaBIOS-hppa plus runtime/compiler support (`libgcc` routines like division helpers).
- Serves as early boot/runtime firmware for guest hardware discovery, boot selection, low-level IO, and service interfaces.

### Risks / Observations
- Presence of extensive symbol/debug strings implies possible:
  - firmware size overhead
  - potential information leakage (internal function names, build paths)
- Broad hardware/protocol scope in one firmware image increases bug surface (TPM, USB, storage, graphics paths).
- This is a partial chunk; code/data boundary and exact section mapping cannot be confirmed from this excerpt alone.

### Study Notes
- This segment is best treated as **string/symbol table-heavy** data from a packed firmware artifact.
- For deeper attribution:
  - map offsets to sections (`objdump/readelf` on extracted ELF, if available)
  - compare against other chunks to identify where executable code vs debug/string regions begin/end
  - verify whether release images intentionally retain these debug-rich sections.

### Chunk 3: `chunk-7be51441210f-00003-of-00003`

### Chunk Notes — `sources/virtualization-containers/qemu/pc-bios/hppa-firmware.img` (bytes `524288-632780`)

**Purpose (from observable symbols)**
- This chunk appears to contain a symbol/string-heavy region of an HPPA firmware binary used by QEMU.
- It includes firmware runtime/boot logic, device init paths, and low-level entry points (`start_parisc_firmware`, `parisc_pdc_entry`, `iodc_entry`, `startup`, `start_kernel`).

**Important symbols/configuration surfaced**
- Boot/device selection: `Bootorder`, `BootList`, `BootSequence`, `bootentry_add`, `do_boot`, `boot_fail`, `boot_add_cd`, `bootprio_find_*`.
- QEMU interface: `qemu_cfg_*`, `qemu_preinit`, `qemu_romfile_add`, `romfile_*`, `RamSizeOver4G`.
- Storage paths: `ahci_*`, `scsi_*`, `piix_ide_setup`, `megasas_*`, `mpt_scsi_add_lun`, `ncr710_scsi_add_lun`.
- TPM stack: `tpm12_*`, `tpm20_*`, `tis_*`, `crb_*`, `tpm_log_event`, `tpm_extend`.
- Console/input/display: `parisc_serial_*`, `sti_*`, `lasips2_*`, `screen_putc`, keyboard scan/keycode handlers.
- Platform/hardware model hints: `machine_B160L`, `machine_715`, many `iodc_data_hpa_*` / `mod_info_hpa_*` / `mod_path_hpa_*` entries.
- ELF/debug metadata present: `.symtab`, `.strtab`, `.debug_*`, `.eh_frame`, `.PARISC.unwind`.

**Dependencies inferred from symbol families**
- Strong coupling to QEMU virtual hardware config channel (`qemu_cfg`) and ROM file mechanism.
- Depends on multiple virtual bus/controller models (PCI, IDE/AHCI/SCSI, USB OHCI/XHCI).
- Depends on PA-RISC firmware interfaces (PDC/IODC), STI graphics, and platform HPA device maps.

**Integration role in repository**
- Acts as prebuilt firmware artifact under QEMU `pc-bios` for HPPA guests.
- Likely loaded by QEMU at guest reset to provide boot services, hardware probing, and OS handoff.

**Risks / caveats**
- Binary blob: hard to audit, patch, or diff semantically.
- Large attack surface in preboot stack (TPM, storage parsers, boot path parsing).
- This is only a partial chunk; control flow and data layout are incomplete without full-image disassembly.

**Study notes**
- Best next analysis steps: extract full ELF metadata (`readelf -a`), symbol map (`nm`/`objdump -t`), and targeted disassembly around `start_parisc_firmware`, `parisc_pdc_entry`, and `qemu_cfg_*`.
- Compare symbol list against upstream SeaBIOS/HPPA firmware sources to map functions to source files and expected behavior.
