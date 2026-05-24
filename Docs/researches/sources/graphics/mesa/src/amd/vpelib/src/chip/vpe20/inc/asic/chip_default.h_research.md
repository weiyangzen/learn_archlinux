# Research: sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/inc/asic/chip_default.h

Source group: `group-020757-9c8991235825`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/inc/asic/chip_default.h`

- **Purpose:** Defines reset/default values for a very large set of VPE 2.0 hardware registers as C macros (`mm<REG>_DEFAULT`). It is a data header, not executable logic.
- **Structure:** Grouped by hardware block comments (`VPEC`, `CDC`, `VPCNVC_CFG`, `VPDSCL`, `VPCM`, `VPDPP`, `VPMPC`, `VPMPCC`, `VPFMT`, `VPOPP`, etc.), matching the VPE display/video pipeline stages.
- **Important symbols/configuration:**  
  - Core engine/control defaults (e.g., `mmVPEC_*_DEFAULT`, `mmVPEC_CNTL_DEFAULT`, queue controls, power/clock gating, watchdog, perf counters).  
  - Per-instance pipeline defaults (suffix patterns like `...0_...`, `...1_...`, queue0..queue7), indicating replicated HW units.  
  - Color/scaler/gamma path defaults (`VPCNVC`, `VPDSCL`, `VPCM`, `VPMPCC_*OGAM*`, `*MCM*`, `*RMCM*`) showing baseline identity/disabled behavior in many blocks (`0x0000`) plus selected nonzero safe boot values.
- **Dependencies:**  
  - Only preprocessor-level dependency (include guard).  
  - Practical dependency on matching register-name ecosystem across other ASIC headers/source that program MMIO (same `mm...` naming convention).  
  - Likely auto-generated from register specs; manual semantic coupling is minimal but naming coupling is strict.
- **Integration role:**  
  - Serves as canonical default-value catalog for VPE20 bring-up/reset assumptions and possibly init-table generation/validation in driver code.  
  - Enables code to reference symbolic defaults instead of hardcoding literals when restoring/resetting blocks.
- **Risks/quality concerns:**  
  - Contains many repeated macro definitions with identical names and values (e.g., duplicated `CFG0/CFG1` lines). Identical redefines are usually tolerated, but this is brittle and can trigger warnings depending on toolchain flags.  
  - Extremely large flat macro list is hard to review manually; high risk of silent drift vs RTL/spec if not regenerated from source-of-truth.  
  - No type/width enforcement at macro level; misuse in call sites can cause truncation/sign issues if not masked/cast there.
- **Study notes:**  
  - Treat this as generated register metadata; avoid hand edits unless regeneration pipeline is unavailable.  
  - When tracing a feature path, navigate by block headers first, then by instance suffix (`0/1`, `TOP/BOT`, queue index).  
  - For debugging mismatched behavior after reset, compare programmed values against these defaults block-by-block, especially nonzero defaults in control, LUT control, power, and clock-gating registers.

