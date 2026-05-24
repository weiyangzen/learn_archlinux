# Research: sources/multimedia/sof/src/platform/amd/acp_7_0/include/arch/xtensa/config/core-matmap.h

Source group: `group-025934-d6e1026351ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/amd/acp_7_0/include/arch/xtensa/config/core-isa.h`
- **Purpose:** Auto-generated core capability map for the ACP_7_0 Xtensa target (`ACP_7_0_HiFi5_NNE_PROD`); central compile-time truth for ISA, memory hierarchy, interrupts, exceptions, debug, and privilege features.
- **Important symbols/config:** `XCHAL_HAVE_WINDOWED=1`, `XCHAL_NUM_AREGS=64`, HiFi/XNNE features (`XCHAL_HAVE_HIFI5=1`, `XCHAL_HAVE_XNNE=1`), FP enabled (`XCHAL_HAVE_FP=1`), cache geometry (`I/D cache 128KB, 128B lines, 4-way`), local IRAM/DRAM (both 512KB), IDMA (`1 channel`, interrupts `9/10`), MPU (`32 entries`), XEA2 vectors at `0x7F000xxx`.
- **Dependencies:** Included via `xtensa/config/core.h`; relies on HAL constants/types like `XTHAL_INTTYPE_*` and `XTHAL_TIMER_UNCONFIGURED`.
- **Integration role:** Used by low-level runtime, context-switching, interrupt/exception code, MPU/cache setup, and feature-gated DSP kernels.
- **Risks:** Generated header must stay in lockstep with actual hardware/toolchain build; mismatches can break ABI assumptions, interrupt routing, vector addresses, or coprocessor save/restore behavior.
- **Study notes:** This target is a windowed LX7-class core with HiFi5 + XNNE, identity-map style MMU behavior plus MPU enforcement, and no cache coherence.

## `sources/multimedia/sof/src/platform/amd/acp_7_0/include/arch/xtensa/config/core-matmap.h`
- **Purpose:** Defines cache/memory attribute macros and MPU background map policy for this core.
- **Important symbols/config:** Attribute aliases like `XCHAL_CA_WRITEBACK`, `XCHAL_CA_BYPASS`, `XCHAL_CA_ILLEGAL`; `XCHAL_MPU_BACKGROUND_MAP(s)` splits address space into two broad regions (`0x00000000-0x7fffffff` and `0x80000000-0xffffffff`) with rights/memtype tuples.
- **Dependencies:** Requires `XTHAL_MEM_*` and `XTHAL_AR_*` constants from Xtensa HAL headers; caller must provide `XCHAL_MPU_BGMAP(...)` macro expansion target.
- **Integration role:** Consumed by MPU initialization code and generic HAL mapping helpers.
- **Risks:** Misinterpreting rights/memtype numeric fields in background map can silently weaken protection defaults.
- **Study notes:** Minimal file; mostly a macro contract layer between generated config and platform MPU setup code.

## `sources/multimedia/sof/src/platform/amd/acp_7_0/include/arch/xtensa/config/defs.h`
- **Purpose:** Backward-compatibility umbrella header for old Xtensa include patterns.
- **Important symbols/config:** Guarded by `__XTENSA__`; includes `xt_core.h`, `xt_misc.h`, `xt_booleans.h`.
- **Dependencies:** Xtensa TIE headers in `xtensa/tie/`.
- **Integration role:** Legacy compatibility for code expecting `_XTENSA_BASE_HEADER` behavior.
- **Risks:** Easy to over-include; modern code should usually include specific headers directly.
- **Study notes:** Explicitly documented as compatibility-only and partial.

