# Research: sources/virtualization-containers/qemu/target/sparc/cpu-feature.h.inc

Source group: `group-036770-30dd39b8fd25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/target/sparc/Kconfig`
- **Purpose:** Declares architecture config booleans `SPARC` and `SPARC64` for build-time selection.
- **Important symbols/config:** `config SPARC`, `config SPARC64` (both `bool`), used as feature gates elsewhere (`meson.build`, `#ifdef TARGET_SPARC64` paths).
- **Dependencies:** Kconfig plumbing in QEMU build system; no direct code logic.
- **Integration role:** Root toggle enabling target-specific source sets and conditional compilation paths.
- **Risks/study notes:** Minimal file, but mis-set booleans can silently select wrong ABI/target code split.

## FILE: `sources/virtualization-containers/qemu/target/sparc/asi.h`
- **Purpose:** Central constant table of SPARC ASI (Address Space Identifier) values across sun4c/sun4m/sun4u/sun4v/LEON variants.
- **Important symbols/config:** Large `#define` set (`ASI_*`, `ASI_M_*`, `ASI_LEON_*`) including overlapping numeric encodings for different CPU families.
- **Dependencies:** Consumed heavily by ASI load/store logic (`ldst_helper.c`) and decode/privilege behavior.
- **Integration role:** Semantic map from instruction ASI field to memory/MMU/cache/control-space behavior.
- **Risks/study notes:** Same numeric ASI can mean different things by CPU generation; correctness depends on feature/mode checks around use sites.

## FILE: `sources/virtualization-containers/qemu/target/sparc/cpu-feature.h.inc`
- **Purpose:** Single source list of CPU feature bits, expanded via macro re-inclusion in `cpu.h`.
- **Important symbols/config:** `FEATURE(...)` entries like `FLOAT128`, `MUL`, `DIV`, `HYPV`, `CMT`, `VIS*`, `TA0_SHUTDOWN`.
- **Dependencies:** Included twice in `cpu.h` to generate bit indices and bit masks.
- **Integration role:** Keeps feature-bit enum ordering and masks synchronized; reused by CPU model defaults and property registration.
- **Risks/study notes:** Order-sensitive include pattern; inserting/reordering features changes ABI-like bit positions internally.

## FILE: `sources/virtualization-containers/qemu/target/sparc/cpu-param.h`
- **Purpose:** Defines target virtual memory geometry constants.
- **Important symbols/config:** `TARGET_PAGE_BITS` (8K for sparc64, 4K for sparc32), `TARGET_VIRT_ADDR_SPACE_BITS` (32 or 44 by ABI/arch).
- **Dependencies:** `TARGET_SPARC64`, `TARGET_ABI32` preprocessor selection.
- **Integration role:** Affects TLB/page assumptions in translated code and memory subsystem for this target.
- **Risks/study notes:** ABI32-on-sparc64 has distinct VA width; bugs can appear if code assumes one width globally.

## FILE: `sources/virtualization-containers/qemu/target/sparc/cpu-qom.h`
- **Purpose:** QOM type declarations/macros for SPARC CPU objects.
- **Important symbols/config:** `TYPE_SPARC_CPU`, `OBJECT_DECLARE_CPU_TYPE`, `SPARC_CPU_TYPE_NAME(model)`.
- **Dependencies:** QEMU object model (`hw/core/cpu.h`).
- **Integration role:** Bridges model names and runtime object classes; used by registration and `-cpu` resolution in `cpu.c`.
- **Risks/study notes:** Type naming normalization is important (spaces/legacy aliases handled elsewhere).

## FILE: `sources/virtualization-containers/qemu/target/sparc/cpu.c`
- **Purpose:** Core SPARC CPU class implementation: reset, realize, model table, feature parsing, TB state, interrupt execution hook, debug dump, type registration.
- **Important symbols/config:**
  - `sparc_defs[]`: CPU model catalog (32/64-bit families, MMU versions, features).
  - `sparc_cpu_reset_hold`, `sparc_cpu_realizefn`, `sparc_cpu_class_init`.
  - Feature property plumbing: `feature_name[]`, `sparc_cpu_properties[]`, `sparc_cpu_parse_features`.
  - TCG ops: `sparc_tcg_ops` with memory-order choice fixed to TSO-like barriers.
- **Dependencies:** `cpu.h`, QOM/qdev/property framework, TCG interfaces, softfloat setup, gdb registration, translation hooks.
- **Integration role:** Central glue between architectural state (`CPUSPARCState`), user-facing CPU models, accelerator execution loop, and migration/debug tooling.
- **Risks/study notes:**
  - `cpu_globals_initialized` makes feature parsing effectively one-time/global; can surprise multi-CPU config scenarios.
  - Reset path differs substantially by `TARGET_SPARC64` and `CONFIG_USER_ONLY`.
  - CPU model naming has compatibility remaps (`IV+`, `IIIi+`).

