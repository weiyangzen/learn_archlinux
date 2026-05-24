# Research: sources/multimedia/sof/src/platform/amd/acp_6_3/include/arch/xtensa/config/core-matmap.h

Source group: `group-025926-f42c1a81fd6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/amd/acp_6_3/include/arch/xtensa/config/core-isa.h`

- **Purpose:** Auto-generated core capability map for the ACP 6.3 Xtensa target (`ACP_6_3_HiFi5_PROD_Linux`), defining ISA features, memory hierarchy, interrupt/exception model, debug, MMU/TLB, and local memory layout.
- **Important symbols/configuration:**  
  `XCHAL_HAVE_WINDOWED=1`, `XCHAL_NUM_AREGS=64`, HiFi stack enabled (`XCHAL_HAVE_HIFI5=1`, `XCHAL_HAVE_HIFI5_NN_MAC=1`, `XCHAL_HAVE_FP=1`), cache sizes (`XCHAL_ICACHE_SIZE/XCHAL_DCACHE_SIZE=131072`), local IRAM/DRAM (`0x7F000000` and `0xE0000000`, each 512 KiB), interrupt topology (`XCHAL_NUM_INTERRUPTS=9`, `XCHAL_EXCM_LEVEL=5`), XEA2 exception architecture (`XCHAL_HAVE_XEA2=1`), TLB-based translation (`XCHAL_HAVE_TLBS=1`, `XCHAL_HAVE_CACHEATTR=0`).
- **Dependencies:** Consumed by Xtensa HAL/toolchain headers (`core.h`, `hal.h`, low-level asm/C runtime paths); defines many values referenced by `core-matmap.h`, `specreg.h`, and TIE save/restore support.
- **Integration role:** Central hardware contract for SOF low-level code on this AMD ACP DSP variant; drives conditional compilation, ISR/vector setup, cache/MMU behavior, and ABI/runtime assumptions.
- **Risks:** Generated constants are brittle to manual edits; mismatch against actual firmware image/toolchain can break context switching, exception vectors, cache policy, or interrupt routing. Notable internal inconsistency to watch: `XCHAL_HAVE_HIFI4=0` but `XCHAL_HAVE_HIFI4_VFPU=1` suggests compatibility macro leakage.
- **Study notes:** Treat as authoritative “what hardware exists” source; cross-check any low-level bug by validating this file first (interrupt masks, vector addresses, cache modes, alignment/unaligned behavior).

## `sources/multimedia/sof/src/platform/amd/acp_6_3/include/arch/xtensa/config/core-matmap.h`

- **Purpose:** Defines cache-attribute encoding and static TLB mapping model derived from core config.
- **Important symbols/configuration:**  
  Cache attribute lookup lists (`XCHAL_FCA_LIST`, `XCHAL_LCA_LIST`, `XCHAL_SCA_LIST`), named modes (`XCHAL_CA_BYPASS=2`, `XCHAL_CA_WRITEBACK=4`, `XCHAL_CA_ILLEGAL=15`), 1-way ITLB/DTLB each with 8 entries, fixed 512 MiB pages (`PAGESZ_LOG2=29`), no auto-refill (`*_ARF=0`), reset mappings for 8 top-level address regions (`0x00000000`..`0xE0000000`) with reset CA `0x02` (bypass-style).
- **Dependencies:** Relies conceptually on `core-isa.h` MMU/cache knobs and Xtensa HAL enums/macros (`XTHAL_*`, `XCHAL_SEP`).
- **Integration role:** Describes baseline virtual-to-physical/static attribute behavior used by startup/runtime and memory access policy code.
- **Risks:** Because mappings are fixed/wired and non-ARF, software expecting pageable/refill MMU behavior will fail; incorrect CA assumptions can cause coherence/performance faults, especially with writeback D-cache enabled elsewhere.
- **Study notes:** Read together with `system.h` cacheattr presets and `core-isa.h` MMU flags to reconstruct effective memory behavior.

## `sources/multimedia/sof/src/platform/amd/acp_6_3/include/arch/xtensa/config/defs.h`

- **Purpose:** Backward-compatibility umbrella include for old Xtensa releases; minimal shim.
- **Important symbols/configuration:** Header guard `_XTENSA_BASE_HEADER`; only active on `__XTENSA__`; includes `xt_core.h`, `xt_misc.h`, `xt_booleans.h`.
- **Dependencies:** Depends on Xtensa TIE headers existing in toolchain include path.
- **Integration role:** Legacy compatibility bridge so old code including `defs.h` still gets core intrinsic definitions.
- **Risks:** Easy to overestimate coverage; comment explicitly says it is a subset and for T1050-era compatibility only.
- **Study notes:** Prefer modern direct includes in new code; keep this for old call sites.

## `sources/multimedia/sof/src/platform/amd/acp_6_3/include/arch/xtensa/config/specreg.h`

- **Purpose:** Numeric IDs for Xtensa special registers and register series bases.
- **Important symbols/configuration:**  
  Core SR indices like `LBEG/LEND/LCOUNT`, `WINDOWBASE/WINDOWSTART`, debug break regs (`IBREAKA_*`, `DBREAKA_*`, `DBREAKC_*`), exception state (`EPC_n`, `EPS_n`, `EXCSAVE_n`, `EXCCAUSE`, `EXCVADDR`), timers (`CCOUNT`, `CCOMPARE_0/1`), interrupt regs (`INTERRUPT`, `INTENABLE`, `INTREAD/INTSET/INTCLEAR` aliases).
