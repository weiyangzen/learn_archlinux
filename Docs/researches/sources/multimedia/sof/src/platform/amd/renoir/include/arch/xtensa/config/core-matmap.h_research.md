# Research: sources/multimedia/sof/src/platform/amd/renoir/include/arch/xtensa/config/core-matmap.h

Source group: `group-025953-e2071be034ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/amd/renoir/include/arch/xtensa/config/core-isa.h`
- **Purpose:** Auto-generated core capability contract for this Xtensa target (`ACP_3_1_001_PROD`, build `0x72343`), used by HAL/low-level code to compile against exact ISA, memory, interrupt, exception, and MMU traits.
- **Important symbols/configuration:**
  - ISA/features: windowed ABI support (`XCHAL_HAVE_WINDOWED=1`), 32 AREGs, density/loops/MAC16 enabled, endianness little (`XCHAL_HAVE_BE=0`).
  - DSP/FP: HiFi3 present (`XCHAL_HAVE_HIFI3=1`), FP+DFP enabled (`XCHAL_HAVE_FP=1`, `XCHAL_HAVE_DFP=1`), many other DSP packages disabled.
  - Local memory layout: 1MB IRAM at `0x20000000`, 1MB DRAM at `0x21000000`.
  - Interrupt model: 8 interrupts, 2 timers, NMI enabled, explicit level/type masks and mappings.
  - Exception model: XEA2 with relocatable vectors (`XCHAL_HAVE_VECBASE=1`), vector addresses anchored around `0x20000400`.
  - MMU/cache model: no L1 caches (`XCHAL_ICACHE_SIZE=0`, `XCHAL_DCACHE_SIZE=0`), custom TLB/static mapping style with identity-map behavior flags.
- **Dependencies:** Consumed by Xtensa HAL headers/sources (`core.h`, `hal.h`, context/interrupt/vector code). Uses constants like `XTHAL_INTTYPE_*` from Xtensa HAL type headers.
- **Integration role:** Central “truth source” that gates conditional compilation across arch bring-up, ISR setup, context save/restore policy, and memory attribute setup.
- **Risks:**
  - Any mismatch with actual firmware/hardware build causes silent ABI/runtime breakage (wrong interrupt/vector/save-state assumptions).
  - Large-page/static-TLB assumptions (29-bit page size) can surprise code expecting finer-grain MMU behavior.
  - Unaligned access exceptions are enabled; code with packed/unaligned memory access patterns is fragile.
- **Study notes:** Read this first when debugging platform-specific behavior; map every `#if XCHAL_*` in arch code back to this file before changing low-level logic.

---

### `sources/multimedia/sof/src/platform/amd/renoir/include/arch/xtensa/config/core-matmap.h`
- **Purpose:** Defines cache-attribute encoding tables and detailed ITLB/DTLB mapping structure for this core configuration.
- **Important symbols/configuration:**
  - Cache attribute lists (`XCHAL_FCA_LIST`, `XCHAL_LCA_LIST`, `XCHAL_SCA_LIST`) reduce mostly to bypass/exception modes.
  - Effective CA values collapse to bypass-like behavior (`XCHAL_CA_BYPASS=2`, writeback/writethrough aliases also `2`), matching no-L1-cache setup.
  - ITLB/DTLB: single way, 8 entries each, no auto-refill, fixed 512MB page size (`PAGESZ_LOG2=29`), constant high PPN mask (`0xE0000000`), CA reset `0x02`.
- **Dependencies:** Derives semantics from `core-isa.h` MMU/cache flags; consumed by HAL MMU/cacheattr helpers and boot mapping logic.
- **Integration role:** Encodes the static translation/access policy that early boot and privileged code rely on for region permissions and bypass behavior.
- **Risks:**
  - Non-intuitive “writeback/writethru == bypass encoding” can mislead maintainers expecting real cache policy changes.
  - No ARF means software must not assume hardware page-table refill behavior.
  - Coarse 512MB segmentation limits fine-grain protection/isolation.
- **Study notes:** Pair with `core-isa.h` MMU section and any `CACHEATTR` writes in startup code; verify expected region attributes per 512MB slot.

---

### `sources/multimedia/sof/src/platform/amd/renoir/include/arch/xtensa/config/defs.h`
- **Purpose:** Backward-compat shim header for older Xtensa releases; provides minimal include surface.
- **Important symbols/configuration:** Only include guard and conditional includes under `__XTENSA__` for `xt_core.h`, `xt_misc.h`, `xt_booleans.h`.
- **Dependencies:** Depends on Xtensa toolchain include tree (`xtensa/tie/*`).
- **Integration role:** Legacy compatibility entry-point for code expecting historical `defs.h`.
- **Risks:**
  - Limited header set can hide missing modern dependencies if used as a “catch-all.”
  - Host builds without `__XTENSA__` get no includes, which can expose portability assumptions.
- **Study notes:** Prefer explicit modern headers in new code; keep this only for legacy include compatibility.

---

### `sources/multimedia/sof/src/platform/amd/renoir/include/arch/xtensa/config/specreg.h`
- **Purpose:** Symbolic numeric IDs for Xtensa special registers used by `rsr/wsr/rur/wur` style accesses.
- **Important symbols/configuration:**
  - Core regs: loop/SAR/ACC/MR/window/debug/exception/timer regs (`LBEG`, `PS`, `VECBASE`, `CCOUNT`, `CCOMPARE_0/1`, etc.).
  - Series base aliases (`EPC`, `EPS`, `EXCSAVE`, `CCOMPARE`) and interrupt read/write aliases (`INTREAD`, `INTSET`, `INTCLEAR`).
