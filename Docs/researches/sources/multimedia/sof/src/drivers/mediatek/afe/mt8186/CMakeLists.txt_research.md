# Research: sources/multimedia/sof/src/drivers/mediatek/afe/mt8186/CMakeLists.txt

Source group: `group-025844-be2b44be2549`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/drivers/mediatek/afe/mt8186/CMakeLists.txt`

- **Purpose**: Conditionally includes MT8186 sine-generator test source into the `sof` build.
- **Important configuration**:
  - `CONFIG_TEST_SGEN`: build gate.
  - `add_local_sources(sof afe-sgen.c)`: only compiles `afe-sgen.c` when the test option is enabled.
- **Dependencies**: SOF build system macros (`add_local_sources`) and Kconfig-style symbol `CONFIG_TEST_SGEN`.
- **Integration role**: Keeps test-only signal generator code out of normal builds unless explicitly enabled.
- **Risks**:
  - If `CONFIG_TEST_SGEN` is accidentally enabled in production configs, test-path code can alter audio routing behavior.
- **Study notes**:
  - Confirm where `CONFIG_TEST_SGEN` is defined/defaulted to understand activation scope across platforms.

## FILE: `sources/multimedia/sof/src/drivers/mediatek/afe/mt8186/afe-sgen.c`

- **Purpose**: Implements MT8186 AFE sine tone generator control for test scenarios, including register programming for routing, timing, amplitude/frequency dividers, and enable/disable.
- **Important symbols/configuration**:
  - `TEST_SGEN_ID` (default `MT8186_MEMIF_UL1`): fixed target memif for tone injection.
  - `mt8186_sinegen_timing(rate)`: maps sample rates to HW timing enums; defaults to 48 kHz on invalid rate.
  - `mt8186_afe_sinegen_enable(sgen_id, rate, enable)`: core routine for clock, loopback mode, timing, freq/amp settings, and generator on/off.
  - Public entry points: `afe_sinegen_enable()` / `afe_sinegen_disable()` use fixed params (`TEST_SGEN_ID`, `48000`).
  - Logging/trace: `SOF_DEFINE_REG_UUID`, `DECLARE_TR_CTX`, `tr_dbg`, `tr_err`.
- **Dependencies**:
  - SOF infra: `afe-sgen.h`, `io.h`, `uuid.h`, `trace.h`.
  - MT8186 platform headers: `mt8186-afe-regs.h`, `mt8186-afe-common.h`.
  - Low-level MMIO helpers: `io_reg_update_bits`, `io_reg_read`, and `AFE_BASE_ADDR`.
- **Integration role**:
  - Acts as a platform-specific test utility under AFE driver area; likely invoked by generic test hooks via `afe_sgen.h`.
  - Programs `AUDIO_TOP_CON0`, `AFE_SINEGEN_CON0`, `AFE_SINEGEN_CON2` to inject synthetic tone into selected UL/DL memif path.
- **Risks**:
  - Hardcoded `TEST_SGEN_ID` and fixed 48 kHz in public wrappers reduce flexibility and may mismatch active pipeline rate.
  - Invalid rate silently falls back to 48 kHz (with error log), which can hide configuration mistakes.
  - Direct register writes assume exclusive control; no visible locking/serialization in this file.
  - Test tone routing can disrupt real capture/playback paths if enabled unexpectedly.
- **Study notes**:
  - Verify `MT8186_MEMIF_*` IDs and loopback values (`0x96`, `0x86`, etc.) against hardware docs.
  - Check call sites of `afe_sinegen_enable/disable` to understand lifecycle and guard conditions.
  - Confirm power/clock side effects of `AUDIO_TML_PD` bit toggling with broader AFE power management.

