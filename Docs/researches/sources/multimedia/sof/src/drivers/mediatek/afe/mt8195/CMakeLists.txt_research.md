# Research: sources/multimedia/sof/src/drivers/mediatek/afe/mt8195/CMakeLists.txt

Source group: `group-025846-ec8d3cbafb9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/drivers/mediatek/afe/mt8195/CMakeLists.txt`

**Purpose**
- Conditionally includes the MT8195 sine-generator test source in the build.

**Important symbols/configuration**
- `CONFIG_TEST_SGEN`: gate for test sine generator support.
- `add_local_sources(sof afe-sgen.c)`: adds `afe-sgen.c` only when the test config is enabled.

**Dependencies**
- Build-system macro `add_local_sources`.
- Kconfig/config pipeline that defines `CONFIG_TEST_SGEN`.

**Integration role**
- Prevents test-only tone-generation code from being linked in normal builds unless explicitly enabled.

**Risks**
- If `CONFIG_TEST_SGEN` is enabled in non-test builds, test signal injection logic becomes available and may affect audio routing behavior.

**Study notes**
- This file is a strict build gate; runtime behavior is entirely in `afe-sgen.c`.

---

## FILE: `sources/multimedia/sof/src/drivers/mediatek/afe/mt8195/afe-sgen.c`

**Purpose**
- Implements MT8195 AFE sine tone generator control for test/debug usage, with fixed default target memif and 48 kHz enable/disable wrappers.

**Important symbols/configuration**
- `TEST_SGEN_ID` set to `MT8195_MEMIF_DL2` (compile-time routing target).
- Register bitfield masks/shifts for:
  - clock power (`AUDIO_TOP_CON0`, `AUDIO_TML_PD_*`)
  - sinegen config (`AFE_SINEGEN_CON0/1/2`, freq/amp/timing/enable/lb mode fields).
- Timing map:
  - `mt8195_sinegen_timing(rate)` maps many sample rates (8k..384k + 44.1k family) to HW timing enums; defaults to 48k on unknown rate.
- Core control:
  - `mt8195_afe_sinegen_enable(sgen_id, rate, enable)` programs loopback mode, timing, freq div, amp div, and clock/enable bits.
- Public hooks:
  - `afe_sinegen_enable()` and `afe_sinegen_disable()` call core function with `TEST_SGEN_ID`, `48000`, and enable flag.

**Dependencies**
- SOF infra: `io_reg_update_bits`, `io_reg_read`, trace/UUID macros.
- MT8195 platform headers:
  - `mt8195-afe-regs.h` for register offsets.
  - `mt8195-afe-common.h` for memif IDs and base definitions.
- Assumes `AFE_BASE_ADDR` addressing and valid MMIO access.

**Integration role**
- Acts as test-only driver-side utility to inject generated sine data into selected memif paths (UL4/UL5/DL2/DL3), likely for audio path validation without external source.

**Risks**
- Hard-coded `TEST_SGEN_ID` and 48 kHz in public wrappers reduce flexibility and can mislead usage if different path/rate expected.
- Unknown rate silently falls back to 48 kHz (only logs error), which may mask configuration mistakes.
- Clock gating is toggled directly; if shared with other users, disable path could conflict unless higher-level ownership exists.
- Duplicate includes of MT8195 headers appear in-file (harmless but noisy/maintenance smell).

**Study notes**
- Useful focal points for deeper review:
  - Where `afe_sinegen_enable/disable` are invoked in boot/test flow.
  - Whether `CONFIG_TEST_SGEN` is constrained to debug/test profiles only.
  - Concurrency/ownership expectations for `AUDIO_TOP_CON0` and sinegen registers.

