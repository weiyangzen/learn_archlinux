# Research: sources/multimedia/sof/src/drivers/mediatek/afe/mt8188/CMakeLists.txt

Source group: `group-025845-b7075adbd1f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/drivers/mediatek/afe/mt8188/CMakeLists.txt`

- **Purpose:** Conditionally includes the MT8188 sine-generator test driver in the SOF build.
- **Important symbols/configuration:** `CONFIG_TEST_SGEN` gates `add_local_sources(sof afe-sgen.c)`.
- **Dependencies:** Relies on Kconfig/CMake config propagation so `CONFIG_TEST_SGEN` is defined for test builds.
- **Integration role:** Acts as the build-time switch that keeps test-only tone-generator code out of normal firmware images unless explicitly enabled.
- **Risks:** If `CONFIG_TEST_SGEN` is enabled accidentally in production configs, test tone injection paths become compiled in.
- **Study notes:** Verify where `CONFIG_TEST_SGEN` is defined and whether CI has a guard preventing accidental enablement in release profiles.

## FILE: `sources/multimedia/sof/src/drivers/mediatek/afe/mt8188/afe-sgen.c`

- **Purpose:** Implements a MediaTek MT8188 AFE sine tone generator control path for test loopback into selected MEMIF endpoints.
- **Important symbols/configuration:**  
  - `TEST_SGEN_ID` (hardcoded `MT8188_MEMIF_DL2`) selects target memif for test tone routing.  
  - Register-field masks/shifts for `AUDIO_TOP_CON0`, `AFE_SINEGEN_CON0/1/2`.  
  - `mt8188_sinegen_timing(rate)` maps sample rate to hardware timing enum; defaults to 48k on invalid rate.  
  - `mt8188_afe_sinegen_enable(sgen_id, rate, enable)` is the core enable/disable sequence.  
  - Public entry points: `afe_sinegen_enable()` and `afe_sinegen_disable()` (fixed to 48 kHz and `TEST_SGEN_ID`).
- **Dependencies:**  
  - SOF infra: `io_reg_update_bits`, `io_reg_read`, UUID/trace macros (`SOF_DEFINE_REG_UUID`, `DECLARE_TR_CTX`, `tr_dbg`, `tr_err`).  
  - MT8188 platform headers: `mt8188-afe-reg.h` and `mt8188-afe-common.h` for base address and MEMIF/register constants.  
- **Integration role:** Test helper driver likely invoked by broader AFE test hooks (`<sof/drivers/afe-sgen.h>` API), configuring clock, loopback mode, timing, freq/amp dividers, and enable bit in hardware registers.
- **Risks:**  
  - Test-only hardcoded behavior (`TEST_SGEN_ID`, fixed 48k in public APIs) limits flexibility and can misroute audio if used unintentionally.  
  - Minimal validation: invalid `rate` silently coerced to 48k; invalid `sgen_id` only logs and returns.  
  - Clock power bit toggling (`AUDIO_TML_PD`) may interact with other users if not reference-counted elsewhere.  
  - Mute fields are defined but unused; no explicit channel mute/unmute handling.
- **Study notes:**  
  - Confirm call sites of `afe_sinegen_enable/disable` to understand when this path is active.  
  - Cross-check MEMIF IDs (`MT8188_MEMIF_*`) against enum values in platform headers to ensure loopback mapping correctness.  
  - Inspect whether concurrent AFE clients synchronize register access, since this code performs direct bit updates without local locking.

