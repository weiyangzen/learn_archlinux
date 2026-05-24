# Research: sources/multimedia/sof/src/platform/mt8195/include/arch/xtensa/config/core-matmap.h

Source group: `group-026043-4551e3fe75e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/platform/mt8195/include/arch/xtensa/config/core-isa.h`

- **Purpose**
  - Auto-generated Xtensa core capability map for MT8195 (`hifi4_8195_PROD`), defining ISA, cache, interrupt, exception, debug, MMU/MPU, and version IDs used by HAL/low-level runtime.

- **Important symbols/configuration**
  - ISA profile: little-endian (`XCHAL_HAVE_BE=0`), windowed regs (`XCHAL_HAVE_WINDOWED=1`, `XCHAL_NUM_AREGS=64`), density/loops/minmax/sext/div/mul enabled.
  - DSP/FP profile: HiFi4 + HiFi4 VFPU enabled (`XCHAL_HAVE_HIFI4=1`, `XCHAL_HAVE_HIFI4_VFPU=1`), SP FP enabled (`XCHAL_HAVE_FP=1`), DFP disabled.
  - Co-processor support present (`XCHAL_HAVE_CP=1`, `XCHAL_CP_MAXCFG=2`).
  - Cache: I$ 32 KiB, D$ 128 KiB, 128-byte lines, writeback D$, dynamic way/enable support.
  - Interrupts: 25 total, 3 timers, level map and type map fully enumerated.
  - Exceptions/vectors: XEA2, relocatable vectors (`XCHAL_HAVE_VECBASE=1`), fixed vector addresses around `0x40000400..0x40000640`.
  - Memory protection: no MMU translation (`XCHAL_HAVE_IDENTITY_MAP=1`, `XCHAL_HAVE_PTP_MMU=0`), MPU enabled with 32 entries.

- **Dependencies**
  - Consumed via `xtensa/config/core.h` and HAL headers/macros (`XTHAL_*` types/constants used in adjacent config headers).
  - Interrupt-type macros rely on `XTHAL_INTTYPE_*` definitions from Xtensa HAL headers.

- **Integration role**
  - Ground-truth contract between compiled SOF platform code and Xtensa toolchain/HAL behavior (context switching, exception vectors, cache control, interrupt setup, ABI assumptions).

- **Risks**
  - Generated constants are brittle: any mismatch with silicon/toolchain revision can break low-level bring-up.
  - Manual edits are risky; many downstream assumptions (save-area sizing, vector placement, interrupt masks) depend on exact values.
  - Unaligned access exceptions are enabled in config; code doing unaligned LD/ST can fault.

- **Study notes**
  - Treat as authoritative machine description, not business logic.
  - Cross-check with `tie.h`/`tie-asm.h` for co-processor state handling and with `system.h` for board/system memory view.

---

### FILE: `sources/multimedia/sof/src/platform/mt8195/include/arch/xtensa/config/core-matmap.h`

- **Purpose**
  - Defines memory attribute/composition macros for MPU-based access mapping, including legacy cache-attribute compatibility aliases.

- **Important symbols/configuration**
  - Legacy-compatible attribute macros: `XCHAL_CA_WRITEBACK`, `XCHAL_CA_BYPASS`, `XCHAL_CA_ILLEGAL`, etc., composed from `XTHAL_MEM_*` + `XTHAL_AR_*`.
  - `XCHAL_HAVE_CA_WRITEBACK_NOALLOC=1`.
  - MPU background map macro defines two large regions:
    - `0x00000000-0x7fffffff`
    - `0x80000000-0xffffffff`
    - Both with rights/memtype tuple `(7,6)` passed through `XCHAL_MPU_BGMAP`.

- **Dependencies**
  - Requires external definitions of `XTHAL_MEM_*`, `XTHAL_AR_*`.
  - Caller must define expansion macro `XCHAL_MPU_BGMAP(...)` before using `XCHAL_MPU_BACKGROUND_MAP(s)`.

- **Integration role**
  - Used by MPU initialization logic to synthesize default background entries and by compatibility code expecting old cache-attr names.

