# Research: sources/multimedia/sof/app/overlays/lnl/fpga_overlay.conf

Source group: `group-025681-ef92c431d8dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/app/overlays/lnl/fpga_overlay.conf`

**Purpose**
- Board/platform-specific overlay config for an LNL FPGA target in SOF app builds.
- Overrides timing, memory, and IPC-related Kconfig values to match FPGA runtime characteristics.

**Important symbols / configuration**
- `CONFIG_SYS_CLOCK_HW_CYCLES_PER_SEC=19200000`
  - Sets system hardware clock frequency baseline to 19.2 MHz.
- `CONFIG_DAI_DMIC_HW_IOCLK=19200000`
  - Aligns DMIC hardware IO clock to 19.2 MHz, likely to keep digital mic path timing coherent with platform clocking.
- `CONFIG_XTENSA_CCOUNT_HZ=40000000`
  - Sets Xtensa cycle counter frequency to 40 MHz (different from sys clock), important for timing math/profiling.
- `CONFIG_SRAM_RETENTION_MODE=n`
  - Explicitly disables SRAM retention mode; comment indicates this improves LPSRAM/HPSRAM access time.
- `CONFIG_IDC_TIMEOUT_US=50000`
  - Inter-domain communication timeout set to 50 ms.

**Dependencies**
- Depends on SOF/Kconfig infrastructure and symbols being defined in the build system.
- Assumes LNL FPGA clock tree / CPU counter behavior that justifies `19.2 MHz` and `40 MHz` split.
- Affects modules using Zephyr/SOF timing APIs, DMIC DAI config, SRAM power/retention behavior, and IDC paths.

**Integration role**
- Acts as an overlay layer applied on top of base app config for this target.
- Ensures runtime timing constants and memory behavior are target-correct for FPGA bring-up/testing.
- Helps avoid generic defaults that could break audio timing or cross-core communication on emulation/proto hardware.

**Risks / watchpoints**
- Mismatched frequency constants can cause subtle timing drift, bad timeout behavior, or incorrect profiling.
- Disabling SRAM retention may increase power usage or alter low-power behavior compared with silicon targets.
- `IDC_TIMEOUT_US=50000` may mask latency issues (too large) or cause false failures (too small) if platform behavior changes.

**Study notes**
- Verify where this overlay is selected in build presets for LNL FPGA.
- Cross-check consumers of `CONFIG_XTENSA_CCOUNT_HZ` vs `CONFIG_SYS_CLOCK_HW_CYCLES_PER_SEC` to confirm expected dual-clock assumptions.
- Compare against non-FPGA LNL overlays to isolate FPGA-only deltas and rationale.

