# Research: sources/multimedia/sof/src/platform/amd/rembrandt/include/arch/xtensa/config/core-matmap.h

Source group: `group-025946-8f0566d67138`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/amd/rembrandt/include/arch/xtensa/config/core-isa.h`

- **Purpose:** Primary auto-generated Xtensa core capability map for this Rembrandt DSP target (`LX7_HiFi5_PROD`), used by HAL/low-level code for compile-time feature gating.
- **Important symbols/config:**
  - ISA/core: windowed ABI support (`XCHAL_HAVE_WINDOWED=1`, `XCHAL_NUM_AREGS=64`), little-endian, loops/density/div/mul enabled.
  - DSP/FP: HiFi5 enabled (`XCHAL_HAVE_HIFI5=1`), SP FP enabled (`XCHAL_HAVE_FP=1`, `XCHAL_HAVE_USER_SPFPU=1`), DP FP disabled.
  - Caches: 128KB I$ + 128KB D$, 128-byte lines, 4-way, writeback D$, dynamic cache enable/ways supported.
  - Memory blocks: local IRAM/DRAM each 1MB (`0x7F000000`, `0xE0000000`).
  - Interrupts/exceptions: XEA2, 9 interrupts, NMI present, timer0/timer1 mapped.
  - MMU/MPU: TLB-based config, identity-map style, no full PTP MMU, no MPU.
- **Dependencies:** Pulled via `xtensa/config/core.h`; uses `XTHAL_INTTYPE_*` and related HAL enums/macros from Xtensa headers.
- **Integration role:** Drives build-time behavior in exception/interrupt setup, cache management, context handling, and DSP feature enablement across SOF platform code.
- **Risks:**
  - Generated constants must match actual firmware/hardware image; drift breaks low-level behavior.
  - Unaligned loads/stores trap (`*_EXCEPTION=1`), so packed/unaligned access bugs are high-impact.
  - Some legacy/compat flags may look contradictory (common in generated headers); avoid interpreting single flags in isolation.
- **Study notes:** Treat this as the “source of truth” for what instructions, memory system, and privileged mechanisms code may safely assume.

---

## `sources/multimedia/sof/src/platform/amd/rembrandt/include/arch/xtensa/config/core-matmap.h`

- **Purpose:** Encodes memory access attribute tables and TLB layout/policies derived from core config.
- **Important symbols/config:**
  - Cache attribute mode lists (`XCHAL_FCA_LIST`, `XCHAL_LCA_LIST`, `XCHAL_SCA_LIST`) and canonical mode IDs (`BYPASS=2`, `WRITETHRU=1`, `WRITEBACK=4`, `ILLEGAL=15`).
  - ITLB/DTLB: each 1 way, 8 entries, no auto-refill ways, fixed 2^29 page size (512MB), constant VPN/PPN segment mappings per entry.
  - Reset CA per entry defaults to `0x02` (bypass-style default from this map).
- **Dependencies:** Uses `XTHAL_*` cache-access-mode constants and separator macros from HAL includes.
- **Integration role:** Used by MMU/TLB/cacheattr setup code to program access semantics and static mapping behavior.
- **Risks:**
  - Unsupported page-size encoding is explicitly “undefined hardware behavior”; config writers must not improvise.
  - Static/fixed TLB shape means portability assumptions from richer MMU configs do not hold.
- **Study notes:** Read together with `core-isa.h` MMU flags; this file provides the concrete mapping tables those flags imply.

---

## `sources/multimedia/sof/src/platform/amd/rembrandt/include/arch/xtensa/config/defs.h`

- **Purpose:** Backward-compat umbrella header for older Xtensa code; includes a small subset of TIE headers when compiling for Xtensa.
- **Important symbols/config:** Only guard macros and conditional includes of:
  - `xtensa/tie/xt_core.h`
  - `xtensa/tie/xt_misc.h`
  - `xtensa/tie/xt_booleans.h`
- **Dependencies:** Depends on `__XTENSA__` toolchain define and those three TIE headers.
- **Integration role:** Compatibility shim for legacy codepaths expecting `_XTENSA_BASE_HEADER`.
- **Risks:** Minimal content; reliance on it in new code can hide missing explicit dependencies.
- **Study notes:** Prefer modern explicit includes in new work; keep this for compatibility only.

---

## `sources/multimedia/sof/src/platform/amd/rembrandt/include/arch/xtensa/config/specreg.h`

- **Purpose:** Symbolic numeric IDs for Xtensa special registers, plus register-series base aliases.
- **Important symbols/config:**
  - Core control/timing: `PS`, `EXCCAUSE`, `CCOUNT`, `CCOMPARE_0/1`.
  - Interrupt/debug: `INTERRUPT`, `INTENABLE`, `DEBUGCAUSE`, break/watch registers.
  - Windowing/loop regs: `WINDOWBASE`, `WINDOWSTART`, `LBEG/LEND/LCOUNT`.
  - Includes `xtensa/corebits.h` for bitfield definitions.
- **Dependencies:** `xtensa/corebits.h`; consumers typically pair with inline asm `rsr/wsr/rur/wur`.
- **Integration role:** Low-level asm/C HAL code uses these IDs for special-register read/write operations.
- **Risks:** Numeric mismatch with core config would be catastrophic; this must stay in lockstep with generated core package.
- **Study notes:** Useful reference for exception/interrupt and context-save code audits.

---

## `sources/multimedia/sof/src/platform/amd/rembrandt/include/arch/xtensa/config/system.h`

- **Purpose:** System/board-level HAL configuration (memory map, cacheattr presets, vector sizing), distinct from pure core config.
- **Important symbols/config:**
  - SW options: windowed ABI, XCLIB, FP enabled.
  - Address map: ROM at `0x50000000`, RAM at `0x60000000`, cached/bypass IO blocks, simulation IO region.
  - Cacheattr presets: generic/strict/trapnull/ISS/XT2000 encoded values.
  - Vector sizes/placement metadata (`XSHAL_*_VECTOR_SIZE`, `*_ISROM`).
- **Dependencies:** Uses `XTHAL_ABI_*`, `XTHAL_CLIB_*`; intended to coexist with core headers.
- **Integration role:** Startup/link/board code uses these constants to set cacheattr, place vectors, and interpret memory regions.
- **Risks:**
  - Header itself warns against use in configuration-independent binaries and HAL misuse.
  - XT2000/ISS legacy presets may be accidentally reused outside intended environments.
- **Study notes:** Keep strict separation: core capability (`core-isa.h`) vs board/system map (`system.h`).

---

## `sources/multimedia/sof/src/platform/amd/rembrandt/include/arch/xtensa/config/tie-asm.h`

- **Purpose:** Assembly macros for saving/restoring optional state and TIE coprocessor state during context switches.
- **Important symbols/config:**
  - Save-area selector bitmasks (`XTHAL_SAS_*`) and composition macro `XTHAL_SAS3`.
  - `xchal_ncp_store/load` for non-coprocessor optional regs (`threadptr`, `br`, `scompare1` paths).
  - `xchal_cp1_store/load` for `AudioEngineLX` CP state; extensive save/restore of `aed*`, `aep*`, `u*`, and AE user regs.
  - Alignment/temp-register requirements (`XCHAL_NCP_NUM_ATMPS=1`, `XCHAL_CP1_NUM_ATMPS=1`), empty macros for unconfigured CPs.
- **Dependencies:** Requires `xtensa/coreasm.h`; assumes assembler support for AE instructions and Xtensa user/special register ops.
- **Integration role:** Critical in RTOS/firmware task switching, exception entry/exit, and preserving DSP coprocessor correctness.
- **Risks:**
  - Offset/alignment mistakes corrupt task state silently.
  - Must remain consistent with `tie.h` declared save-area sizes and register lists.
- **Study notes:** Verify store/load symmetry and total byte accounting first when debugging context corruption.

---

## `sources/multimedia/sof/src/platform/amd/rembrandt/include/arch/xtensa/config/tie.h`

- **Purpose:** C-side compile-time description of TIE/copressor presence and exact save-area schema.
- **Important symbols/config:**
  - Coprocessor inventory: one CP (`AudioEngineLX`, ID 1), mask `0x02`.
  - Save-area sizing: CP1 = 384 bytes (16-byte align), NCP = 12 bytes, total = 400 bytes.
  - Detailed `XCHAL_*_SA_LIST` register manifests describing ABI kind, reg kind, alignment/size, debug IDs, bit widths.
  - Instruction format length lookup tables (`XCHAL_OP0_FORMAT_LENGTHS`, `XCHAL_BYTE0_FORMAT_LENGTHS`).
- **Dependencies:** Consumed by HAL/context code and tooling/macros that expand `XCHAL_SA_REG`.
- **Integration role:** Contract file for state layout between asm save/restore routines, compiler/runtime expectations, and debug tooling.
- **Risks:**
  - Any divergence from `tie-asm.h` macro behavior breaks ABI/state preservation.
  - Consumers must define `XCHAL_SA_REG` correctly when expanding lists.
- **Study notes:** Treat as authoritative schema; cross-check with `tie-asm.h` whenever touching context-switch or exception state code.