- **Risks**
  - Misdefining `XCHAL_MPU_BGMAP` at call-site can silently produce wrong region descriptors.
  - Rights/memtype numeric parameters are opaque here; interpretation depends on HAL conventions outside this file.

- **Study notes**
  - Read together with MPU macros in `core-isa.h` (`XCHAL_HAVE_MPU`, alignment, entry count) to understand effective protection behavior.

---

### FILE: `sources/multimedia/sof/src/platform/mt8195/include/arch/xtensa/config/defs.h`

- **Purpose**
  - Backward-compat shim header (`T1050 and earlier` note) that conditionally includes a subset of Xtensa TIE headers.

- **Important symbols/configuration**
  - Only active when `__XTENSA__` is defined.
  - Includes:
    - `xtensa/tie/xt_core.h`
    - `xtensa/tie/xt_misc.h`
    - `xtensa/tie/xt_booleans.h`

- **Dependencies**
  - Xtensa compiler environment and TIE include tree.

- **Integration role**
  - Legacy include surface for old code expecting a single “base” Xtensa config header.

- **Risks**
  - Partial include set may be insufficient for newer code paths; can mask missing direct includes.
  - Non-Xtensa builds include nothing, so transitive symbol expectations can fail if not guarded.

- **Study notes**
  - Prefer modern direct includes where possible; keep this for compatibility-only paths.

---

### FILE: `sources/multimedia/sof/src/platform/mt8195/include/arch/xtensa/config/specreg.h`

- **Purpose**
  - Symbolic numeric IDs for Xtensa special registers used by `rsr/wsr/rur/wur`-style access and low-level assembly/C HAL code.

- **Important symbols/configuration**
  - Core loop/window/control regs: `LBEG/LEND/LCOUNT`, `WINDOWBASE/WINDOWSTART`, `PS`, `VECBASE`, etc.
  - Debug/breakpoint regs: `IBREAK*`, `DBREAK*`, `DEBUGCAUSE`.
  - Timer/interrupt regs: `CCOUNT`, `CCOMPARE_0..2`, `INTERRUPT`, `INTENABLE`.
  - Series-base aliases: `IBREAKA`, `DBREAKA`, `EPC`, `EPS`, `EXCSAVE`, `CCOMPARE`.
  - Special aliases for interrupt write/read semantics: `INTREAD`, `INTSET`, `INTCLEAR`.

- **Dependencies**
  - Includes `xtensa/corebits.h` for bitfield definitions.

- **Integration role**
  - Central naming layer so assembly/C code uses semantic names instead of hard-coded SR numbers.

- **Risks**
  - Wrong register index usage causes hard-to-debug low-level faults.
  - Assumes compatibility with the configured core’s actual special-register map.

- **Study notes**
  - Cross-reference with `core-isa.h` feature flags (e.g., whether related units/options are present before accessing corresponding regs).

---

### FILE: `sources/multimedia/sof/src/platform/mt8195/include/arch/xtensa/config/system.h`

- **Purpose**
  - System/board-oriented Xtensa config: software ABI/library choices, address map constants, cacheattr presets, and vector allocation sizes.

- **Important symbols/configuration**
  - Software choices: windowed ABI (`XSHAL_ABI=XTHAL_ABI_WINDOWED`), `XCLIB`, floating point enabled.
  - Address map:
    - Main RAM starts `0x40000000`; available-from `0x40000640` (reserving vector area).
    - Cached/BYPASS I/O blocks at `0x70000000` / `0x90000000`.
    - SIMIO at `0xC0000000`.
  - Cacheattr preset families: `ALLVALID`, `STRICT`, `TRAPNULL`, `ISS`, `XT2000`.
  - Vector metadata: reset/user/kernel/double/level2/level3/level4 vector sizes and ROM flags.

- **Dependencies**
  - Uses HAL enums/macros (`XTHAL_ABI_*`, `XTHAL_CLIB_*`).
  - Consumed by BSP/system init code and sometimes testbench/simulator hooks (`XSHAL_MAGIC_EXIT`).

- **Integration role**
  - Bridges core config to board/system memory layout and startup/link/runtime conventions.

