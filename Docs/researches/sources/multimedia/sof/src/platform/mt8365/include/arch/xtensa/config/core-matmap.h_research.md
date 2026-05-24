# Research: sources/multimedia/sof/src/platform/mt8365/include/arch/xtensa/config/core-matmap.h

Source group: `group-026057-898f4234d42a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/mt8365/include/arch/xtensa/config/core-isa.h`

- **Purpose**: Primary auto-generated Xtensa core capability map for MT8365 DSP (`hifi4_Aquila_E2_PROD`), used to compile HAL/arch code against the exact ISA, memory, interrupt, exception, cache, debug, and protection model.
- **Important symbols/config**:
  - ISA/features: little-endian, windowed registers (`64` AREGS), density/loops/debug enabled, exclusive/load-release ops enabled, no speculation.
  - DSP/FP profile: HiFi4 + HiFi4 VFPU enabled; single-precision FP enabled; no double-precision FP.
  - Memory/cache: I/D cache both `32 KiB`, line size `128`, D-cache writeback, no HW unaligned access support (`*_EXCEPTION=1`).
  - Local memories: 2 IRAMs (`0x40000000`, `0x40010000`, each `64 KiB`), 2 DRAMs (`0x1E000000`, `0x1E040000`, each `256 KiB`).
  - Interrupts: `25` total, 3 timers, levels 1–3 used, explicit per-interrupt type/level maps.
  - Exceptions/vectors: XEA2, relocatable vectors (`VECBASE`), fixed vector addresses around `0x40020400`.
  - Protection: no MMU/TLB path, MPU enabled (`32` entries, `4 KiB` alignment).
- **Dependencies**: Consumed via Xtensa HAL headers (`core.h`, `hal.h`) and used by startup, interrupt/vector, cache, and context-switch code.
- **Integration role**: Single source of truth for compile-time hardware assumptions in this platform’s Xtensa port.
- **Risks**:
  - Any mismatch with actual silicon/toolchain config can break low-level behavior silently.
  - Hardcoded vector/interrupt maps are fragile for firmware reuse across variants.
  - Unaligned access traps can cause subtle faults in packed-structure code.
- **Study notes**: Read together with `system.h`, `tie.h`, and linker/startup sources to validate memory map + vector placement consistency.

## `sources/multimedia/sof/src/platform/mt8365/include/arch/xtensa/config/core-matmap.h`

- **Purpose**: Defines memory attribute/cache-policy macros and MPU background mapping helpers for this core config.
- **Important symbols/config**:
  - Legacy cache attribute aliases (`XCHAL_CA_WRITEBACK`, `..._BYPASS`, `..._ILLEGAL`) built from `XTHAL_MEM_*` and `XTHAL_AR_*`.
  - `XCHAL_MPU_BACKGROUND_MAP(s)` defines two coarse regions (`0x00000000-0x7fffffff`, `0x80000000-0xffffffff`) using encoded rights/memtype values.
- **Dependencies**: Requires `XTHAL_*` constants (from Xtensa HAL headers) and caller-defined `XCHAL_MPU_BGMAP(...)` expansion macro.
- **Integration role**: Shared macro layer for MPU default region setup and legacy cache-attribute compatibility.
- **Risks**:
  - Semantics are macro-encoded; misuse of expansion macros can generate wrong MPU tables.
  - Rights/memtype numeric fields are opaque without HAL decoding context.
- **Study notes**: Trace actual `XCHAL_MPU_BGMAP` definitions/call sites to see real emitted MPU entries.

## `sources/multimedia/sof/src/platform/mt8365/include/arch/xtensa/config/defs.h`

- **Purpose**: Backward-compatibility umbrella header for older Xtensa releases.
- **Important symbols/config**: Under `__XTENSA__`, includes `xt_core.h`, `xt_misc.h`, `xt_booleans.h`.
- **Dependencies**: Xtensa toolchain headers under `<xtensa/tie/...>`.
- **Integration role**: Lets older code include one legacy header instead of newer granular headers.
- **Risks**: Can hide true include dependencies and encourage legacy patterns.
- **Study notes**: Prefer direct modern includes in new code paths; keep this for compatibility only.

## `sources/multimedia/sof/src/platform/mt8365/include/arch/xtensa/config/specreg.h`

