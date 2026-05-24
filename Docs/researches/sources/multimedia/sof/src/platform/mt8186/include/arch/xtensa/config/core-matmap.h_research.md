# Research: sources/multimedia/sof/src/platform/mt8186/include/arch/xtensa/config/core-matmap.h

Source group: `group-026029-2a82550150bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/mt8186/include/arch/xtensa/config/core-isa.h`
- **Purpose:** Master auto-generated Xtensa core capability header for this MT8186 DSP target; drives conditional compilation for ISA, memory system, interrupts, exceptions, debug, MPU/MMU, and optional engine features.
- **Important symbols/configuration:** `XCHAL_CORE_ID="hifi5_7stg_I64D128"`, little-endian (`XCHAL_HAVE_BE=0`), windowed ABI hardware (`XCHAL_HAVE_WINDOWED=1`, 64 AREGs), HiFi5 enabled (`XCHAL_HAVE_HIFI5=1`) with SP/HP VFPU and NN-MAC, L1 I/D cache 64K/128K (line 128B), XEA2 exceptions, MPU present (`XCHAL_HAVE_MPU=1`, 32 entries), MMU page-table mode absent (`XCHAL_HAVE_PTP_MMU=0`), AXI+ECC present, 32 interrupts with fixed level/type maps.
- **Dependencies:** Consumed via `xtensa/config/core.h`; references `XTHAL_INTTYPE_*` and timer constants from HAL headers; privileged block depends on `XTENSA_HAL_NON_PRIVILEGED_ONLY`.
- **Integration role:** Foundational hardware contract for low-level SOF/XTOS/HAL code (context handling, vector layout, cache ops, ISR routing, memory protection assumptions).
- **Risks:** Any mismatch with actual silicon/toolchain-generated config can cause hard faults (wrong vectors/interrupt levels), broken context save/restore, or invalid cache/MPU behavior; many features are compile-time constants so drift is silent.
- **Study notes:** Treat as generated artifact, not hand-maintained logic; when debugging platform issues, first verify this file’s build/config IDs and key flags match firmware image and DSP core revision.

### `sources/multimedia/sof/src/platform/mt8186/include/arch/xtensa/config/core-matmap.h`
- **Purpose:** Defines memory attribute macros and default MPU background mapping semantics for this core.
- **Important symbols/configuration:** Cache/device/rights composite macros like `XCHAL_CA_WRITEBACK`, `XCHAL_CA_BYPASS*`, `XCHAL_CA_R/RX/RW/RWX`; `XCHAL_HAVE_CA_WRITEBACK_NOALLOC=1`; `XCHAL_MPU_BACKGROUND_MAP(s)` defines two broad regions (`0x00000000-0x7fffffff` and `0x80000000-0xffffffff`) both with rights/memtype tuple `(7,6)`.
- **Dependencies:** Requires `XTHAL_MEM_*` and `XTHAL_AR_*` constants; background map expansion requires caller-defined `XCHAL_MPU_BGMAP(...)`.
- **Integration role:** Used by MPU setup and memory policy code to translate symbolic cache/protection intent into low-level map entries.
- **Risks:** The background map is intentionally coarse; if platform code forgets to install finer MPU entries, access policy may be overly permissive. Macro-expansion model is easy to misuse if `XCHAL_MPU_BGMAP` contract is not followed.
- **Study notes:** Read alongside MPU init path and `core-isa.h` MPU constants to confirm final runtime region policy.

### `sources/multimedia/sof/src/platform/mt8186/include/arch/xtensa/config/defs.h`
- **Purpose:** Legacy compatibility umbrella header for older Xtensa releases.
- **Important symbols/configuration:** Only guard macro `_XTENSA_BASE_HEADER`; includes `xt_core.h`, `xt_misc.h`, `xt_booleans.h` when `__XTENSA__` is defined.
- **Dependencies:** Toolchain-provided `xtensa/tie/*` headers.
- **Integration role:** Lets legacy code include one historical entry point while still picking up core/TIE definitions.
- **Risks:** Limited subset by design; new code relying on modern headers may miss definitions if this is used as primary include.
- **Study notes:** Prefer modern direct includes in new low-level code; keep this for compatibility-only paths.

### `sources/multimedia/sof/src/platform/mt8186/include/arch/xtensa/config/key.h`
- **Purpose:** Placeholder file in this tree snapshot.
- **Important symbols/configuration:** None (empty content).
- **Dependencies:** None in-file.
- **Integration role:** Likely reserved/generated slot in Xtensa config package layout.
- **Risks:** Code assuming key material or macros here will fail at compile time.
- **Study notes:** Confirm whether other platforms populate `key.h`; this target does not.

### `sources/multimedia/sof/src/platform/mt8186/include/arch/xtensa/config/secure.h`
- **Purpose:** Secure-mode memory-region capability declarations.
- **Important symbols/configuration:** All secure-region flags disabled (`XCHAL_HAVE_SECURE_* = 0`), empty `XCHAL_SECURE_MEM_LIST`.
- **Dependencies:** Standalone macro header, consumed by secure/boot/runtime policy code if present.
- **Integration role:** Explicitly indicates this core config does not expose secure SRAM/IRAM/DRAM regions through these HAL macros.
- **Risks:** Security-sensitive code that assumes non-empty secure regions must handle this “no secure local memory” configuration safely.
- **Study notes:** Pair with `core-isa.h` (`XCHAL_HAVE_SECURE=0`) for full secure-feature status.

