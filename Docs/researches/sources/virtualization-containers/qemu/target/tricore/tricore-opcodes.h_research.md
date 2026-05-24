# Research: sources/virtualization-containers/qemu/target/tricore/tricore-opcodes.h

Source group: `group-036772-22b80a40a96c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/tricore/Kconfig`
- **Purpose:** Declares `TRICORE` as a build-time target option.
- **Key symbols/config:** `config TRICORE` is `bool` only; no prompt/deps shown here (likely selected elsewhere).
- **Integration role:** Minimal hook for target enablement in QEMU’s Kconfig graph.
- **Risks:** Sparse definition means feature gating behavior is controlled outside this file; easy to miss when tracing enable paths.
- **Study note:** Follow references in top-level target Kconfig/meson to see how `TRICORE` is selected.

## `sources/virtualization-containers/qemu/target/tricore/cpu-param.h`
- **Purpose:** Target-wide architectural constants.
- **Key symbols/config:** `TARGET_PAGE_BITS=14` (16 KiB pages), `TARGET_VIRT_ADDR_SPACE_BITS=32`.
- **Dependencies:** Consumed by QEMU memory/TLB macros and target page helpers.
- **Integration role:** Defines memory model assumptions used by MMU/TLB and translation.
- **Risks:** Any mismatch with real TriCore MMU/page behavior can break emulation correctness.

## `sources/virtualization-containers/qemu/target/tricore/cpu-qom.h`
- **Purpose:** QOM type declarations for TriCore CPU objects.
- **Key symbols/config:** `TYPE_TRICORE_CPU`, `OBJECT_DECLARE_CPU_TYPE(...)`, type-name suffix macros.
- **Dependencies:** `hw/core/cpu.h` and QOM object model.
- **Integration role:** Base type identity used by CPU realization, model lookup, and class registration.
- **Risks:** Model name/type-name mismatch breaks `-cpu <model>` resolution.

## `sources/virtualization-containers/qemu/target/tricore/cpu.c`
- **Purpose:** CPU class wiring, model init, TB state hooks, realize/reset flow.
- **Key symbols/config:** feature implication chain (`1.6.2 -> 1.6.1 -> 1.6 -> 1.3.1 -> 1.3`), models `tc1796/tc1797/tc27x/tc37x`, `TCGCPUOps`, `SysemuCPUOps`.
- **Dependencies:** `cpu.h`, TCG CPU ops, translation block APIs, QOM class machinery.
- **Integration role:** Connects decoder/translator/runtime helpers to generic QEMU CPU execution.
- **Risks:** `cpu_exec_interrupt` always false and `has_work` always true implies incomplete interrupt-idle semantics; MMU index fixed to 0.
- **Study note:** Start here to map lifecycle callbacks (`realize`, `reset`, TB sync/restore, gdb hooks).

## `sources/virtualization-containers/qemu/target/tricore/cpu.h`
- **Purpose:** Core architectural state and target-wide CPU declarations.
- **Key symbols/config:** `CPUTriCoreState` (GPRs, PSW caches, CSFRs via `csfr.h.inc`, FP status, feature bits), trap/TIN enums, PSW/ICR/PCXI field macros, helper prototypes.
- **Dependencies:** registerfields macros, `tricore-defs.h`, float state, generated CSFR list.
- **Integration role:** Central contract shared by translator, helpers, gdb stub, and CPU class.
- **Risks:** PSW split-cache design (`PSW_USB_*`) requires strict use of `psw_read/psw_write`; direct `PSW` edits can desync flags.
- **Study note:** This is the authoritative map of architected state and feature/version branching.

## `sources/virtualization-containers/qemu/target/tricore/csfr.h.inc`
- **Purpose:** Data table of CSFR registers with address, access class (A/R/E), and introducing feature.
- **Key symbols/config:** macro rows like `A/R/E(offset, reg, feature)` spanning core, MMU, protection, debug, perf regs.
- **Dependencies:** included multiple times with different `A/R/E` macro definitions.
- **Integration role:** Single-source registry for declaring state fields and (elsewhere) MFCR/MTCR access logic.
- **Risks:** Inconsistent feature tagging here can silently expose/deny registers for specific CPU versions.
- **Study note:** Treat as schema; search where `csfr.h.inc` is re-included to see code generation patterns.

## `sources/virtualization-containers/qemu/target/tricore/fpu_helper.c`
- **Purpose:** Floating-point helper implementations and TriCore-specific FP exception/NaN behavior.
- **Key symbols/config:** custom NaN codes (`ADD_NAN`, `MUL_NAN`, etc.), `f_update_psw_flags`, `helper_f*` ops, `helper_qseed`, half<->single conversions, `helper_updfl`.
- **Dependencies:** softfloat API, `cpu.h` PSW/FPU flag cache layout.
- **Integration role:** Implements semantic edge cases translator can’t express directly in pure TCG ops.
- **Risks:** Correctness is sensitive to exact NaN payload/flag rules and flush-to-zero toggling; regressions likely in corner-case IEEE behavior.
- **Study note:** Compare helpers against TriCore ISA FP exception tables before refactors.

