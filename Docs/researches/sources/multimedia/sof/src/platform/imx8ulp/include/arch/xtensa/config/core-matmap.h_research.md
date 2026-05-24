# Research: sources/multimedia/sof/src/platform/imx8ulp/include/arch/xtensa/config/core-matmap.h

Source group: `group-025986-11dd3386438d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/imx8ulp/include/arch/xtensa/config/core-isa.h`
- **Purpose:** Auto-generated core capability map for this Xtensa target (`hifi4_nxp2_ulp_prod`), used by HAL/low-level code to compile feature- and layout-specific paths.
- **Important symbols/configuration:**  
  `XCHAL_HAVE_*` ISA feature flags (windowed ABI, loops, MAC16, FP, HiFi4); cache geometry (`XCHAL_ICACHE_SIZE=32KB`, `XCHAL_DCACHE_SIZE=64KB`, line size 128B); local IRAM/DRAM windows (`0x21170000`, `0x21180000`); interrupt topology (32 IRQs, level masks/types); exception vectors (`XEA2`, `VECBASE=0x21170400`); MMU mode (`HAVE_TLBS=1`, identity-map style, no PTP MMU).
- **Dependencies:** Consumed by Xtensa HAL headers/macros (`xtensa/hal.h`, `core-matmap.h`, interrupt/exception code, context switch code).
- **Integration role:** Central truth source for conditional compilation across SOF platform startup, interrupt dispatch, cache setup, vector placement, and DSP-optimized codegen.
- **Risks:** Changing these constants manually can desynchronize software from hardware build ID/config IDs; interrupt/vector constants are safety-critical; misusing privileged-only section (`XTENSA_HAL_NON_PRIVILEGED_ONLY`) can break user-mode builds.
- **Study notes:** Treat as generated artifact; verify runtime assumptions against `XCHAL_BUILD_UNIQUE_ID` and `XCHAL_HW_CONFIGID*` when debugging platform mismatches.

### `sources/multimedia/sof/src/platform/imx8ulp/include/arch/xtensa/config/core-matmap.h`
- **Purpose:** Defines cache-attribute encodings and static MMU/TLB mapping model derived from the core config.
- **Important symbols/configuration:**  
  Cache attribute lists (`XCHAL_FCA_LIST`, `XCHAL_LCA_LIST`, `XCHAL_SCA_LIST`); canonical CA constants (`BYPASS=2`, `WRITEBACK=4`, `ILLEGAL=15`); ITLB/DTLB each 1 way, 8 entries, fixed 512MB pages (`PAGESZ_LOG2=29`), non-autorefill, constant VPN/PPN slices.
- **Dependencies:** Relies on HAL enums like `XTHAL_FAM_*`, `XTHAL_LAM_*`, `XTHAL_SAM_*`; paired with `core-isa.h` MMU/cache fields.
- **Integration role:** Used by memory attribute setup and exception/mapping code to interpret region access behavior and static translation layout.
- **Risks:** Large fixed page granularity and no ARF means limited virtual memory flexibility; wrong CA programming can silently create bypass/perf issues or access faults.
- **Study notes:** This config is closer to static region mapping than full OS MMU paging; useful to read alongside cacheattr init code.

### `sources/multimedia/sof/src/platform/imx8ulp/include/arch/xtensa/config/defs.h`
- **Purpose:** Backward-compat shim header for older Xtensa code; conditionally includes legacy TIE headers when compiling for Xtensa.
- **Important symbols/configuration:** Include guard `_XTENSA_BASE_HEADER`; `#ifdef __XTENSA__` includes `xt_core.h`, `xt_misc.h`, `xt_booleans.h`.
- **Dependencies:** Depends on Xtensa toolchain-provided `xtensa/tie/*` headers.
- **Integration role:** Lets old sources include one umbrella header instead of newer split headers.
- **Risks:** Minimal by itself, but can hide dependency on legacy header layout; portability issues on non-Xtensa compilers if guards are bypassed.
- **Study notes:** Keep for compatibility only; avoid using it for new code paths.

