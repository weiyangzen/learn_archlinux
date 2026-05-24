# Research: sources/multimedia/sof/src/platform/imx8m/include/arch/xtensa/config/core-matmap.h

Source group: `group-025973-c3921eb746c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/platform/imx8m/include/arch/xtensa/config/core-isa.h`
- **Purpose:** Auto-generated core capability map for this Xtensa target (`hifi4_mscale_v0_0_2_prod`), used as compile-time truth for ISA, memory hierarchy, interrupts, vectors, debug, and MMU behavior.
- **Important symbols/config:** `XCHAL_HAVE_WINDOWED=1`, `XCHAL_HAVE_HIFI4=1`, `XCHAL_HAVE_HIFI4_VFPU=1`, `XCHAL_HAVE_FP=1` (single-precision only), I/D cache sizes (`32KB`/`48KB`, write-back), unaligned load/store exceptions enabled, `XCHAL_NUM_INTERRUPTS=32`, vector base reset `0x3B6F8400`, identity-map style MMU flags (`XCHAL_HAVE_TLBS=1`, `XCHAL_HAVE_IDENTITY_MAP=1`, `XCHAL_HAVE_CACHEATTR=0`).
- **Dependencies:** Included via `xtensa/config/core.h`; references `XTHAL_INTTYPE_*`/`XTHAL_TIMER_UNCONFIGURED` types from Xtensa HAL headers.
- **Integration role:** Drives conditional compilation in HAL/RTOS/low-level DSP code (context handling, interrupt routing, cache ops, vector placement, memory-region assumptions).
- **Risks:** Manual edits can desynchronize software from silicon; hardcoded vector/RAM addresses and interrupt levels are safety-critical; privileged/non-privileged split (`XTENSA_HAL_NON_PRIVILEGED_ONLY`) can cause missing defs if include model is wrong.
- **Study notes:** Treat as generated hardware contract; verify all low-level assumptions against these macros before changing startup, linker, ISR, or cache/MMU code.

### FILE: `sources/multimedia/sof/src/platform/imx8m/include/arch/xtensa/config/core-matmap.h`
- **Purpose:** Defines cache-attribute encodings and fixed TLB mapping model for this core.
- **Important symbols/config:** Cache attribute tables (`XCHAL_FCA_LIST`, `XCHAL_LCA_LIST`, `XCHAL_SCA_LIST`), key CA values (`BYPASS=2`, `WRITEBACK=4`, `ILLEGAL=15`), ITLB/DTLB each 1 way, 8 entries, no auto-refill, only 2^29 page size (512MB), constant VPN/PPN slot mappings.
- **Dependencies:** Semantically derived from `core-isa.h`; uses Xtensa HAL cache-access mode constants (`XTHAL_*AM_*`) and separator macro `XCHAL_SEP`.
- **Integration role:** Used by low-level memory-init/protection code and tooling that needs static translation/access-mode interpretation.
- **Risks:** Very coarse page granularity and static mappings make region mistakes expensive; unsupported page-size selection behavior is explicitly undefined.
- **Study notes:** This is effectively a fixed segment map, not a pageable MMU setup; pair with `core-isa.h` MMU flags when auditing addressability bugs.

### FILE: `sources/multimedia/sof/src/platform/imx8m/include/arch/xtensa/config/defs.h`
- **Purpose:** Backward-compatibility umbrella header for older Xtensa software.
- **Important symbols/config:** `_XTENSA_BASE_HEADER` guard; includes `xt_core.h`, `xt_misc.h`, `xt_booleans.h` only when `__XTENSA__` is defined.
- **Dependencies:** Requires Xtensa toolchain headers under `xtensa/tie/`.
- **Integration role:** Lets legacy code include one file and still obtain a minimal TIE/core definition set.
- **Risks:** Easy to over-assume coverage; it intentionally exposes only a subset and may hide missing explicit includes until porting.
- **Study notes:** Prefer modern explicit headers in new code; keep this for compatibility shims.