- **Risks**
  - Header warns it is unstable and not for config-independent binaries; over-coupling higher layers to it harms portability.
  - Legacy `XT2000` compatibility macros may confuse platform-specific intent if reused blindly.

- **Study notes**
  - Distinguish this from `core-isa.h`: `core-isa.h` = processor capabilities; `system.h` = system mapping/policy around that core.

---

### FILE: `sources/multimedia/sof/src/platform/mt8195/include/arch/xtensa/config/tie-asm.h`

- **Purpose**
  - Assembly macros for saving/restoring optional non-CP state and CP1 (`AudioEngineLX`) state during context switch/exception handling.

- **Important symbols/configuration**
  - Save-area selector bitmask model: `XTHAL_SAS_*` and combiner `XTHAL_SAS3`.
  - Non-CP macros:
    - `xchal_ncp_store` / `xchal_ncp_load` manage `threadptr` and `br` depending on `select/alloc`.
  - CP1 macros:
    - `xchal_cp1_store` / `xchal_cp1_load` serialize AudioEngineLX regs (`aed0..15`, `aep0..3`, `u0..3`, and AE user regs like `ae_ovf_sar`, `ae_cbegin*`, etc.).
    - CP1 state area increments by 208 bytes.
  - Temp reg requirements: `XCHAL_NCP_NUM_ATMPS=1`, `XCHAL_CP1_NUM_ATMPS=1`, `XCHAL_SA_NUM_ATMPS=1`.
  - Empty macros for unconfigured CPs (`cp0`, `cp2..cp7`).

- **Dependencies**
  - Includes `xtensa/coreasm.h` (for save-area helper macros like `xchal_sa_start`, `xchal_sa_align`).
  - Depends on TIE instruction availability (`ae_*`, `rur/wur` AE uregs).

- **Integration role**
  - Core mechanism for preserving DSP co-processor state across preemption, ISR, task switch, and possibly power/exception transitions.

- **Risks**
  - Extremely sensitive to offsets/alignment and macro sequencing (`continue/ofs`); wrong use corrupts task state.
  - Must stay consistent with `tie.h` save-area declarations (`XCHAL_CP1_SA_SIZE`, list ordering).
  - Select/alloc filtering can skip stores/loads intentionally; misuse yields partial-restore bugs.

- **Study notes**
  - Verify runtime context-switch code calls matching store/load flavors and alignment guarantees (8-byte for CP1).

---

### FILE: `sources/multimedia/sof/src/platform/mt8195/include/arch/xtensa/config/tie.h`

- **Purpose**
  - C-level TIE/co-processor metadata: co-processor presence, save-area sizes/alignment, and detailed per-register save-area schema.

- **Important symbols/configuration**
  - Co-processor topology: one CP present (`XCHAL_CP_NUM=1`), CP ID mask `0x02`, CP1 is `AudioEngineLX`.
  - Save-area sizes:
    - `XCHAL_CP1_SA_SIZE=208`, align 8
    - `XCHAL_NCP_SA_SIZE=8`, align 4
    - total `XCHAL_TOTAL_SA_SIZE=224`, align 8
  - Declarative SA lists:
    - `XCHAL_NCP_SA_LIST` includes `threadptr`, `br`.
    - `XCHAL_CP1_SA_LIST` enumerates 33 entries including AE scalar/user/regfile state.
  - Instruction-length decode table: `XCHAL_BYTE0_FORMAT_LENGTHS` (256-entry byte-length mapping).

- **Dependencies**
  - Requires consumer-defined `XCHAL_SA_REG` macro to expand SA lists.
  - Paired with `tie-asm.h` implementation for actual store/load behavior.

- **Integration role**
  - Single source of truth for context-frame sizing and register inventory used by HAL, RTOS context management, and tooling/debug helpers.

- **Risks**
  - Any inconsistency between this declarative map and `tie-asm.h` procedural macros causes ABI/state corruption.
  - Table-driven instruction length decode must match core encoding; wrong table affects disassembly/decoder utilities.

- **Study notes**
  - Treat SA list order/size as ABI contract; validate against any hand-written context structs or assembly frame layouts.

