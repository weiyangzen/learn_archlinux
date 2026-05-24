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