- **Purpose**: Symbolic numeric IDs for Xtensa special registers used by inline asm/HAL code.
- **Important symbols/config**:
  - Core SR IDs (`LBEG/LEND/LCOUNT`, `SAR`, `PS`, `VECBASE`, `EXCCAUSE`, `CCOUNT`, `CCOMPARE_n`, etc.).
  - Breakpoint/debug registers (`IBREAKA_n`, `DBREAKA_n`, `DBREAKC_n`), exception save groups (`EPC_n`, `EPS_n`, `EXCSAVE_n`).
  - Alias bases (`IBREAKA`, `DBREAKA`, `EPC`, etc.) and interrupt read/set/clear aliases.
- **Dependencies**: Includes `xtensa/corebits.h` for bitfield definitions.
- **Integration role**: Centralizes register-number constants to avoid magic numbers in asm paths.
- **Risks**: Numeric mismatch with core configuration would corrupt low-level register access.
- **Study notes**: Cross-check with `core-isa.h` features (e.g., number of timers, misc regs, debug options) when debugging SR access issues.

## `sources/multimedia/sof/src/platform/mt8365/include/arch/xtensa/config/system.h`

- **Purpose**: System/board-level Xtensa config (software ABI/lib choices, memory map constants, cacheattr presets, vector sizes).
- **Important symbols/config**:
  - SW config: windowed ABI, Xtensa C library selection, floating-point ABI enabled.
  - Address map: cached/bypass I/O blocks, large RAM ranges, RAM-available range excluding vectors.
  - Cacheattr presets: generic/strict/trapnull/ISS/XT2000 constants.
  - Vector sizing metadata (`XSHAL_*_VECTOR_SIZE`, ROM flags).
- **Dependencies**: Uses `XTHAL_*` enums; logically coupled with core config and board/linker layout.
- **Integration role**: Bridges core HAL assumptions with system memory map and boot/vector layout policy.
- **Risks**:
  - Header itself warns it is unstable and should not be included by config-independent binaries.
  - XT2000/ISS compatibility constants may be misleading if reused blindly on real MT8365 targets.
- **Study notes**: Treat as board-config artifact; confirm actual linker script/startup use before relying on any address constant.

## `sources/multimedia/sof/src/platform/mt8365/include/arch/xtensa/config/tie-asm.h`

- **Purpose**: Assembly macros for saving/restoring optional/TIE and coprocessor state during context switching.
- **Important symbols/config**:
  - Save-area selector bitmasks (`XTHAL_SAS_*`).
  - `xchal_ncp_store/load`: handles non-CP state (`THREADPTR`, `BR`, `accreg_0/1`).
  - `xchal_cp1_store/load` (`AudioEngineLX`): saves/restores a large CP state block (`aed*`, `aep*`, `u*`, control uregs), aligned and offset-managed.
  - `XCHAL_*_NUM_ATMPS` temp-register requirements; empty macros for unconfigured CPs.
- **Dependencies**: Requires surrounding save-area helper macros (`xchal_sa_start`, `xchal_sa_align`) and CP instruction support from toolchain/ISA config.
- **Integration role**: Critical primitive used by RTOS/firmware context-switch and exception-save paths.
- **Risks**:
  - Any drift from `tie.h` save-area metadata can corrupt task context.
  - Pointer alignment and offset progression are strict; misuse causes silent memory corruption.
- **Study notes**: Validate save/restore ordering and byte size against `XCHAL_CP1_SA_SIZE`/`XCHAL_TOTAL_SA_SIZE` in `tie.h`.

## `sources/multimedia/sof/src/platform/mt8365/include/arch/xtensa/config/tie.h`

- **Purpose**: Compile-time metadata for TIE/custom coprocessor presence and save-area layout.
- **Important symbols/config**:
  - Coprocessor inventory: one CP (`AudioEngineLX`, CP1), mask `0x02`.
  - State sizing/alignment: CP1 save area `208` bytes, NCP `16`, total `224` aligned to `8`.
  - Structured save-area descriptors: `XCHAL_NCP_SA_LIST`, `XCHAL_CP1_SA_LIST` enumerating each saved register and properties.
  - Instruction length decode table: `XCHAL_BYTE0_FORMAT_LENGTHS`.
- **Dependencies**: Consumed by HAL/context frameworks that define `XCHAL_SA_REG(...)` expansion logic; must align with `tie-asm.h`.
- **Integration role**: Declarative schema that higher-level save/restore code generators/macros use for consistent state management.
- **Risks**:
  - Metadata/implementation mismatch with `tie-asm.h` breaks context integrity.
  - Large macro tables are error-prone for manual edits.
- **Study notes**: Treat as generated data; if hand-patching is unavoidable, update both descriptor and asm save/restore paths together.

