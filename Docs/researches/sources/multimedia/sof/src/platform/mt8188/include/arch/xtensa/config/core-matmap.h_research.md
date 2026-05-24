# Research: sources/multimedia/sof/src/platform/mt8188/include/arch/xtensa/config/core-matmap.h

Source group: `group-026036-b52989258b0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/mt8188/include/arch/xtensa/config/core-isa.h`
- **Purpose:** Auto-generated Xtensa core capability map for this MT8188 DSP target (`hifi5_7stg_I64D128`), used by HAL/kernel/low-level runtime to compile feature- and address-correct code.
- **Important symbols/config:**
  - ISA/features: `XCHAL_HAVE_WINDOWED=1`, `XCHAL_NUM_AREGS=64`, `XCHAL_HAVE_HIFI5=1`, `XCHAL_HAVE_HIFI5_VFPU=1`, `XCHAL_HAVE_USER_SPFPU=1`, `XCHAL_HAVE_EXCLUSIVE=1`.
  - Caches: 64KB I$, 128KB D$, 128-byte lines, writeback D-cache, dynamic cache enable.
  - Memory blocks: IRAM0/1 and DRAM0 base/size macros, `XCHAL_HAVE_IMEM_LOADSTORE=1`.
  - Interrupt fabric: 32 interrupts, level/type masks, timer/NMI/debug mappings.
  - Exception model: `XCHAL_XEA_VERSION=2`, vector base and per-vector addresses.
  - Protection: no MMU translation (`XCHAL_HAVE_IDENTITY_MAP=1`, `XCHAL_HAVE_TLBS=0`), MPU enabled with 32 entries.
- **Dependencies:** Consumed via `<xtensa/config/core.h>` and paired with other config headers (`core-matmap.h`, `specreg.h`, `tie*.h`).
- **Integration role:** Single source of truth for conditional compilation and low-level constants across SOF Xtensa platform code (context switching, ISR layout, cache setup, memory placement).
- **Risks:** Manual edits are brittle; mismatches with actual silicon/toolchain-generated config can cause hard faults (wrong vector addresses, invalid CP save size, cache/interrupt misprogramming).
- **Study notes:** Distinguish privileged-only section (`#ifndef XTENSA_HAL_NON_PRIVILEGED_ONLY`) from user-visible macros; many `HAVE_*` are intentionally always defined (0/1), so code should test value, not `#ifdef`.

### `sources/multimedia/sof/src/platform/mt8188/include/arch/xtensa/config/core-matmap.h`
- **Purpose:** Defines memory attribute aliases and MPU background map expansion macros.
- **Important symbols/config:**
  - Cache attribute aliases: `XCHAL_CA_WRITEBACK`, `XCHAL_CA_WRITETHRU`, `XCHAL_CA_BYPASS`, etc., built from `XTHAL_MEM_*` and `XTHAL_AR_*`.
  - Background map macro: `XCHAL_MPU_BACKGROUND_MAP(s)` emits two ranges: `0x00000000-0x7fffffff` and `0x80000000-0xffffffff`, both rights `7`, memtype `6`.
- **Dependencies:** Requires `XTHAL_*` constants and caller-provided `XCHAL_MPU_BGMAP(...)` macro before expansion.
- **Integration role:** Bridge between core MPU capability and actual region programming templates used by HAL/startup code.
- **Risks:** Misinterpreting rights/memtype numeric fields or redefining `XCHAL_MPU_BGMAP` incorrectly can silently produce unsafe access policy.
- **Study notes:** This file is declarative/meta-macro based; behavior depends on how consumer defines expansion macro.

### `sources/multimedia/sof/src/platform/mt8188/include/arch/xtensa/config/defs.h`
- **Purpose:** Backward-compat umbrella header for older Xtensa releases.
- **Important symbols/config:** Only guard macros and conditional includes of `xt_core.h`, `xt_misc.h`, `xt_booleans.h` under `__XTENSA__`.
- **Dependencies:** Depends on Xtensa toolchain headers in `<xtensa/tie/...>`.
- **Integration role:** Compatibility shim for legacy code expecting `defs.h`.
- **Risks:** Using it in new code may hide more precise dependency needs; non-`__XTENSA__` builds get no included content.
- **Study notes:** Treat as legacy include path, not feature-definition authority.

### `sources/multimedia/sof/src/platform/mt8188/include/arch/xtensa/config/key.h`
- **Purpose:** Currently empty placeholder.
- **Important symbols/config:** None.
- **Dependencies:** None in current content.
- **Integration role:** Likely reserved for generated key/config metadata in other builds.
- **Risks:** Code including this file and expecting symbols will fail if not guarded.
- **Study notes:** Verify whether other platforms populate this header before relying on it.

### `sources/multimedia/sof/src/platform/mt8188/include/arch/xtensa/config/secure.h`
- **Purpose:** Secure-mode memory region declarations for this core config.
- **Important symbols/config:**
  - All secure memory toggles off: `XCHAL_HAVE_SECURE_SRAM=0`, `...INSTRAM0/1=0`, `...DATARAM0=0`.
  - `XCHAL_SECURE_MEM_LIST` is empty.
