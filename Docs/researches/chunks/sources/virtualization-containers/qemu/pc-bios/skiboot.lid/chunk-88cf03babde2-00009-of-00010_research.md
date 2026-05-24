## `sources/virtualization-containers/qemu/pc-bios/skiboot.lid` (chunk `88cf03babde2-00009-of-00010`)

### Purpose
This chunk appears to be a linker/map-style symbol dump for a built `skiboot` image (not source code). It exposes function/data symbol names, addresses, and sections, giving a structural view of firmware capabilities and layout.

### Important Symbols / Configuration Signals
- Platform and slot topology tables: many `*_phb*_slot`, `*_phb_table`, `*_platform` symbols (`witherspoon`, `rainier`, `qemu_powernv*`, etc.), showing per-machine PCI/NPU wiring data embedded in firmware.
- OPAL firmware interface: dense `opal_*` and `__e_opal_*` entry symbols, plus `__opal_table_start/end`, indicating exported host-call ABI surface.
- Device-tree stack: `dt_*` and `fdt_*` families (libfdt-style APIs), showing heavy DT creation/mutation at runtime.
- PCI/interrupt subsystems: `phb3_*`, `phb4_*`, `pci_*`, `xive*`, `irq_*`, indicating full PCIe + interrupt-controller management inside firmware.
- Security/trust chain: `secureboot_*`, `trustedboot_*`, `secvar_*`, `tpm_*`, `tss_*`, `mbedtls_*`, `x509_*`, `pkcs7_*`.
- Storage/flash path: `flash_*`, `ffs_*`, `blocklevel_*`, `mbox_flash_*`, `ipmi_hiomap_*`, plus ECC/XZ helpers.
- Memory/layout anchors: `__rodata_end`, `__trap_table_*`, `__dynamic_*`, `__sym_map_*`, `_sdata/_sbss/_end`, large BSS globals.

### Dependencies Visible in This Chunk
- Embedded crypto + parsing stack (mbedTLS, X.509, PKCS#7).
- TPM/TSS command marshaling/unmarshaling implementation.
- libfdt-style flat-device-tree helpers.
- Platform management stacks (IPMI, FSP, LPC, UART, I2C, XSCOM, OCC).
- Compression and firmware container helpers (`xz_*`, secure/trusted boot parsing).

### Integration Role
This symbol region shows `skiboot` as a monolithic firmware layer between QEMU PowerNV/real POWER hardware and the host OS:
- Exposes OPAL calls to the host.
- Owns PCI/interrupt/device-tree/runtime services.
- Includes board-specific probing/fixups and secure boot/trusted boot enforcement paths.

### Risks / Reverse-Engineering Caveats
- This is symbol-level metadata only; no control flow or call graph is present.
- Many repeated names (`__func__`, local/static duplicates) reduce direct traceability.
- Platform-specific behavior is table-driven; wrong table selection or slot mapping can cause subtle boot/device issues.
- Security-critical routines are present, but correctness/coverage cannot be judged from names alone.

### Study Notes
- Next pass should correlate:
  1. `__opal_table_start/end` with OPAL token handlers (`__e_opal_*` to `opal_*`).
  2. `__platforms_start/end` and `*_platform` structs to platform probe order.
  3. `secureboot/trustedboot/secvar/tpm` flow to flash/NVRAM backends.
  4. `phb3/phb4/npu2/xive` symbols to interrupt + PCI init sequence.
- If later chunks include string tables or relocation detail, use them to map symbol groups to compilation units.
