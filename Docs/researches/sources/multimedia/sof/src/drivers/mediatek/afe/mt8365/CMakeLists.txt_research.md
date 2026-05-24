# Research: sources/multimedia/sof/src/drivers/mediatek/afe/mt8365/CMakeLists.txt

Source group: `group-025848-7c2141803500`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/drivers/mediatek/afe/mt8365/CMakeLists.txt`

**Purpose**
- Conditionally includes the MT8365 sine-generator driver source in the SOF build.

**Important symbols/configuration**
- `if(CONFIG_TEST_SGEN)` gate: only compiles this path when test sine generation is enabled.
- `add_local_sources(sof afe-sgen.c)`: adds [`afe-sgen.c`]( /home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/drivers/mediatek/afe/mt8365/afe-sgen.c ) to the `sof` target.

**Dependencies**
- Relies on Kconfig-style `CONFIG_TEST_SGEN` being defined upstream.

**Integration role**
- Build-time switch for a hardware test utility path, keeping production builds clean unless explicitly enabled.

**Risks**
- If `CONFIG_TEST_SGEN` is enabled unintentionally, test tone injection code is included and could affect audio routing/testing behavior.

**Study notes**
- Check where `CONFIG_TEST_SGEN` is set (board defconfig/test config) to understand when this code is active.

---

## FILE: `sources/multimedia/sof/src/drivers/mediatek/afe/mt8365/afe-sgen.c`

**Purpose**
- Implements MT8365 AFE sine tone generator control for test use (`TEST_SGEN`), including register programming for route, rate timing, amplitude/frequency dividers, and enable/disable.

**Important symbols/configuration**
- Public entry points:
- `afe_sinegen_enable()`
- `afe_sinegen_disable()`
- Test target is compile-time fixed:
- `#define TEST_SGEN_ID MT8365_MEMIF_DL1`
- Core helper:
- `mt8365_afe_sinegen_enable(uint32_t sgen_id, uint32_t rate, int enable)`
- Rate mapping:
- `mt8365_sinegen_timing(rate)` maps sample rate to `SGEN_CH_TIMING_*`; defaults to 48k on unknown rate and logs error.
- Register bitfield constants for `AFE_SGEN_CON0` and `AUDIO_TOP_CON0`:
- loopback mode (`AFE_SINEGEN_LB_MODE_*`)
- timing/freq/amp fields
- enable bit and top clock power-down bit
- Loopback/routing modes:
- `MT8365_SGEN_AWB`, `MT8365_SGEN_VUL`, `MT8365_SGEN_DL1`, `MT8365_SGEN_DL2`

**Dependencies**
- SOF platform/common headers:
- `<sof/drivers/afe-sgen.h>`, `<sof/lib/io.h>`, `<sof/lib/uuid.h>`, `<sof/trace/trace.h>`
- MT8365 platform headers:
- `<mt8365-afe-regs.h>`, `<mt8365-afe-common.h>`
- Hardware MMIO access through `io_reg_update_bits`/`io_reg_read` with `AFE_REG_BASE + offset`.
- Logging via trace UUID/context (`SOF_DEFINE_REG_UUID`, `DECLARE_TR_CTX`).

**Integration role**
- Acts as a platform-specific implementation behind generic AFE sinegen hooks (`afe_sinegen_enable/disable`), intended for validation/debug signal injection to selected MEMIF paths.

**Risks**
- Hardcoded `TEST_SGEN_ID` and fixed 48k in public wrappers reduce runtime flexibility.
- Default-on-invalid-rate fallback to 48k may hide caller mistakes.
- Enable path sets only specific fields; stale register state in other fields (e.g., mute bits) is not explicitly normalized.
- Test-only path can interfere with real audio source routing when enabled.

**Study notes**
- Verify `MT8365_MEMIF_*` enum definitions in platform headers to confirm mapping semantics.
- Cross-check `AFE_SGEN_CON0` bit layout in MT8365 datasheet to validate mask/shift correctness.
- Find call sites of `afe_sinegen_enable/disable` to understand when test tone is triggered in runtime/test flows.