- **Dependencies:** Includes `<xtensa/corebits.h>` for bitfields; used by asm/C code issuing `rsr/wsr/rur/wur` sequences.
- **Integration role:** Shared symbolic layer preventing hardcoded SR numbers in low-level trap, scheduler, and debug code.
- **Risks:** Wrong SR number usage is catastrophic and hard to debug; aliases (`INTREAD`/`INTSET`) can hide read/write semantics mistakes.
- **Study notes:** Keep aligned with `core-isa.h` feature flags (e.g., presence of regs/options) when auditing assembly.

## `sources/multimedia/sof/src/platform/amd/acp_6_3/include/arch/xtensa/config/system.h`

- **Purpose:** System/board-level Xtensa HAL config (software ABI/library choices, device map, cacheattr presets, vector sizing).
- **Important symbols/configuration:**  
  ABI/library: `XSHAL_ABI=XTHAL_ABI_WINDOWED`, `XSHAL_CLIB=XTHAL_CLIB_XCLIB`, floating point enabled.  
  Address map: ROM `0x50000000`, RAM `0x60000000` (size `0x1F000000`), bypass RAM alias `0x20000000`, I/O blocks at `0x70000000`/`0x90000000`.  
  Cacheattr templates (`XSHAL_ALLVALID_*`, `XSHAL_STRICT_*`, `XSHAL_TRAPNULL_*`, `XSHAL_XT2000_*`).  
  Vector placement/sizes matching core vector addresses.
- **Dependencies:** Consumes `XTHAL_*` constants and is conceptually coupled with `core-isa.h`/`core-matmap.h`.
- **Integration role:** Bridges core config to board/system memory map and default cache policies for runtime startup and testbench tooling.
- **Risks:** File itself warns it is unstable and should not be included by configuration-independent binaries; stale board-specific presets can misconfigure cacheattr or memory assumptions.
- **Study notes:** Distinguish core-level facts (`core-isa.h`) from board policy here; this file is policy-heavy and portability-sensitive.

## `sources/multimedia/sof/src/platform/amd/acp_6_3/include/arch/xtensa/config/tie-asm.h`

- **Purpose:** Assembly macros for saving/restoring Xtensa optional/TIE/coproc state during context switches or exception paths.
- **Important symbols/configuration:**  
  Selection bitmasks `XTHAL_SAS_*`; non-CP save/load macros `xchal_ncp_store/load` (threadptr, br, scompare1); CP1 (`AudioEngineLX`) save/load macros (`xchal_cp1_store/load`) handling `aed0..aed31`, `aep0..aep3`, `u0..u3`, and AE user regs (`ae_ovf_sar`, `ae_cbegin*`, etc.); alignment and save-area sizing assumptions (CP1 area 384 bytes, 16-byte aligned).
- **Dependencies:** Includes `<xtensa/coreasm.h>` and depends on TIE instructions/register names generated by toolchain.
- **Integration role:** Low-level ABI/runtime glue that preserves DSP coprocessor state across task switches/interrupts in SOF firmware.
- **Risks:** Any mismatch with `tie.h` metadata or actual CP enablement corrupts task state; alignment errors or partial save selections are high-impact. Macros are complex and easy to misuse in hand-written asm.
- **Study notes:** Verify save area offsets/size against `XCHAL_CP1_SA_SIZE` and `XCHAL_TOTAL_SA_SIZE` in `tie.h` when debugging context corruption.

## `sources/multimedia/sof/src/platform/amd/acp_6_3/include/arch/xtensa/config/tie.h`

- **Purpose:** C-side description of TIE/coproc resources and canonical save-area layout metadata.
- **Important symbols/configuration:**  
  Coprocessor inventory: `XCHAL_CP_NUM=1`, CP1 is `AudioEngineLX`, `XCHAL_CP_MASK=0x02`.  
  Save areas: `XCHAL_CP1_SA_SIZE=384`, `XCHAL_NCP_SA_SIZE=12`, `XCHAL_TOTAL_SA_SIZE=400`, alignments 16/4.  
  Register inventory lists: `XCHAL_NCP_SA_LIST`, `XCHAL_CP1_SA_LIST` (52 entries covering AE regs + user regs + vector regs).  
  Instruction length tables (`XCHAL_OP0_FORMAT_LENGTHS`, `XCHAL_BYTE0_FORMAT_LENGTHS`).
- **Dependencies:** Paired with `tie-asm.h`; consumed by HAL/runtime/libdb tooling for generic save-area generation and debug/register introspection.
- **Integration role:** Declarative source of truth for “what state must be preserved” for this Xtensa HiFi5 AudioEngine configuration.
- **Risks:** If this metadata diverges from assembly save/restore behavior, silent state loss occurs; CP mask/ID mismatches can break CPENABLE handling.
- **Study notes:** Use this file as the schema and `tie-asm.h` as executable implementation; both must stay in lockstep.