## FILE: `sources/virtualization-containers/qemu/target/sparc/cpu.h`
- **Purpose:** Primary architecture header: trap codes, PSR/FSR/MMU bitfields, feature enums/masks, CPU state struct, helper prototypes, MMU mode indices.
- **Important symbols/config:**
  - `CPUSPARCState` definition and reset-preserved boundary marker `end_reset_fields`.
  - Trap constants (`TT_*`) differ by 32/64-bit.
  - Feature machinery from `cpu-feature.h.inc`, `CPU_DEFAULT_FEATURES`.
  - TB flags (`TB_FLAG_*`) and inline mode checks (`cpu_supervisor_mode`, `cpu_interrupts_enabled`, etc.).
- **Dependencies:** Core QEMU types, timer structures, helper modules (`mmu_helper`, `win_helper`, `translate`, etc.).
- **Integration role:** Contract shared across decode, translation, helpers, migration, debug, interrupt, and MMU paths.
- **Risks/study notes:**
  - Large conditional compilation surface (`TARGET_SPARC64`, `CONFIG_USER_ONLY`, `TARGET_ABI32`).
  - Many packed architectural invariants; changes can break migration, gdb, or TB flag coherence.

## FILE: `sources/virtualization-containers/qemu/target/sparc/fop_helper.c`
- **Purpose:** Implements floating-point helper ops and FSR/exception semantics.
- **Important symbols/config:**
  - Arithmetic/conversion helpers (`helper_fadd*`, `helper_fmul*`, `helper_f*to*`).
  - `check_ieee_exceptions`: maps softfloat flags to SPARC FSR bits and traps `TT_FP_EXCP`.
  - `cpu_get_fsr` / `cpu_put_fsr` split/join SPARC FSR representation.
  - Special compare helpers (`flcmp*`) that intentionally avoid exception side effects.
- **Dependencies:** Softfloat API, `cpu_raise_exception_ra`, FSR bit macros from `cpu.h`.
- **Integration role:** Runtime backend for translated FP instructions and FSR state visibility (including gdb/migration interactions through getter/setter).
- **Risks/study notes:** Exception masking/trapping behavior is subtle; FSR split fields must stay consistent with migration/gdb encoding logic.

## FILE: `sources/virtualization-containers/qemu/target/sparc/gdbstub.c`
- **Purpose:** SPARC gdb register read/write handlers and coprocessor register set registration.
- **Important symbols/config:**
  - `sparc_cpu_gdb_read_register` / `sparc_cpu_gdb_write_register` for integer/window regs.
  - FPU/CP0 paths differ for sparc32 vs sparc64 (`sparc*-fpu.xml`, `sparc*-cp0.xml`).
  - 64-bit exposes extra f-register mappings (`f32..f62` packed form).
- **Dependencies:** GDB stub core, helper accessors (`cpu_get_psr`, `cpu_put_fsr`, `cpu_get_ccr`, etc.).
- **Integration role:** Debugger ABI layer mapping QEMU internal state to remote protocol register layout.
- **Risks/study notes:** Register numbering/width mismatches are easy regression points; ABI32 vs sparc64 handling must stay aligned with XML descriptions.

## FILE: `sources/virtualization-containers/qemu/target/sparc/helper.c`
- **Purpose:** Misc runtime helpers: raising exceptions, tick helpers, divide/tag-overflow arithmetic, sparc32 power-down/ASR17.
- **Important symbols/config:**
  - `cpu_raise_exception_ra`, `helper_raise_exception`, `helper_debug`.
  - Division helpers return combined result/overflow signaling conventions.
  - `helper_taddcctv` / `helper_tsubcctv` implement tagged overflow trap semantics.
- **Dependencies:** CPU loop exit APIs, timer APIs, trap constants.
- **Integration role:** Shared helper backend called from translated instruction sequences.
- **Risks/study notes:** Several helpers intentionally encode architecture-specific overflow/trap behavior; host arithmetic corner cases are explicitly guarded.

## FILE: `sources/virtualization-containers/qemu/target/sparc/helper.h`
- **Purpose:** TCG helper declaration table for SPARC target.
- **Important symbols/config:** `DEF_HELPER*` declarations for integer/control/ASI/FPU/VIS operations; call flags (`TCG_CALL_NO_WG`, `..._SE`) encode side-effect and clobber behavior.
- **Dependencies:** Matched against helper function implementations across helper files.
- **Integration role:** Interface contract used by translator-generated TCG calls.
- **Risks/study notes:** Signature or flag mismatches can cause silent miscompilation/runtime corruption; this file is highly coupling-sensitive.

## FILE: `sources/virtualization-containers/qemu/target/sparc/insns.decode`
- **Purpose:** Decodetree specification for SPARC instruction decode patterns (opcodes, fields, aliases, version-conditional behavior notes).
- **Important symbols/config:**
  - Pattern groups for major opcodes `00/01/10/11`.
  - Reusable field templates (`@r_r_ri`, `%dfp_*`, `%qfp_*`) and decode variants for v7/v8/v9 semantics.
  - Explicit NCP and NOP/reserved fallbacks for unsupported/legacy encodings.
