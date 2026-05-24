# Research: sources/multimedia/sof/src/platform/mt8196/include/arch/xtensa/config/core-matmap.h

Source group: `group-026050-ba0c65e51c7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/platform/mt8196/include/arch/xtensa/config/core-isa.h`
- Purpose: Auto-generated Xtensa core capability map for MT8196 DSP target; defines ISA, memory, interrupt, exception, debug, cache, MPU/MMU, and local RAM layout.
- Important symbols/configuration: `XCHAL_CORE_ID="HiFi5_MPU_lock_2023_11"`, LX7.1.8 core, windowed ABI support (`XCHAL_HAVE_WINDOWED=1`, 64 AREGs), HiFi5 + NN/MAC + VFPU flags enabled, SP FP enabled (`XCHAL_HAVE_FP=1`, DFP off), I/D caches 64KB/128KB with 128-byte lines, writeback D-cache and no coherence, MMU off + MPU on (`XCHAL_HAVE_MPU=1`, 32 entries, locked), unaligned load/store raise exceptions, interrupts/timers mapped (timers on 26/27/28, NMI on 25), vector base reset at `0x4e100400`.
- Dependencies: Pulled via `xtensa/config/core.h`; relies on Xtensa HAL constants/types (e.g., `XTHAL_INTTYPE_*`, timer/unconfigured enums).
- Integration role: Central truth source for low-level HAL/RTOS/SOF platform code generation paths, context switching assumptions, ISR level mapping, memory protection setup, and vector placement.
- Risks: Any divergence from real silicon/toolchain config breaks ABI/ISR/vector behavior; non-coherent cache + writeback can cause DMA coherency bugs; strict unaligned exceptions can fault generic code; MPU-lock config reduces runtime remap flexibility.
- Study notes: Treat as generated artifact, not hand-edited. Cross-check with `tie.h`/`tie-asm.h` for state-save completeness and with linker/vector scripts for address consistency.

## FILE: `sources/multimedia/sof/src/platform/mt8196/include/arch/xtensa/config/core-matmap.h`
- Purpose: Defines memory access attribute macros and MPU background map expansion macros for this core configuration.
- Important symbols/configuration: `XCHAL_CA_*` mappings (`WRITEBACK`, `WRITETHRU`, `BYPASS`, etc.), `XCHAL_HAVE_CA_WRITEBACK_NOALLOC=1`, `XCHAL_MPU_BACKGROUND_MAP(s)` defines two broad regions (`0x00000000-0x7fffffff` and `0x80000000-0xffffffff`) with rights/memtype numeric tuples.
- Dependencies: Uses `XTHAL_MEM_*` and `XTHAL_AR_*` constants; expects caller-provided `XCHAL_MPU_BGMAP(...)` macro before expanding background map.
- Integration role: Shared template for MPU initialization and legacy cache-attribute compatibility logic in HAL/startup code.
- Risks: Misunderstanding rights/memtype encoding or missing `XCHAL_MPU_BGMAP` definition causes wrong MPU programming; broad default regions can be too permissive if not overridden.
- Study notes: Read alongside MPU setup code that defines `XCHAL_MPU_BGMAP`; this file is macro plumbing, not final register writes.

## FILE: `sources/multimedia/sof/src/platform/mt8196/include/arch/xtensa/config/defs.h`
- Purpose: Backward-compat umbrella header for older Xtensa flows.
- Important symbols/configuration: Only guards + conditional includes under `__XTENSA__`: `xt_core.h`, `xt_misc.h`, `xt_booleans.h`.
- Dependencies: Xtensa compiler define `__XTENSA__` and TIE headers.
- Integration role: Legacy compatibility shim so older code paths can include one historical header.
- Risks: On non-Xtensa builds it expands to almost nothing; code that assumes symbols always appear can break.
- Study notes: Prefer modern direct includes unless maintaining legacy code.

## FILE: `sources/multimedia/sof/src/platform/mt8196/include/arch/xtensa/config/key.h`
- Purpose: Minimal config-key marker header with include guard.
- Important symbols/configuration: Defines `TENSILICA_CONFIG_KEY` and includes `xtensa/xtensa-types.h`.
- Dependencies: Xtensa base type header.
- Integration role: Presence/guard sanity for config package identity in include graphs.
- Risks: Licensing/proprietary notice is stricter than nearby BSD-style files; redistribution policy may differ.
- Study notes: Functionally tiny; mostly packaging/identity infrastructure.