- **Dependencies:** Includes `xtensa/corebits.h` for bitfield definitions.
- **Integration role:** Shared naming layer for assembly/C intrinsics interacting with privileged/special regs, reducing hardcoded register numbers.
- **Risks:**
  - Register-number mismatch with a different core config is catastrophic for context/interrupt code.
  - Mixed use of aliases (e.g., `INTREAD`/`INTSET`) can obscure read-vs-write semantics in reviews.
- **Study notes:** Cross-check with `core-isa.h` feature flags before using a register symbol in portable code paths.

---

### `sources/multimedia/sof/src/platform/amd/renoir/include/arch/xtensa/config/system.h`
- **Purpose:** System/board-level Xtensa configuration (software options, memory map, cacheattr presets, vector allocation sizes), distinct from core-only HAL config.
- **Important symbols/configuration:**
  - Software ABI/library: windowed ABI (`XSHAL_ABI_WINDOWED`), newlib (`XTHAL_CLIB_NEWLIB`), floating point enabled.
  - Address map: RAM at `0x40000000` (1GB), bypass shadow at `0x80000000`, IO blocks at `0x70000000`/`0x50000000`, sim I/O at `0xC0000000`.
  - Cacheattr presets: generic/strict/trapnull/ISS/XT2000 values (`XSHAL_*_CACHEATTR_*`).
  - Vector placement/sizes: reset/user/kernel/intlevel vector sizes and ROM flags.
- **Dependencies:** Ties board/system memory map assumptions to core behavior from `core-isa.h` and matmap definitions.
- **Integration role:** Used by startup/link/runtime environment code choosing memory regions, vector reservation, and cacheattr initialization policy.
- **Risks:**
  - Header itself warns against inclusion in configuration-independent binaries; misuse can hardcode board assumptions.
  - Legacy XT2000/ISS defaults may be irrelevant for Renoir firmware flows and cause confusion if copied blindly.
  - Inconsistent cacheattr usage versus actual no-cache setup can produce misleading expectations.
- **Study notes:** Treat as platform glue, not generic HAL API; audit actual consumers before modifying any address or cacheattr constant.

---

### `sources/multimedia/sof/src/platform/amd/renoir/include/arch/xtensa/config/tie-asm.h`
- **Purpose:** Assembly macros for saving/restoring non-core optional state and coprocessor (TIE) state during context switches/exceptions.
- **Important symbols/configuration:**
  - Selection bitmasks (`XTHAL_SAS_*`) control which register categories are saved/allocated.
  - `xchal_ncp_store/load` handles optional non-CP state (THREADPTR, ACCLO/ACCHI, BR, SCOMPARE1, M0-M3).
  - `xchal_cp0_store/load` handles FPU state (`FCR/FSR`, `f0..f15`), save area 136 bytes.
  - `xchal_cp1_store/load` handles AudioEngineLX state (`AE_*`, `aed0..aed15`, `u0..u3`), save area 184 bytes.
  - Empty macros for unconfigured CP2..CP7.
- **Dependencies:** Requires assembler support macros like `xchal_sa_start`/`xchal_sa_align` and instruction support from enabled coprocessors/features.
- **Integration role:** Critical low-level primitive used by ISR/task-switch paths to preserve execution state correctly.
- **Risks:**
  - Offset/alignment math is delicate; any manual edits risk corrupted context.
  - Select/alloc mask misuse can create ABI-dependent partial-save bugs.
  - Requires consistency with `tie.h` save-area sizes and enabled CP mask.
- **Study notes:** Treat as generated code; if behavior needs change, regenerate from core config rather than hand-editing unless absolutely necessary.

---

### `sources/multimedia/sof/src/platform/amd/renoir/include/arch/xtensa/config/tie.h`
- **Purpose:** C-preprocessor metadata for configured coprocessors/TIE state and save-area schemas.
- **Important symbols/configuration:**
  - Coprocessor inventory: 2 CPs (`FPU` id 0, `AudioEngineLX` id 1), mask `0x03`.
  - Save-area sizing/alignment: NCP 36 bytes, CP0 136 bytes, CP1 184 bytes, total 368 bytes aligned to 8.
  - Register manifest macros: `XCHAL_NCP_SA_LIST`, `XCHAL_CP0_SA_LIST`, `XCHAL_CP1_SA_LIST` enumerate exact saved regs/widths/metadata.
  - Instruction length tables (`XCHAL_OP0_FORMAT_LENGTHS`, `XCHAL_BYTE0_FORMAT_LENGTHS`) for decode/analysis helpers.
- **Dependencies:** Must stay coherent with `tie-asm.h` implementation and core capability flags from `core-isa.h`.
- **Integration role:** Compile-time contract for OS/HAL save-area allocation, debug tooling metadata, and any code expanding SA lists via `XCHAL_SA_REG`.
- **Risks:**
  - Any divergence from actual assembly save/restore layout breaks context integrity.
  - Consumers defining `XCHAL_SA_REG` incorrectly can silently generate wrong structures.
- **Study notes:** Use this as the authoritative schema when validating task control block save-area sizes and CP enable/disable logic.