## `sources/virtualization-containers/qemu/target/tricore/gdbstub.c`
- **Purpose:** GDB register read/write mapping for TriCore.
- **Key symbols/config:** 44 core regs (`gdb_num_core_regs=44` set in `cpu.c`), reg-number map for CSFR subset.
- **Dependencies:** `gdbstub/helpers.h`, `psw_read/psw_write`, `cpu_env`.
- **Integration role:** Enables debugger visibility/control over architectural state.
- **Risks:** PMU/DMU currently hardcoded to 0 on read; writes ignored for unknown regs, so debugger behavior may be partial.
- **Study note:** Keep reg numbering synchronized with external GDB target descriptions.

## `sources/virtualization-containers/qemu/target/tricore/helper.c`
- **Purpose:** Non-opcode generic helpers: MMU translation skeleton, TLB fill, PSW/FPU mode sync, bitfield getters/setters.
- **Key symbols/config:** `get_physical_address` (currently identity-map), `tricore_cpu_tlb_fill`, `fpu_set_state`, `psw_read/psw_write`, field getter/setter macros.
- **Dependencies:** TLB APIs, softfloat control APIs, registerfields macros.
- **Integration role:** Runtime glue between CPU state and memory/FP subsystems.
- **Risks:** MMU exceptions are TODO/no-op and mapping is permissive RWX identity; system emulation security/correctness is incomplete.
- **Study note:** Any MMU work should start by replacing `get_physical_address` and `raise_mmu_exception`.

## `sources/virtualization-containers/qemu/target/tricore/helper.h`
- **Purpose:** TCG helper prototype registry.
- **Key symbols/config:** extensive `DEF_HELPER_*` list for arithmetic, FP, divide/multiply, CRC, CSA/context, PSW, exceptions.
- **Dependencies:** consumed by TCG codegen/translator and helper implementations (`op_helper.c`, `fpu_helper.c`).
- **Integration role:** ABI contract between translated code and C helper functions.
- **Risks:** Signature drift vs implementations causes hard-to-debug runtime corruption.
- **Study note:** Use this as index when tracing an instruction from decode to execution helper.

## `sources/virtualization-containers/qemu/target/tricore/meson.build`
- **Purpose:** Build graph for TriCore target sources.
- **Key symbols/config:** `tricore_ss` includes `cpu.c`, `fpu_helper.c`, `helper.c`, `op_helper.c`, `translate.c`; links `zlib`; `gdbstub.c` in both user/system source sets.
- **Dependencies:** Meson source sets and QEMU per-target arch maps.
- **Integration role:** Controls which files compile for system and user binaries.
- **Risks:** `cpu.h` rejects `CONFIG_USER_ONLY`, yet `tricore_user_ss` exists; potential config asymmetry worth validating in current QEMU tree.
- **Study note:** Check final target enable path to confirm user-mode build behavior.

## `sources/virtualization-containers/qemu/target/tricore/op_helper.c`
- **Purpose:** Large body of instruction semantic helpers: saturating arithmetic, vector-like byte/halfword ops, divide pipelines, CRC/shuffle, traps, and CSA context operations.
- **Key symbols/config:** trap raiser `raise_exception_sync_internal`, PSW flag mutation patterns (`PSW_USB_*`), CSA save/restore (`helper_call/ret/bisr/rfe/...`), many `helper_*` opcode backends.
- **Dependencies:** `cpu.h`, memory load/store helpers, plugin exception callback, zlib CRC.
- **Integration role:** Core execution semantics backend invoked from translated code for complex/side-effect-heavy instructions.
- **Risks:** Very high complexity and many ISA corner-case branches; subtle bugs likely around overflow, trap sequencing, CSA pointer updates, and PSW/ICR synchronization.
- **Study note:** For changes, isolate by instruction family and add differential tests against known TriCore behavior.

## `sources/virtualization-containers/qemu/target/tricore/tricore-defs.h`
- **Purpose:** Misc target constants.
- **Key symbols/config:** `TRICORE_TLB_MAX 128`.
- **Dependencies:** referenced by MMU/TLB-related code paths.
- **Integration role:** Capacity limit knob for TriCore TLB structures.
- **Risks:** If unused or inconsistent with runtime structures, constant can become stale documentation.

## `sources/virtualization-containers/qemu/target/tricore/tricore-opcodes.h`
- **Purpose:** Decode-time opcode/mask definitions and instruction enum catalogs for TriCore ISA.
- **Key symbols/config:** bit-extraction macros (`MASK_BITS_SHIFT`, `_SEXT`), per-format field masks, huge opcode enum taxonomy (16/32-bit formats, OPCM/OPC1/OPC2, version-tagged ops).
- **Dependencies:** translator/decoder (`translate.c`) and generic bitfield helpers.
- **Integration role:** Primary declarative map from instruction encoding bits to semantic dispatch.
- **Risks:** Dense manual tables are error-prone; duplicated names/version-conditional opcodes can cause decode collisions if not carefully gated.
- **Study note:** Best read alongside decode switch tables in `translate.c` to see which enums are actually consumed.