## FILE: `sources/multimedia/sof/src/platform/mt8196/include/arch/xtensa/config/secure.h`
- Purpose: Secure-memory capability declaration for this core config.
- Important symbols/configuration: All secure region flags disabled (`XCHAL_HAVE_SECURE_* = 0`), `XCHAL_SECURE_MEM_LIST` is empty.
- Dependencies: None beyond inclusion.
- Integration role: Lets security-aware code compile paths out for this target.
- Risks: Code assuming non-empty secure list may mis-handle empty initializer/macros.
- Study notes: Confirms secure partitioning is not provided by this config layer.

## FILE: `sources/multimedia/sof/src/platform/mt8196/include/arch/xtensa/config/specreg.h`
- Purpose: Symbolic numeric IDs for Xtensa special registers and series bases.
- Important symbols/configuration: Register IDs for loop regs, window regs, MPU/debug/interrupt regs, `CCOUNT/CCOMPARE*`, `VECBASE`, `EXCCAUSE`, plus aliases (`INTREAD/INTSET`) and base macros (`EPC`, `EPS`, etc.).
- Dependencies: Includes `xtensa/corebits.h` for bitfield definitions.
- Integration role: Used by low-level asm/C inline asm to reference special registers symbolically rather than magic numbers.
- Risks: Hard-coded numeric mappings are core-specific; reusing across incompatible core configs can silently corrupt behavior.
- Study notes: Pair with `core-isa.h` feature flags before using any register path.

## FILE: `sources/multimedia/sof/src/platform/mt8196/include/arch/xtensa/config/system.h`
- Purpose: System/board-oriented HAL config: software options, memory map constants, cache attribute presets, and vector allocation sizes.
- Important symbols/configuration: Windowed ABI + XCLIB + FP enabled, cached/bypass IO blocks, RAM ranges, many `XSHAL_*_CACHEATTR_*` presets (`ALLVALID/STRICT/TRAPNULL/ISS/XT2000`), vector physical addresses/sizes and ROM flags.
- Dependencies: Uses `XTHAL_ABI_*` and `XTHAL_CLIB_*` symbolic constants; intended to be included only by system-specific code.
- Integration role: Bridges core config to board/system memory assumptions for startup, cache mode setup, and vector placement policies.
- Risks: Header itself warns it is unstable and not for config-independent binaries; wrong use can bake board assumptions into portable code.
- Study notes: Treat as platform/BSP policy layer, distinct from core capability layer in `core-isa.h`.

## FILE: `sources/multimedia/sof/src/platform/mt8196/include/arch/xtensa/config/tie-asm.h`
- Purpose: Assembly macros for saving/restoring optional and TIE/coprocessor state during context switches/exceptions.
- Important symbols/configuration: `xchal_ncp_store/load` handles `threadptr` + `br`; `xchal_cp1_store/load` handles AudioEngineLX CP state; CP1 save area implied 384 bytes aligned to 16; unconfigured CP0/2..7 macros are empty stubs.
- Dependencies: Includes `xtensa/coreasm.h`; requires assembler support for AE instructions/registers (`ae_s64.i`, `aed*`, `u*`, etc.) and HAL save-area helper macros (`xchal_sa_start`, `xchal_sa_align`).
- Integration role: Critical ABI/runtime machinery for preserving DSP/vector state across task switches and interrupts.
- Risks: Offset/alignment logic is fragile; manual edits can desynchronize save/restore symmetry and corrupt execution state.
- Study notes: Validate against `tie.h` metadata (`XCHAL_CP1_SA_SIZE`, reg lists) and RTOS context-switch frame layout.

## FILE: `sources/multimedia/sof/src/platform/mt8196/include/arch/xtensa/config/tie.h`
- Purpose: C-side compile-time description of TIE/coprocessor presence and save-area metadata.
- Important symbols/configuration: One coprocessor (`XCHAL_CP_NUM=1`), CP1 is `audio_engine_lx` (ID 1), CP1 state save size/alignment `384/16`, NCP size/alignment `8/4`, total `400/16`; exhaustive `XCHAL_CP1_SA_LIST` register metadata for AE user regs, regfiles, and control regs.
- Dependencies: Uses `UINT32_C` and Xtensa HAL expansion conventions (`XCHAL_SA_REG(...)` macro consumers).
- Integration role: Drives generic context-save code generation/introspection and keeps toolchain/runtime aware of concrete extended register state.
- Risks: Must stay consistent with `tie-asm.h`; partial edits can create ABI-level corruption in save/restore.
- Study notes: Best read as declarative schema; real behavior comes from consumers that expand `XCHAL_*_SA_LIST` macros.

