# Research: sources/multimedia/sof/app/overlays/wcl/fpga_overlay.conf

Source group: `group-025686-54461d92b9b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/app/overlays/wcl/fpga_overlay.conf`

### Purpose
This overlay sets FPGA-target runtime/build-time configuration for SOF app on a WCL path, mainly tuning clocking, logging overhead, memory behavior, and IPC timeout for that environment.

### Important symbols / configuration
- `CONFIG_SYS_CLOCK_HW_CYCLES_PER_SEC=19200000`  
  Sets system hardware cycle frequency to 19.2 MHz.
- `CONFIG_DAI_DMIC_HW_IOCLK=19200000`  
  Aligns DMIC DAI hardware I/O clock to 19.2 MHz.
- `CONFIG_SOF_LOG_LEVEL_ERR=y`  
  Restricts logging to error level to reduce runtime overhead.
- `CONFIG_SRAM_RETENTION_MODE=n`  
  Disables SRAM retention mode (comment indicates better LPSRAM/HPSRAM access time).
- `CONFIG_IDC_TIMEOUT_US=50000`  
  Sets inter-domain/inter-core timeout to 50 ms.

### Dependencies
- Relies on a Kconfig-style configuration system (SOF/Zephyr-style `CONFIG_*` symbols).
- Depends on platform support for 19.2 MHz system/DMIC clocks and the chosen SRAM mode behavior.
- `CONFIG_IDC_TIMEOUT_US` effectiveness depends on IDC implementation and scheduling behavior elsewhere in the stack.

### Integration role
- Acts as a board/target overlay that overrides defaults for FPGA validation/perf-sensitive runs.
- Coordinates clock assumptions across system and DMIC paths.
- Biases toward lower overhead and predictable behavior (reduced logs, explicit timeout).

### Risks / caveats
- Clock mismatch risk if other components assume a different base frequency.
- Error-only logs reduce observability for debugging non-fatal issues.
- Disabling SRAM retention may increase power cost or alter low-power behavior.
- Fixed 50 ms IDC timeout may be too strict or too lax depending on load and firmware timing.

### Study notes
- Verify where this overlay is included in the build (west/CMake/Kconfig merge order) to confirm precedence.
- Cross-check `CONFIG_DAI_DMIC_HW_IOCLK` usage in DMIC driver/path for derived timing assumptions.
- Compare with non-FPGA overlays to identify which changes are environment-specific vs generally recommended.