## `sources/multimedia/sof/src/platform/amd/acp_7_0/include/arch/xtensa/config/specreg.h`
- **Purpose:** Numeric symbolic names for Xtensa special registers and register series bases.
- **Important symbols/config:** Core SR mappings (`LBEG/LEND/LCOUNT`, `PS`, `EXCCAUSE`, `CCOUNT`, `INTENABLE`, `MEMCTL`, `CACHEADRDIS`, `MPUENB`), debug/breakpoint regs, exception save/restore banks, `CCOMPARE` regs.
- **Dependencies:** Includes `xtensa/corebits.h` for bitfield definitions.
- **Integration role:** Assembly/C inline-asm code uses these numeric IDs with `rsr/wsr/rur/wur`.
- **Risks:** Wrong SR numbers directly corrupt low-level behavior; this file is architecture-critical.
- **Study notes:** Includes alias cases like `INTREAD/INTSET` sharing register number `226`.

## `sources/multimedia/sof/src/platform/amd/acp_7_0/include/arch/xtensa/config/system.h`
- **Purpose:** System-level (not just core-level) HAL config: ABI/lib choices, memory map regions, cacheattr presets, vector slot sizes.
- **Important symbols/config:** Windowed ABI (`XSHAL_ABI_WINDOWED`), XCLIB, floating-point ABI enabled; major address map blocks (`ROM 0x50000000`, `RAM 0x60000000`, bypass RAM `0x20000000`, I/O cached/bypass blocks); cacheattr presets (`ALLVALID`, `STRICT`, `TRAPNULL`, `XT2000`); vector sizes and ROM flags.
- **Dependencies:** Uses `XTHAL_*` ABI/CLIB constants and core vector addresses.
- **Integration role:** Board/system startup, linker assumptions, cache mode init, simulator/board compatibility behavior.
- **Risks:** File itself warns it is unstable and not for configuration-independent binaries; coupling to board assumptions can cause portability issues.
- **Study notes:** Mixes generic and XT2000/ISS compatibility macros, so consumers should pick the intended profile explicitly.

## `sources/multimedia/sof/src/platform/amd/acp_7_0/include/arch/xtensa/config/tie-asm.h`
- **Purpose:** Assembler macros for saving/restoring optional and TIE/coproc state during context switches or exception handling.
- **Important symbols/config:** Selection bitmasks (`XTHAL_SAS_*`), `xchal_ncp_store/load` for non-CP state (`threadptr`, `br`, `xnne_rerr`), `xchal_cp1_store/load` for `AudioEngineLX` state (384-byte aligned block), empty stubs for unconfigured CPs.
- **Dependencies:** Includes `xtensa/coreasm.h`; depends on generated register model matching `tie.h` metadata.
- **Integration role:** Kernel/RTOS low-level save-area logic and interrupt/task context management for HiFi/AE state.
- **Risks:** Alignment/offset logic is delicate; any manual change can break ABI-compatible context layout and cause silent DSP corruption.
- **Study notes:** CP1 save/restore covers scalar uregs plus wide AE regfiles (`aed*`, `aep*`, `u*`), matching heavy DSP extension usage.

## `sources/multimedia/sof/src/platform/amd/acp_7_0/include/arch/xtensa/config/tie.h`
- **Purpose:** Compile-time C metadata for TIE/coproc presence and exact save-area schema.
- **Important symbols/config:** `XCHAL_CP_NUM=1`, CP1=`AudioEngineLX`, CP1 save area `384B/16B align`; NCP save area `12B`; total optional/custom save area `400B`; exhaustive `XCHAL_*_SA_LIST` register inventory (threadptr, br, xnne_rerr, AE uregs/regfiles).
- **Dependencies:** Consumer must define expansion macro `XCHAL_SA_REG(...)`; paired with `tie-asm.h` and runtime context management.
- **Integration role:** Drives generated/unrolled save-restore tables, debugger metadata, and any generic HAL code that iterates state descriptors.
- **Risks:** If runtime save logic and this schema diverge, context corruption is likely; also easy to misuse because many fields are packed semantics.
- **Study notes:** `XCHAL_OP0_FORMAT_LENGTHS` and `XCHAL_BYTE0_FORMAT_LENGTHS` encode instruction length decoding tables for this FLIX profile.