- **Dependencies:** Processed by `decodetree.process` in `meson.build` to generate decoder C.
- **Integration role:** Front-door instruction classification feeding translator/helper dispatch.
- **Risks/study notes:** Dense encoding overlap with architecture-version nuances; ordering and fallback branches are correctness-critical.

## FILE: `sources/virtualization-containers/qemu/target/sparc/int32_helper.c`
- **Purpose:** sparc32 interrupt checking and trap entry implementation.
- **Important symbols/config:**
  - `cpu_check_irqs`: resolves pending PIL bitmap to `interrupt_index`, drives `CPU_INTERRUPT_HARD`.
  - `sparc_cpu_do_interrupt`: trap sequencing, PSR/window/tbr update, FPU queue handling (`fsr_qne`), plugin callbacks.
  - exception name table for logging.
- **Dependencies:** CPU logging, tracing, code fetch for queued FP fault instruction, runstate shutdown path for `TA0_SHUTDOWN`.
- **Integration role:** System-mode trap/IRQ state machine for sparc32 execution.
- **Risks/study notes:** Trap-disabled error-state logic is strict; FP exception queue emulation is intentionally approximate but architecture-aware.

## FILE: `sources/virtualization-containers/qemu/target/sparc/int64_helper.c`
- **Purpose:** sparc64 interrupt prioritization, trap-level stack handling, and softint manipulation.
- **Important symbols/config:**
  - `cpu_check_irqs`: combines external + soft interrupts, PIL masking, TT_IVEC priority handling.
  - `sparc_cpu_do_interrupt`: increments `tl`, saves trap state, chooses pstate/hpstate transitions, computes trap PC from `tbr/htba`.
  - `helper_set/clear/write_softint` with immediate IRQ re-evaluation.
- **Dependencies:** trap state helpers (`cpu_tsptr`, `sparc64_tstate`), tracing/plugins, BQL for IRQ checks.
- **Integration role:** Core privileged exception flow for Ultrasparc/sun4v class CPUs.
- **Risks/study notes:** Hypervisor vs supervisor transition rules are complex; `MAXTL` and RED-state behavior are critical safety boundaries.

## FILE: `sources/virtualization-containers/qemu/target/sparc/ldst_helper.c`
- **Purpose:** Load/store and ASI helper implementation, including MMU control-space accesses, TLB operations, alignment/privilege checks, and MMU fault raising.
- **Important symbols/config:**
  - MMU fault path: `sparc_raise_mmu_fault` (32/64 variants).
  - ASI access entry points: `helper_ld_asi`, `helper_st_asi` with separate 32/64 and user/system branches.
  - sparc64 TLB helpers: `replace_tlb_entry`, `demap_tlb`, `replace_tlb_1bit_lru`, `sun4v_tte_to_sun4u`.
  - LEON cache-control emulation and SuperSPARC MXCC/MMU register handling in sparc32 system mode.
- **Dependencies:** memory API (`address_space_*`), TLB flush APIs, MMU index logic, ASI constants, helper-proto/cputlb infrastructure.
- **Integration role:** Executes architecturally special memory semantics not expressible as normal memory ops in translated code.
- **Risks/study notes:**
  - Very high complexity from CPU-generation-specific ASI behaviors and privilege modes.
  - Many unimplemented/logged control-space addresses; behavior may be intentionally partial for niche hardware features.
  - Endianness, no-fault ASIs, and context/translation interaction are key test hotspots.

## FILE: `sources/virtualization-containers/qemu/target/sparc/machine.c`
- **Purpose:** Migration VMState serialization/deserialization for SPARC CPU state.
- **Important symbols/config:**
  - Custom state codecs for PSR/FSR/XCC (`vmstate_psr`, `vmstate_fsr`, `vmstate_xcc`).
  - `vmstate_sparc_cpu` with version split (`8` for sparc32, `10` for sparc64).
  - sparc64 nested structures for timers, trap state, TLB entries.
- **Dependencies:** migration framework (`VMSTATE_*` macros), CPU helpers (`cpu_put_psr_raw`, `cpu_put_fsr`, `cpu_get_ccr`).
- **Integration role:** Snapshot/live-migration compatibility surface for target CPU runtime state.
- **Risks/study notes:** Field ordering/version stability is migration-critical; cross-version compatibility constraints are explicit and asymmetric (32-bit preserves older compatibility).

## FILE: `sources/virtualization-containers/qemu/target/sparc/meson.build`
- **Purpose:** Build graph for SPARC target sources and decoder generation.
- **Important symbols/config:**
  - `decodetree.process('insns.decode')` generates decode source.
  - `sparc_ss` common sources + conditional inclusion of `int32_helper.c`/`int64_helper.c`/`vis_helper.c`.
  - `sparc_system_ss` system-mode-only sources (`machine.c`, `mmu_helper.c`, `monitor.c`).
- **Dependencies:** Meson source-set mechanism and target condition variables (`TARGET_SPARC`, `TARGET_SPARC64`).
- **Integration role:** Controls compilation composition and target/system splits for SPARC emulation.
- **Risks/study notes:** Misplaced conditional source can break one of user/system or 32/64 build variants without affecting others.

