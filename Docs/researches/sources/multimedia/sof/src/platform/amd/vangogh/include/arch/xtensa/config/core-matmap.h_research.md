# Research: sources/multimedia/sof/src/platform/amd/vangogh/include/arch/xtensa/config/core-matmap.h

Source group: `group-025959-40906503757b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `core-isa.h` — Xtensa core capability contract
- **Purpose**: Auto-generated hardware/ISA configuration header for this Vangogh Xtensa core (`ACP_5_0_001_PROD`), used as compile-time truth for HAL, low-level runtime, exception code, cache/TLB setup, and context-switch code.
- **Important symbols/config**:
  - ISA/features: windowed ABI (`XCHAL_HAVE_WINDOWED=1`, `XCHAL_NUM_AREGS=64`), density/loops/minmax/sext/mul/div enabled, no exclusive ops (`XCHAL_HAVE_EXCLUSIVE=0`), threadptr/booleans/coprocessor enable present.
  - DSP/FP profile: HiFi3/HiFi3Z + VFPU enabled, SP FP enabled, DP FP disabled.
  - Memory hierarchy: 128KB I-cache + 128KB D-cache, 64B lines, D-cache writeback, dynamic cache way/enable support.
  - Local memories: 1MB IRAM at `0x20000000`, 1MB DRAM at `0xE0000000`.
  - Interrupt topology: 9 interrupts, 2 timers, NMI at int7, XEA2 exception architecture.
  - MMU style: TLB-based identity map (`XCHAL_HAVE_IDENTITY_MAP=1`), no full PTP MMU.
- **Dependencies**: Consumed by Xtensa HAL headers (`core.h`, `hal.h`), interrupt/vector code, cache/TLB init, assembly context management, and any code gated by `XCHAL_HAVE_*`.
- **Integration role**: Foundational feature matrix; other headers (`core-matmap.h`, `tie*.h`, `system.h`) assume these capabilities and numeric limits.
- **Risks**:
  - Hard-coded assumptions (interrupt levels, vector addresses, cache policies) can break portability to other Xtensa builds.
  - Manual changes are hazardous; should track generated toolchain output.
  - Unaligned accesses trap (`XCHAL_UNALIGNED_*_EXCEPTION=1`): easy source of runtime faults in packed/unaligned data paths.
- **Study notes**:
  - Treat `XCHAL_HAVE_*`/counts as authoritative guards before emitting special instructions.
  - Validate exception/interrupt handlers against level masks and `EXCM_LEVEL=5`.
  - Cache/MMU behavior here should be read together with `core-matmap.h` and `system.h`.

## `core-matmap.h` — memory attribute + static TLB mapping model
- **Purpose**: Encodes cache attribute semantics and TLB layout/mapping behavior for this core configuration.
- **Important symbols/config**:
  - Cache attribute tables: `XCHAL_FCA_LIST`, `XCHAL_LCA_LIST`, `XCHAL_SCA_LIST`; canonical modes `XCHAL_CA_BYPASS`, `XCHAL_CA_WRITEBACK`, `XCHAL_CA_ILLEGAL`.
  - MMU/TLB model: 1-way ITLB + 1-way DTLB, each with 8 entries, no auto-refill ways, single page size (`log2=29`, 512MB regions).
  - Static identity-style mapping via fixed VPN/PPN constants per entry (`0x0,0x20000000,...,0xE0000000`), reset CA values mostly bypass (`0x02`).
- **Dependencies**: Uses HAL cache attribute enums/macros (`XTHAL_*`, `XCHAL_SEP`), and relies on capability context from `core-isa.h`.
- **Integration role**: Drives low-level address translation/cacheability setup and informs what software can safely expect from translation hardware.
- **Risks**:
  - Large fixed 512MB granularity limits fine-grained protection/caching strategy.
  - No ARF means misses are not hardware-refilled; software assumptions about demand paging would be wrong.
  - Misinterpreting CA encodings can cause subtle coherency/perf bugs.
- **Study notes**:
  - Read as “effective static map policy,” not a general-purpose MMU configuration.
  - Cross-check `XCHAL_HAVE_CACHEATTR`/`XCHAL_HAVE_MIMIC_CACHEATTR` behavior in `core-isa.h` when reasoning about runtime CA programming.

## `specreg.h` — special register numeric map
- **Purpose**: Symbolic names to special-register indices for Xtensa `rsr/wsr/rur/wur` access.
- **Important symbols/config**:
  - Core control/state registers: `PS`, `EXCCAUSE`, `EXCVADDR`, `PRID`, `MEMCTL`, `ATOMCTL`.
  - Interrupt/timer registers: `INTERRUPT`, `INTENABLE`, `CCOUNT`, `CCOMPARE_0/1`.
  - Debug/breakpoint registers: `IBREAK*`, `DBREAK*`, `DEBUGCAUSE`, `EPC_n`, `EPS_n`, `EXCSAVE_n`.
  - Loop/window registers: `LBEG/LEND/LCOUNT`, `WINDOWBASE/WINDOWSTART`.
- **Dependencies**: Includes `xtensa/corebits.h` for bitfield definitions; used by assembly/C inline asm in HAL/kernel/RTOS layers.
- **Integration role**: Common register-number vocabulary that must match the core config for exception, debug, timer, and context code.
- **Risks**:
  - Wrong register index usage is catastrophic and hard to debug.
  - Some aliases (`INTREAD/INTSET/INTCLEAR`) share numbers; misuse can create read/write semantic bugs.
- **Study notes**:
  - Pair this header with privileged ISA docs and `core-isa.h` presence bits before touching a register in portable code.
  - Especially relevant for writing exception entry/exit and timing infrastructure.

## `system.h` — system/board memory-map and software profile constants
- **Purpose**: System-configuration HAL header (not core-generic) defining ABI/library choices, memory regions, cacheattr presets, and vector size metadata.
- **Important symbols/config**:
  - Software profile: windowed ABI, newlib, floating-point ABI enabled.
  - Memory map: cached I/O block at `0x70000000`, bypass I/O at `0x90000000`, RAM at `0x60000000`, RAM bypass alias at `0x40000000`.
  - CacheATTR presets: generic/strict/trapnull/ISS/XT2000 variants (`XSHAL_*_CACHEATTR_*`).
  - Vector placement/sizes: reset/user/kernel/intlevel/NMI vector sizes and ROM flags.
- **Dependencies**: Depends conceptually on core cache/MMU capabilities from `core-isa.h` and matmap policy.
- **Integration role**: Bridges core HAL with board/LSP memory assumptions; used by startup, linker/runtime init, testbench hooks, and cacheattr programming.
- **Risks**:
  - Header itself warns against use by configuration-independent binaries; accidental inclusion harms portability.
  - Legacy XT2000/ISS macros may be irrelevant on target silicon but still accidentally reused.
  - Mismatch between linker script and these addresses/sizes can break boot or exception vectors.
- **Study notes**:
  - Treat this as platform-LSP contract, not universal Xtensa truth.
  - Verify actual runtime map/linker script alignment before trusting cached/bypass aliases.

## `tie-asm.h` — assembly save/restore macros for optional/TIE state
- **Purpose**: Assembly macro implementations for preserving/restoring non-core optional state and coprocessor (`AudioEngineLX`) state.
- **Important symbols/config**:
  - Selection bitmasks for save-area filtering: `XTHAL_SAS_*`.
  - NCP macros: `xchal_ncp_store/load` handling `threadptr`, `br`, `scompare1`.
  - CP1 macros: `xchal_cp1_store/load` for AudioEngineLX (`aed0..aed15`, `u0..u3`, and AE user regs like `ae_ovf_sar`, `ae_cbegin0`), with 192-byte area and 8-byte alignment behavior.
  - Empty macros for absent CPs (`cp0,2..7`) to keep call sites generic.
- **Dependencies**: Includes `xtensa/coreasm.h`; tightly coupled to `tie.h` save-area layout constants and core optional register availability.
- **Integration role**: Critical in context switch, interrupt nesting, and any lazy/eager coprocessor state handling path.
- **Risks**:
  - Offset/alignment mistakes corrupt thread state silently.
  - `select/alloc` misuse can skip required state under certain compiler/ABI paths.
  - Strongly architecture-specific instructions (`ae_*`, `rur/wur` AE regs) reduce portability.
- **Study notes**:
  - Validate save/restore symmetry with `tie.h` lists and total SA size.
  - Confirm which paths must include NCP vs CP1 state under your scheduler/ISR policy.

## `tie.h` — compile-time TIE/coproc metadata and save-area schema
- **Purpose**: Describes configured Xtensa coprocessors/TIE state in C-preprocessor form; defines save-area sizes and per-register schema.
- **Important symbols/config**:
  - Coprocessor topology: one CP (`CP1=AudioEngineLX`), mask `0x02`.
  - Save areas: `XCHAL_CP1_SA_SIZE=192`, `XCHAL_NCP_SA_SIZE=12`, total `208` bytes aligned to 8.
  - Register schema macros: `XCHAL_NCP_SA_LIST`, `XCHAL_CP1_SA_LIST` enumerate exact saved registers and widths.
  - Instruction length table: `XCHAL_BYTE0_FORMAT_LENGTHS` for decode support.
- **Dependencies**: Consumed by HAL/state-save framework and expected to match `tie-asm.h` macro behavior exactly.
- **Integration role**: Single source of truth for tool-generated state layout metadata used by context management and debug tooling.
- **Risks**:
  - Divergence from `tie-asm.h` implementation leads to ABI/state corruption.
  - CP save-area assumptions baked into OS/task structs can break across regenerated core configs.
- **Study notes**:
  - Use these macros to generate/verify offsets instead of hardcoding.
  - Good anchor for audits of task context structures and DSP coprocessor enable/disable flow.

