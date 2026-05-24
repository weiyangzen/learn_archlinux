# Research: sources/multimedia/sof/app/overlays/mtl/fpga_overlay.conf

Source group: `group-025683-d11376fdaf48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/app/overlays/mtl/dax_overlay.conf`

**Purpose**
- Platform overlay for Meteor Lake (`mtl`) builds enabling Dolby DAX audio processing and related runtime/debug settings.

**Important symbols / configuration**
- `CONFIG_COMP_MODULE_ADAPTER=y`: Enables module adapter component framework (likely needed for packaged/extensible processing modules).
- `CONFIG_COMP_DOLBY_DAX_AUDIO_PROCESSING=y`: Turns on Dolby DAX processing component.
- `CONFIG_COMP_DOLBY_DAX_AUDIO_PROCESSING_MOCK=n`: Forces real implementation, not mock.
- `CONFIG_KCPS_DYNAMIC_CLOCK_CONTROL=n`: Disables dynamic clock control path (static behavior expected).
- `CONFIG_SOF_STACK_SIZE=8192`: Enlarged stack budget for DSP tasks.
- `CONFIG_IDC_TIMEOUT_US=50000`: Inter-core/inter-domain communication timeout set to 50 ms.
- LLEXT block:
  - `CONFIG_LLEXT_HEAP_SIZE=32`: Tiny heap reserved for loadable extensions.
  - `CONFIG_LLEXT_EXPERIMENTAL=n`: Explicitly disabled for MTL due to known issue (comment links upstream issue).
- Logging:
  - `CONFIG_LOG_BUFFER_SIZE=8192`
  - `CONFIG_MTRACE_LOG_CACHE_BUF_SIZE=12288`

**Dependencies**
- Depends on SOF component system (`COMP_*`) and Dolby DAX integration being present in the build tree/toolchain.
- `MODULE_ADAPTER` is a prerequisite-style enabler for modular processing components.
- Logging/mtrace settings rely on runtime log infrastructure.

**Integration role**
- Specializes base MTL firmware config for DAX-enabled SKU/use case.
- Balances feature enablement (DAX) with stability constraints (LLEXT experimental off).

**Risks**
- Real (non-mock) DAX path may increase binary/runtime resource pressure.
- `LLEXT_HEAP_SIZE=32` is very small; any future extension use could fail quickly.
- Static clock-control choice may hurt power/perf flexibility.
- Large log buffers can consume scarce memory on DSP targets.

**Study notes**
- Track status of SOF issue `#10370` before re-enabling `CONFIG_LLEXT_EXPERIMENTAL`.
- Compare stack/log sizing against non-DAX MTL overlays to understand memory tradeoffs.

---

## `sources/multimedia/sof/app/overlays/mtl/dts_overlay.conf`

**Purpose**
- MTL overlay for DTS production path, selecting prebuilt DTS library behavior and related processing components.

**Important symbols / configuration**
- `CONFIG_COMP_STUBS=n`: Disables stubs; indicates production/non-placeholder component path.
- `CONFIG_GOOGLE_RTC_AUDIO_PROCESSING_MOCK=y`: Keeps Google RTC processing mocked (marked WIP in comment).
- `CONFIG_COMP_IIR=y`: Enables IIR filter component.
- `CONFIG_COMP_MODULE_ADAPTER=y`: Enables module adapter framework.
- `CONFIG_DTS_CODEC=y`: Enables DTS codec support.

**Dependencies**
- Requires DTS codec integration artifacts (likely proprietary/prebuilt per comment).
- Module adapter + codec component framework must be available in SOF app build.
- Mocked Google RTC implies no dependency on full RTC processing library yet.

**Integration role**
- Defines a “production DTS” flavor while isolating unfinished RTC processing via mock.
- Acts as feature-selection overlay layered on top of base MTL config.

**Risks**
- Mixing production DTS path with mocked RTC can create test-vs-production behavior gaps.
- Disabling stubs removes fallback behavior; missing real components may fail build/runtime earlier.
- IIR + codec enablement can increase CPU/memory load depending on pipeline usage.

**Study notes**
- Verify where `CONFIG_GOOGLE_RTC_AUDIO_PROCESSING_MOCK` is consumed to understand coverage limits.
- Check whether DTS overlay is mutually exclusive with DAX overlay in build/CI matrix.

---

## `sources/multimedia/sof/app/overlays/mtl/fpga_overlay.conf`

**Purpose**
- MTL FPGA-targeted timing/memory behavior overlay for firmware bring-up and validation on FPGA platform.

**Important symbols / configuration**
- `CONFIG_SYS_CLOCK_HW_CYCLES_PER_SEC=19200000`: System clock set to 19.2 MHz.
- `CONFIG_DAI_DMIC_HW_IOCLK=19200000`: DMIC I/O clock aligned to 19.2 MHz.
- `CONFIG_XTENSA_CCOUNT_HZ=40000000`: Xtensa cycle counter frequency declared as 40 MHz.
- `CONFIG_SRAM_RETENTION_MODE=n`: Disables SRAM retention mode; comment says it improves LPSRAM/HPSRAM access time.
- `CONFIG_IDC_TIMEOUT_US=50000`: IDC timeout at 50 ms.

**Dependencies**
- Assumes FPGA platform clocking model; these values must match FPGA design/board setup.
- Affects drivers and timing-sensitive DSP/DAI paths that consume these clock definitions.

**Integration role**
- Provides hardware-specific overrides for FPGA execution environment, separate from production silicon timing/power assumptions.
- Supports stable communication and memory access characteristics during FPGA testing.

**Risks**
- Mismatched clock declarations can cause timing drift, bad timestamps, or peripheral misbehavior.
- Disabling SRAM retention may improve access latency but can impact low-power behavior assumptions.
- IDC timeout may mask latency problems if too high, or cause false failures if too low for FPGA slowness.

**Study notes**
- Cross-check these clock constants against MTL FPGA platform docs/board configuration.
- Compare with non-FPGA MTL overlay values to identify which constraints are FPGA-only versus generally required.