### `sources/multimedia/sof/src/platform/mt8186/include/arch/xtensa/config/specreg.h`
- **Purpose:** Numeric IDs for Xtensa special registers and register-series bases.
- **Important symbols/configuration:** Register numbers for loop regs (`LBEG/LEND/LCOUNT`), windowing, debug break regs, exception regs (`EPC_n`, `EPS_n`, `EXCSAVE_n`), interrupt/timer regs (`INTENABLE`, `CCOUNT`, `CCOMPARE_n`), and aliases (`INTREAD/INTSET/INTCLEAR`).
- **Dependencies:** Includes `xtensa/corebits.h` for bitfield definitions.
- **Integration role:** Enables assembly/C inline-asm to reference special registers symbolically rather than hard-coded numbers.
- **Risks:** Incorrect assumptions about availability of listed SRs across cores can break portable code; this file is target-specific.
- **Study notes:** Use with `core-isa.h` feature flags (e.g., timers, debug) before touching SRs conditionally.

### `sources/multimedia/sof/src/platform/mt8186/include/arch/xtensa/config/system.h`
- **Purpose:** System/board-oriented configuration (software ABI/lib choice, address map, cacheattr presets, vector allocation sizes), distinct from pure core config.
- **Important symbols/configuration:** Windowed ABI (`XSHAL_ABI=XTHAL_ABI_WINDOWED`), XCLIB selection, floating-point enabled, RAM and IO block virtual/physical ranges, multiple cacheattr policy presets (`ALLVALID`, `STRICT`, `TRAPNULL`, `XT2000`), vector base/size/isrom values.
- **Dependencies:** Uses `XTHAL_ABI_*`, `XTHAL_CLIB_*`; logically paired with board/LSP memory maps.
- **Integration role:** Supplies constants for linker/startup/runtime code that maps memory and installs vectors for this configured system model.
- **Risks:** Header itself warns against use in config-independent binaries; misuse can hard-bind binaries to one memory map. Some “XT2000/ISS” compatibility macros may be historical and confusing if interpreted as actual board identity.
- **Study notes:** Separate “core truth” (`core-isa.h`) from “system policy” (`system.h`) during debugging to avoid mixing concerns.

### `sources/multimedia/sof/src/platform/mt8186/include/arch/xtensa/config/tie-asm.h`
- **Purpose:** Assembler macros for saving/restoring optional non-CP state and TIE coprocessor state during context switches or exception handling.
- **Important symbols/configuration:** `XTHAL_SAS_*` selection flags; `xchal_ncp_store/load` for `threadptr` and `br`; CP1 (`AudioEngineLX`) store/load macros saving 384-byte state (AED0-31, AEP0-3, U0-3, AE/FCR-related uregs); `XCHAL_NCP_NUM_ATMPS=1`, `XCHAL_CP1_NUM_ATMPS=1`; CP0/2-7 macros are no-ops.
- **Dependencies:** Includes `xtensa/coreasm.h`; depends on Xtensa AE instructions and assembler macros like `xchal_sa_start/xchal_sa_align`.
- **Integration role:** Critical low-level primitive for preserving DSP/vector coprocessor state across task switches/ISRs.
- **Risks:** Alignment/offset mistakes are catastrophic (silent state corruption). `select/alloc` mask misuse can skip required registers. Must stay consistent with `tie.h` save-area metadata.
- **Study notes:** Verify save/restore symmetry and total size/alignment against scheduler context frame definitions.

### `sources/multimedia/sof/src/platform/mt8186/include/arch/xtensa/config/tie.h`
- **Purpose:** C-preprocessor metadata describing TIE/coproc presence and precise save-area schema for optional/custom registers.
- **Important symbols/configuration:** One coprocessor (`XCHAL_CP_NUM=1`) at ID 1 (`AudioEngineLX`), `XCHAL_CP1_SA_SIZE=384`, `XCHAL_NCP_SA_SIZE=8`, `XCHAL_TOTAL_SA_SIZE=400`; exhaustive `XCHAL_CP1_SA_LIST` and `XCHAL_NCP_SA_LIST` entries with per-register size/alignment/ID metadata.
- **Dependencies:** Consumed by code/macros that define `XCHAL_SA_REG(...)` to expand register lists; logically coupled to `tie-asm.h`.
- **Integration role:** Single source of truth for context-frame layout calculations, register filtering, and tooling/debug metadata for TIE state.
- **Risks:** If this metadata drifts from assembly implementation, context save areas become incompatible. Large macro lists are hard to audit manually.
- **Study notes:** Cross-check `XCHAL_TOTAL_SA_SIZE` and CP/NCP lists with actual context structs and assembly prolog/epilog code paths.