- **Dependencies:** Intended to pair with secure-capable startup/MMU/MPU code paths.
- **Integration role:** Compile-time indication that secure partitions are not configured in this target build.
- **Risks:** Security-sensitive code assuming populated secure regions may compile but operate as non-secure.
- **Study notes:** Cross-check with `core-isa.h` (`XCHAL_HAVE_SECURE=0`) for consistency.

### `sources/multimedia/sof/src/platform/mt8188/include/arch/xtensa/config/specreg.h`
- **Purpose:** Numeric IDs for Xtensa special registers and register series bases.
- **Important symbols/config:**
  - Core specials: `LBEG/LEND/LCOUNT`, `WINDOWBASE/START`, `PS`, `VECBASE`, `EXCCAUSE`, `CCOUNT`, `CCOMPARE_n`, break/watch regs.
  - Series bases: `IBREAKA`, `DBREAKA`, `EPC`, `EPS`, `EXCSAVE`, `CCOMPARE`.
  - Interrupt aliases: `INTREAD/INTSET/INTCLEAR`.
- **Dependencies:** Includes `<xtensa/corebits.h>` for bitfield definitions.
- **Integration role:** Used by assembly/inline-asm and HAL helpers to access special registers by canonical names.
- **Risks:** Wrong constants break low-level register access immediately; this file must match actual core config.
- **Study notes:** Keep in sync with enabled features (e.g., registers for optional units may exist symbolically but be unusable if feature off).

### `sources/multimedia/sof/src/platform/mt8188/include/arch/xtensa/config/system.h`
- **Purpose:** System/board-level Xtensa HAL config (software ABI/lib choices, address map, cacheattr presets, vector sizing).
- **Important symbols/config:**
  - SW options: windowed ABI (`XSHAL_ABI=XTHAL_ABI_WINDOWED`), `XCLIB`, floating-point enabled.
  - Address map: RAM, bypass RAM, IO block cached/bypass regions, simulator I/O base.
  - Cacheattr presets: `XSHAL_ALLVALID_*`, `XSHAL_STRICT_*`, `XSHAL_TRAPNULL_*`, and XT2000-specific variants.
  - Vector placement/sizes: reset vector addr/size and per-exception vector size/ROM flags.
- **Dependencies:** Uses `XTHAL_*` constants; conceptually layered above core config.
- **Integration role:** Feeds startup/link/runtime assumptions that are system-memory-map dependent (not purely core ISA dependent).
- **Risks:** Header itself warns it is unstable and not for config-independent binaries; including it broadly can over-couple code to one board map.
- **Study notes:** Separate “core-intrinsic” constants (from `core-isa.h`) vs “board/system map” constants here when auditing portability.

### `sources/multimedia/sof/src/platform/mt8188/include/arch/xtensa/config/tie-asm.h`
- **Purpose:** Assembly macros for saving/restoring non-core optional/TIE/coprocessor state.
- **Important symbols/config:**
  - Selection bitmasks: `XTHAL_SAS_*` for opt/TIE, compiler-use, ABI category.
  - NCP save/load macros: `xchal_ncp_store`, `xchal_ncp_load` (threadptr + boolean register handling).
  - CP1 (AudioEngineLX) save/load: `xchal_cp1_store`, `xchal_cp1_load`, large explicit state sequence (AED/AEP/U regs + user regs).
  - Temp requirements: `XCHAL_NCP_NUM_ATMPS=1`, `XCHAL_CP1_NUM_ATMPS=1`.
- **Dependencies:** Includes `<xtensa/coreasm.h>` and relies on Xtensa AE instructions/register names.
- **Integration role:** Critical for context switching, ISR prologue/epilogue, RTOS task save areas when AudioEngine coprocessor state is live.
- **Risks:** Alignment/offset mistakes are catastrophic (state corruption); macros must match `tie.h` save-area sizes exactly.
- **Study notes:** Confirm save area allocation is 16-byte aligned and at least 400 bytes total when CP state is included.

### `sources/multimedia/sof/src/platform/mt8188/include/arch/xtensa/config/tie.h`
- **Purpose:** C-side metadata for TIE/coprocessor presence and save-area layout.
- **Important symbols/config:**
  - Coprocessor config: one CP present (`XCHAL_CP_NUM=1`), CP1=`AudioEngineLX`, `XCHAL_CP1_SA_SIZE=384`, align 16.
  - Non-CP optional state: `XCHAL_NCP_SA_SIZE=8`.
  - Total context extension: `XCHAL_TOTAL_SA_SIZE=400`, align 16.
  - Detailed register inventory: `XCHAL_NCP_SA_LIST`, `XCHAL_CP1_SA_LIST` with per-register metadata.
  - Instruction-length lookup tables: `XCHAL_OP0_FORMAT_LENGTHS`, `XCHAL_BYTE0_FORMAT_LENGTHS`.
- **Dependencies:** Consumed by HAL/context code and expected to match assembly macros in `tie-asm.h`.
- **Integration role:** Authoritative structural contract for state-save buffers and debug/introspection tooling.
- **Risks:** Any divergence from `tie-asm.h` or runtime allocator assumptions causes ABI-level corruption during task switches or exception unwinds.
- **Study notes:** Treat `tie.h` + `tie-asm.h` as a coupled pair; verify both together during upgrades/regeneration.