### `sources/multimedia/sof/src/platform/imx8ulp/include/arch/xtensa/config/specreg.h`
- **Purpose:** Symbolic numeric IDs for Xtensa special registers used by assembly/low-level C helpers.
- **Important symbols/configuration:** Register indices like `LBEG/LEND/LCOUNT`, `SCOMPARE1`, `ACCLO/ACCHI`, debug break regs, exception regs (`EPC_*`, `EXCSAVE_*`), interrupt regs (`INTERRUPT`, `INTENABLE`), timers (`CCOUNT`, `CCOMPARE_0/1`), aliases (`MR`, `EPC`, `INTSET/INTCLEAR`).
- **Dependencies:** Includes `xtensa/corebits.h` for bitfield definitions; consumed by asm using `rsr/wsr/rur/wur`.
- **Integration role:** Stable naming layer for special-register access across context switching, trap handling, debug, and timer code.
- **Risks:** Numeric mismatch against actual core definition would corrupt critical state; these values are architecture-coupled and should not be hand-edited.
- **Study notes:** Cross-check with `core-isa.h` features (e.g., number of compare regs, misc regs) when auditing save/restore logic.

### `sources/multimedia/sof/src/platform/imx8ulp/include/arch/xtensa/config/system.h`
- **Purpose:** System/board-level configuration (software ABI/library choices, memory map windows, CACHEATTR presets, vector allocation sizes).
- **Important symbols/configuration:**  
  ABI/library (`XSHAL_ABI_WINDOWED`, `XTHAL_CLIB_NEWLIB`), FP ABI flags, RAM/IO block address regions, cacheattr presets (`ALLVALID/STRICT/TRAPNULL/XT2000`), reset/vector addresses and per-vector size/isROM flags.
- **Dependencies:** Intended for system-specific code; conceptually layered above core HAL; references cache attribute encodings used by startup.
- **Integration role:** Guides BSP/startup code for memory map assumptions and initial cache/vector setup.
- **Risks:** Header itself warns it is unstable and not for config-independent binaries; mixing board/system configs can cause hard boot faults or invalid vector placement.
- **Study notes:** Distinguish core-intrinsic values (`core-isa.h`) from system-map policy here; avoid broad inclusion in reusable libraries.

### `sources/multimedia/sof/src/platform/imx8ulp/include/arch/xtensa/config/tie-asm.h`
- **Purpose:** Assembly macros for saving/restoring optional/TIE and coprocessor state during context switches or exception handling.
- **Important symbols/configuration:**  
  Save-area selectors (`XTHAL_SAS_*`); `xchal_ncp_store/load` for non-CP state (`THREADPTR`, `ACCLO/ACCHI`, `BR`, `SCOMPARE1`, `M0..M3`, `F64*`); `xchal_cp1_store/load` for `AudioEngineLX` state (aed/aep/u regs and AE user regs); empty macros for unconfigured CPs.
- **Dependencies:** Requires assembler support for Xtensa/TIE instructions and helper macros like `xchal_sa_start`, `xchal_sa_align`; aligned with `tie.h` save-area sizes/ordering.
- **Integration role:** Concrete mechanism behind RTOS/HAL context management for DSP/HiFi execution state.
- **Risks:** Offset/alignment errors are catastrophic (silent context corruption); any mismatch with `tie.h` metadata breaks ABI between save/restore producers/consumers.
- **Study notes:** When debugging task-switch bugs, validate this file and `tie.h` agree on register list/order/size (`CP1=208`, `NCP=48`, total 256).

### `sources/multimedia/sof/src/platform/imx8ulp/include/arch/xtensa/config/tie.h`
- **Purpose:** Compile-time metadata for TIE/custom extensions and coprocessor save-area schemas.
- **Important symbols/configuration:**  
  CP inventory (`XCHAL_CP_NUM=1`, mask `0x02`), CP1 identity `AudioEngineLX`, save area sizes/alignments (`CP1 208B/8`, `NCP 48B/4`, total 256B/8); declarative register lists via `XCHAL_*_SA_LIST`.
- **Dependencies:** Consumed by HAL/context code generators and paired tightly with `tie-asm.h` implementation.
- **Integration role:** Declarative contract for which extended registers exist and how they must be preserved across calls/threads/interrupts.
- **Risks:** Metadata/implementation drift with `tie-asm.h` causes hard-to-diagnose runtime corruption; CP feature assumptions must match toolchain codegen options.
- **Study notes:** Use SA list macros as the authoritative register inventory when auditing ABI preservation or generating debug tooling.

