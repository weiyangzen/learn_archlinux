# Research: sources/virtualization-containers/qemu/include/hw/or1k/boot.h

Source group: `group-036406-285d21d22d10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/include/hw/or1k/boot.h`

### Purpose
Public header for OpenRISC (or1k) boot-loading helpers in QEMU. It declares interfaces used by machine code to load boot artifacts (kernel, initrd, FDT) into guest memory and return key boot addresses/state.

### Important symbols / configuration
- `openrisc_load_kernel(ram_addr_t ram_size, const char *kernel_filename, uint32_t *bootstrap_pc) -> hwaddr`
  - Likely loads kernel image into guest RAM and outputs bootstrap entry PC via `bootstrap_pc`.
- `openrisc_load_initrd(void *fdt, const char *filename, hwaddr load_start, uint64_t mem_size) -> hwaddr`
  - Likely loads initrd blob with placement constrained by memory bounds and possibly updates/uses FDT metadata.
- `openrisc_load_fdt(MachineState *ms, void *fdt, hwaddr load_start, uint64_t mem_size) -> uint32_t`
  - Likely finalizes/loads device tree blob for boot and returns an address/offset value used by firmware/kernel handoff.

Header guard: `OR1K_BOOT_H`.

### Dependencies
- `exec/cpu-defs.h` for QEMU address/types (`hwaddr`, `ram_addr_t`).
- `hw/core/boards.h` for `MachineState`.
- Uses fixed-width integer types (`uint32_t`, `uint64_t`) for ABI-stable boot parameters.

### Integration role
Acts as the contract between OpenRISC machine/board setup code and boot helper implementation (in a corresponding `.c` source). Enables board init paths to orchestrate kernel/initrd/FDT loading consistently.

### Risks / edge considerations
- Pointer outputs (`bootstrap_pc`, `fdt`) require valid, initialized caller-owned memory.
- Address-size mismatches (`uint32_t` PC vs `hwaddr`/`uint64_t` memory sizes) may be sensitive on unusual memory layouts.
- `void *fdt` is untyped; misuse/corruption risks depend on caller discipline.
- Error semantics are not visible in header (e.g., sentinel return values), so callers must follow implementation-specific conventions.

### Study notes
- Next file to inspect: corresponding implementation file for return-value/error behavior and exact load-address policy.
- Verify where these APIs are invoked in OpenRISC board init to understand boot sequence ordering and FDT handoff expectations.