### FILE: `sources/multimedia/sof/src/platform/imx8m/include/arch/xtensa/config/specreg.h`
- **Purpose:** Symbolic names for Xtensa special register numbers.
- **Important symbols/config:** Register IDs for loop regs, breakpoints, exception state (`EPC_*`, `EPS_*`, `EXCSAVE_*`), interrupt regs (`INTERRUPT`, `INTENABLE`, `INTSET`, `INTCLEAR`), timers (`CCOUNT`, `CCOMPARE_*`), and aliases for register series bases.
- **Dependencies:** Includes `xtensa/corebits.h` for associated bitfields.
- **Integration role:** Used by low-level C/asm (RSR/WSR/RUR/WUR style access) so code can use symbolic names instead of raw numeric IDs.
- **Risks:** Numeric IDs are architecture/config-sensitive; misuse in generic code can break on different cores.
- **Study notes:** Pair with `core-isa.h` feature flags before touching special registers that may be optional.

### FILE: `sources/multimedia/sof/src/platform/imx8m/include/arch/xtensa/config/system.h`
- **Purpose:** System/board configuration header (memory map + software options), explicitly marked unstable and not for config-independent binaries.
- **Important symbols/config:** ABI/library choices (`XSHAL_ABI_WINDOWED`, `XTHAL_CLIB_NEWLIB`), floating-point ABI enabled, ROM/RAM/IO address regions, cacheattr presets (`ALLVALID`, `STRICT`, `TRAPNULL`, `XT2000`), vector sizes and ROM/RAM placement flags.
- **Dependencies:** Coupled to Xtensa HAL semantics for cache attributes and vector model; complements core-level headers rather than replacing them.
- **Integration role:** Guides BSP/startup/linker/runtime cache-init behavior for this system memory map.
- **Risks:** Header itself warns against broad inclusion; contains legacy/board-specific presets (e.g., XT2000) that can be misapplied.
- **Study notes:** Use for platform bring-up/reference only; keep core-generic code insulated from this file.

### FILE: `sources/multimedia/sof/src/platform/imx8m/include/arch/xtensa/config/tie-asm.h`
- **Purpose:** Assembler macros for saving/restoring optional non-CP and coprocessor (AudioEngineLX) state.
- **Important symbols/config:** Save-area selection masks (`XTHAL_SAS_*`), `xchal_ncp_store/load` (THREADPTR, BR, SCOMPARE1 path), `xchal_cp1_store/load` for AudioEngineLX state (208-byte CP1 area), empty store/load stubs for unconfigured CPs.
- **Dependencies:** Relies on surrounding Xtensa HAL asm framework macros (`xchal_sa_start`, `xchal_sa_align`) and AE instructions/registers.
- **Integration role:** Critical in exception handling, task switch, and any context preservation path involving HiFi/AE state.
- **Risks:** Alignment/offset discipline is strict (4-byte for NCP, 8-byte for CP1); mismatched macro usage or partial save/select masks can silently corrupt context.
- **Study notes:** Audit together with `tie.h` save-area metadata; keep store/load symmetry and offsets consistent.

### FILE: `sources/multimedia/sof/src/platform/imx8m/include/arch/xtensa/config/tie.h`
- **Purpose:** C-side metadata for TIE/copressor configuration and save-area layout.
- **Important symbols/config:** `XCHAL_CP_NUM=1`, CP1 is `AudioEngineLX`, `XCHAL_CP1_SA_SIZE=208`, NCP save area size `12`, total save area `224`; detailed register inventory via `XCHAL_NCP_SA_LIST` and `XCHAL_CP1_SA_LIST`; instruction-length decode table `XCHAL_BYTE0_FORMAT_LENGTHS`.
- **Dependencies:** Consumed by HAL/context/debug tooling via caller-defined `XCHAL_SA_REG` expansion; tightly coupled to `tie-asm.h` implementation.
- **Integration role:** Single metadata source for state-save sizing, layout generation, and register-introspection support.
- **Risks:** Any divergence from actual asm save/restore order/size causes ABI breakage in context switching; large macro tables are error-prone to hand-edit.
- **Study notes:** Treat as generated schema; validate CP/NCP size+alignment expectations in scheduler/ISR stacks against these constants.

