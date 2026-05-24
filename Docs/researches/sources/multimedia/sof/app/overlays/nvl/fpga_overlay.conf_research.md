# Research: sources/multimedia/sof/app/overlays/nvl/fpga_overlay.conf

Source group: `group-025684-16f79a72fdbd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/app/overlays/nvl/fpga_overlay.conf`

**Purpose**
- Kconfig overlay for an `nvl` FPGA target in SOF app builds.
- Overrides timing, clock, logging, and IPC timeout settings to match this hardware/simulation environment.

**Important symbols / configuration**
- `CONFIG_SYS_CLOCK_HW_CYCLES_PER_SEC=19200000`
  - Sets Zephyr/SOF system hardware clock rate to 19.2 MHz.
- `CONFIG_DAI_DMIC_HW_IOCLK=19200000`
  - Sets DMIC DAI IO clock to 19.2 MHz, likely aligning audio digital mic timing with platform clocking.
- `CONFIG_XTENSA_CCOUNT_HZ=40105000`
  - Declares Xtensa cycle counter frequency as 40.105 MHz; used for cycle-based timing/profiling.
- `CONFIG_SOF_LOG_LEVEL_ERR=y`
  - Restricts logs to error level only, reducing runtime logging overhead.
- `CONFIG_IDC_TIMEOUT_US=50000`
  - Sets IDC timeout to 50 ms.

**Dependencies**
- Consumed by SOF/Zephyr Kconfig merge flow (overlay applied on top of base `.conf`).
- Timing-sensitive behavior depends on Xtensa arch support (`CCOUNT`) and driver expectations for clock rates.
- DMIC path depends on DAI/DMIC driver using `CONFIG_DAI_DMIC_HW_IOCLK`.

**Integration role**
- Platform specialization layer: adapts a generic build to FPGA `nvl` runtime characteristics.
- Helps keep runtime stable/perf-oriented on FPGA by lowering log overhead and tuning IPC timeout.

**Risks / watch points**
- Clock mismatch risk if `SYS_CLOCK`, `DMIC_IOCLK`, and real FPGA clocks diverge.
- Different `SYS_CLOCK` vs `CCOUNT_HZ` values can confuse latency/perf interpretation if assumptions of equivalence exist.
- Error-only logging reduces observability for debugging non-fatal issues.
- IDC timeout may be too short/long depending on FPGA load and firmware scheduling behavior.

**Study notes**
- Verify where this overlay is selected in build scripts/board config to confirm activation path.
- Cross-check consumers of `CONFIG_XTENSA_CCOUNT_HZ` and `CONFIG_SYS_CLOCK_HW_CYCLES_PER_SEC` for timing math assumptions.
- Review DMIC driver init path to ensure 19.2 MHz is expected for this target.
- Compare with non-FPGA overlays to understand what is uniquely required by `nvl`.

