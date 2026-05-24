# Research: sources/multimedia/sof/src/platform/imx8/include/arch/xtensa/config/core-matmap.h

Source group: `group-025966-66bf85ab9217`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/imx8/include/arch/xtensa/config/core-isa.h`
- **Purpose:** Auto-generated Xtensa core capability/config header for this i.MX8 DSP target (`hifi4_nxp_v3_3_1_2_dev`), used by HAL/low-level code to compile against exact ISA, memory, interrupt, cache, debug, and exception properties.
- **Important symbols/config:** `XCHAL_HAVE_*` feature flags; HiFi/audio/FPU flags (`XCHAL_HAVE_HIFI4`, `XCHAL_HAVE_VECTORFPU2005`, single-precision FP enabled); cache geometry (`32KB I$`, `48KB D$`, 128B lines, writeback D$); interrupt topology (`32` interrupts, per-level masks/types, timer/NMI/profiling assignments); vector addresses (`VECBASE` and per-exception offsets); local RAM windows (`INSTRAM0`, `DATARAM0/1`); MMU mode (`TLBs present`, identity-map style, 1 ring, no full PTP MMU).
- **Dependencies:** Included via `xtensa/config/core.h`; references Xtensa HAL constants like `XTHAL_INTTYPE_*` and timer placeholders.
- **Integration role:** Single source of truth for startup code, ISR setup, cache/TLB init, exception stubs, context/ABI assumptions, and any code using conditional Xtensa features.
- **Risks:** Any mismatch with actual silicon/toolchain build causes hard failures (wrong vector addresses, interrupt levels/types, cache behavior). Unaligned accesses are configured to fault. Privileged-only section is gated by `XTENSA_HAL_NON_PRIVILEGED_ONLY`.
- **Study notes:** Cross-check with linker script, boot vectors, ISR routing, and context-switch code; verify any hand-written assembly uses these exact addresses/levels.

### `sources/multimedia/sof/src/platform/imx8/include/arch/xtensa/config/core-matmap.h`
- **Purpose:** Defines cache-attribute encodings and detailed ITLB/DTLB mapping model for this core.
- **Important symbols/config:** `XCHAL_FCA_LIST/LCA_LIST/SCA_LIST`; canonical attributes (`XCHAL_CA_BYPASS=2`, `WRITEBACK=4`, `ILLEGAL=15`); ITLB/DTLB each `1` way, `8` entries, no autorefill, fixed page size `2^29` (512MB), mostly constant high PPN bits and per-entry VPN/PPN constants, CA reset values set to bypass-like mode (`0x02`).
- **Dependencies:** Uses Xtensa HAL access-mode enums (`XTHAL_FAM_*`, `XTHAL_LAM_*`, `XTHAL_SAM_*`) and separator macro conventions.
- **Integration role:** Drives static translation/cache-attribute logic used by MMU/TLB setup and memory protection behavior.
- **Risks:** Coarse 512MB granularity limits protection flexibility; no ARF means software-managed behavior expectations; wrong CA encoding or unsupported page-size selection can produce undefined hardware behavior.
- **Study notes:** Compare with `core-isa.h` MMU flags and any runtime code writing TLB config/CACHEATTR to ensure assumptions are consistent.

### `sources/multimedia/sof/src/platform/imx8/include/arch/xtensa/config/defs.h`
- **Purpose:** Legacy compatibility umbrella header for old Xtensa releases.
- **Important symbols/config:** Minimal include wrapper; pulls `xtensa/tie/xt_core.h`, `xt_misc.h`, `xt_booleans.h` only when `__XTENSA__` is set.
- **Dependencies:** Depends entirely on Xtensa TIE headers.
- **Integration role:** Lets older code include one historical header rather than modern granular headers.
- **Risks:** Only a subset of headers is included; code expecting newer definitions may silently miss dependencies.
- **Study notes:** Prefer modern direct includes in new code; keep this only for compatibility layers.

### `sources/multimedia/sof/src/platform/imx8/include/arch/xtensa/config/specreg.h`
- **Purpose:** Symbolic names to special-register numbers for `rsr/wsr/rur/wur` style access.
- **Important symbols/config:** Register IDs for loop regs, window regs, break/watch regs, EPC/EPS/EXCSAVE banks, interrupt/control regs (`INTENABLE`, `PS`, `VECBASE`, `CCOUNT`, `CCOMPARE_0/1`), plus base aliases (`EPC`, `EPS`, `EXCSAVE`) and interrupt read/set/clear aliases.
- **Dependencies:** Includes `xtensa/corebits.h` for bitfield definitions.
- **Integration role:** Used by assembly and low-level C intrinsics to avoid hardcoded raw register numbers.
- **Risks:** Wrong/stale mapping breaks privileged control flow and debug logic; access rights vary by privilege level.
- **Study notes:** Verify usage sites (ISR, exception, scheduler) align with configured timer/debug/register availability in `core-isa.h`.

### `sources/multimedia/sof/src/platform/imx8/include/arch/xtensa/config/system.h`
- **Purpose:** System/board-level configuration header (not core-generic); includes software options, board memory map constants, cacheattr presets, and vector size allocations.
- **Important symbols/config:** ABI/libc knobs (`XSHAL_ABI_WINDOWED`, `XTHAL_CLIB_NEWLIB`, FP ABI enabled); memory regions (`IOBLOCK`, `ROM`, `RAM`, bypass/shadow RAM, sim IO); multiple CACHEATTR policy families (`ALLVALID`, `STRICT`, `TRAPNULL`, `ISS`, `XT2000`); vector size/is-ROM metadata.
- **Dependencies:** Intended to complement HAL/system startup code; uses shared Xtensa naming conventions.
- **Integration role:** Feeds board bring-up paths, memory attribute initialization, simulator/testbench assumptions, and legacy BSP logic.
- **Risks:** Header explicitly warns it is volatile and not for config-independent binaries; XT2000/ISS legacy defaults may be inappropriate if accidentally reused on other platforms.
- **Study notes:** Confirm whether SOF i.MX8 runtime actually consumes this header or overrides with platform-specific linker/startup definitions.

### `sources/multimedia/sof/src/platform/imx8/include/arch/xtensa/config/tie-asm.h`
- **Purpose:** Assembly macros for saving/restoring optional/TIE/non-core state, including AudioEngineLX coprocessor context.
- **Important symbols/config:** `XTHAL_SAS_*` selection bitmask scheme; `xchal_ncp_store/load` for `THREADPTR`, `BR`, `SCOMPARE1`; `xchal_cp1_store/load` for AudioEngineLX state (AED/AEP/U regs + AE user regs + `FCR_FSR`), with alignment/offset bookkeeping; empty cp macros for unconfigured CPs.
- **Dependencies:** Relies on Xtensa assembler support (`xchal_sa_start`, `xchal_sa_align`, AE instructions, `rur/wur/rsr/wsr`).
- **Integration role:** Critical in exception prologues, task context switch, and any path that must preserve DSP coprocessor state.
- **Risks:** Offset/alignment mistakes or `select/alloc` misuse can corrupt save areas; must stay exactly consistent with `tie.h` metadata and thread context struct layout.
- **Study notes:** Validate save-area size/alignment and field ordering against scheduler/RTOS context code.

### `sources/multimedia/sof/src/platform/imx8/include/arch/xtensa/config/tie.h`
- **Purpose:** C-preprocessor metadata for TIE/coprocessor presence and exact save-area schema.
- **Important symbols/config:** CP topology (`XCHAL_CP_NUM=1`, CP1=`AudioEngineLX`, ID `1`); save sizes (`CP1=208`, `NCP=12`, total `224`, align `8`); exhaustive `XCHAL_NCP_SA_LIST` and `XCHAL_CP1_SA_LIST` register descriptors; `XCHAL_BYTE0_FORMAT_LENGTHS` instruction-length lookup.
- **Dependencies:** Designed for HAL/debug tooling macro expansion via caller-provided `XCHAL_SA_REG`.
- **Integration role:** Defines canonical contract for context layout used by assembly save/restore, debuggers, and low-level runtime.
- **Risks:** Any divergence from `tie-asm.h` or runtime context structs causes non-deterministic state corruption; macro-heavy interface is easy to misuse if filtering logic is wrong.
- **Study notes:** Treat this and `tie-asm.h` as a paired spec; verify thread context buffers allocate at least `XCHAL_TOTAL_SA_SIZE` with `XCHAL_TOTAL_SA_ALIGN`.

