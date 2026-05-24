# Research: sources/virtualization-containers/qemu/target/hppa/mem_helper.c

Source group: `group-036706-5fba8356e641`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/hppa/Kconfig`
- **Purpose:** Declares the `HPPA` target config symbol for QEMU build/config plumbing.
- **Important symbols/config:** `config HPPA` is a bare `bool` with no prompt/dependencies here; other Kconfig layers likely select it.
- **Dependencies:** Indirectly consumed by Meson/build logic and `#ifdef`-gated target code.
- **Integration role:** Anchor switch enabling HPPA target compilation paths.
- **Risks:** Minimal here, but missing explicit deps/prompts means correctness depends on external Kconfig composition.
- **Study notes:** Track where `HPPA` is selected to understand when target code is reachable.

## `sources/virtualization-containers/qemu/target/hppa/cpu-param.h`
- **Purpose:** Defines HPPA target-wide address/page constants for TCG/MMU assumptions.
- **Important symbols/config:** `TARGET_VIRT_ADDR_SPACE_BITS` is `32` only for `CONFIG_USER_ONLY && TARGET_ABI32`, else `64`; `TARGET_PAGE_BITS=12`.
- **Dependencies:** Build-time macros from QEMU config; used by target memory/TB/TLB code.
- **Integration role:** Establishes ABI-sensitive VA width and 4K page size across target helpers/translator.
- **Risks:** Wrong ABI macro combination would skew address truncation/sign-extension behavior.
- **Study notes:** Correlate with `hppa_form_gva_mask` and PA1.x vs PA2.0 address handling in mem helpers.

## `sources/virtualization-containers/qemu/target/hppa/cpu-qom.h`
- **Purpose:** QOM type declarations for HPPA CPU base and model variants.
- **Important symbols/config:** `TYPE_HPPA_CPU`, type-name helpers, model types `pa-7300lc`, `pa-8500`, `pa-8700`, and `OBJECT_DECLARE_CPU_TYPE`.
- **Dependencies:** `hw/core/cpu.h`, QOM object/type system.
- **Integration role:** Provides canonical type names used by class init, model selection, and CLI CPU model resolution.
- **Risks:** Type-name drift would break `-cpu` lookup and class wiring.
- **Study notes:** Match these names with `hppa_cpu_type_infos` in `cpu.c`.

## `sources/virtualization-containers/qemu/target/hppa/cpu.c`
- **Purpose:** Core HPPA CPU class implementation: PC handling, TB state keys, realize/reset, TCG ops registration, model definitions.
- **Important symbols/config:** `hppa_cpu_set_pc/get_pc`, `hppa_get_tb_cpu_state`, `hppa_cpu_mmu_index`, `hppa_tcg_ops`, `hppa_sysemu_ops`, `hppa_cpu_type_infos`.
- **Dependencies:** TCG (`tcg.h`, `cpu-ops.h`), translation block APIs, timer subsystem, HPPA hardware helpers, QOM/class infra.
- **Integration role:** Central bridge between generic CPU execution and HPPA-specific translation/MMU/interrupt/reset behavior.
- **Risks:** TB flag composition is subtle (`priv`, PSW bits, SR sameness, SP hash); mistakes can cause stale TB reuse or wrong control-flow linking. User-vs-system conditionals split behavior significantly.
- **Study notes:** Verify invariants around IAOQ/IASQ folding into virtual PC and CS base optimization (`DIFFSPACE/DIFFPAGE`) since they drive TB chaining correctness.

## `sources/virtualization-containers/qemu/target/hppa/cpu.h`
- **Purpose:** Primary HPPA architectural state and interface header.
- **Important symbols/config:** MMU index macros, exception IDs, PSW bits, CR indices, FPSR field macros, `CPUHPPAState`, `HPPATLBEntry`, `HPPACPUDef/Class`, helper prototypes, TB flag constants.
- **Dependencies:** QEMU CPU core headers, memory subsystem, interval tree, registerfields utilities.
- **Integration role:** Defines contract shared across translator/helpers/gdb/migration/interrupt/memory subsystems.
- **Risks:** Dense bitfield semantics (PSW/FPSR/TLB rights) are high-risk for regressions; `end_reset_fields` boundary controls reset-clearing behavior.
- **Study notes:** Treat this as the HPPA semantic map; cross-check every helper against these macros before changing behavior.

## `sources/virtualization-containers/qemu/target/hppa/fpu_helper.c`
- **Purpose:** Implements HPPA floating-point helper ops and FPSR/exception bookkeeping on top of SoftFloat.
- **Important symbols/config:** `HELPER(loaded_fr0)`, `update_fr0_op`, `update_fr0_cmp`, many `f*`/`fcnv*` helpers, NaN/FTZ rounding setup in `fp_status`.
- **Dependencies:** `fpu/softfloat.h`, helper ABI, `hppa_dynamic_excp(EXCP_ASSIST)` path.
- **Integration role:** Backend for translator-emitted FPU operations; maintains architectural FR0 shadow + exception register behavior.
- **Risks:** File itself documents known TODO/uncertainty (reset timing, tininess mode, NaN propagation fidelity); these are potential ISA-accuracy gaps.
- **Study notes:** Prioritize validation against real PA-RISC behavior for exception/NaN corner cases and compare semantics.

## `sources/virtualization-containers/qemu/target/hppa/gdbstub.c`
- **Purpose:** Maps HPPA architectural registers to/from GDB remote protocol register file.
- **Important symbols/config:** `hppa_num_regs`, `hppa_reg_size`, `hppa_cpu_gdb_read_register`, `hppa_cpu_gdb_write_register`.
- **Dependencies:** gdbstub helper APIs, `cpu_hppa_get_psw/put_psw`, privilege-ID change hooks.
- **Integration role:** Debugger interoperability for both PA1.x (32-bit regs, 128 regs exposed) and PA2.0 (64-bit regs, 96 regs exposed).
- **Risks:** Register-number mapping is hand-coded and sparse; off-by-one or size mismatch can silently corrupt debug sessions.
- **Study notes:** Keep a mapping table when auditing translator/debug discrepancies; FR0 writes correctly trigger `cpu_hppa_loaded_fr0`.

## `sources/virtualization-containers/qemu/target/hppa/helper.c`
- **Purpose:** Core architectural helpers for PSW encoding/decoding, GVA mask updates, and CPU state dump formatting.
- **Important symbols/config:** `cpu_hppa_get_psw`, `cpu_hppa_put_psw`, `update_gva_offset_mask`, `hppa_cpu_dump_state`.
- **Dependencies:** CPU model checks (`hppa_is_pa20`), logging, HPPA hardware constants.
- **Integration role:** Canonical conversion between internal split-PSW representation and architectural PSW; used by migration, GDB, interrupt paths.
- **Risks:** PSW carry/borrow packing is nontrivial and architecture-mode dependent; bugs here propagate widely.
- **Study notes:** This is a key correctness choke-point; regression tests should cover PSW round-tripping and mode transitions.

## `sources/virtualization-containers/qemu/target/hppa/helper.h`
- **Purpose:** Declares translator-callable TCG helpers for HPPA target.
- **Important symbols/config:** `DEF_HELPER*` signatures for exceptions, memory/TLB ops, FPU ops, system/interrupt helpers.
- **Dependencies:** QEMU helper-generation machinery and `CONFIG_USER_ONLY` gating.
- **Integration role:** ABI contract between `translate.c` generated/helper calls and C implementations in helper source files.
- **Risks:** Signature/flag mismatch with implementations can cause runtime corruption; many call flags rely on precise side-effect annotations.
- **Study notes:** Audit helper flags (`TCG_CALL_NO_*`) when changing helper behavior for correctness/perf.

## `sources/virtualization-containers/qemu/target/hppa/insns.decode`
- **Purpose:** Decodetree specification for HPPA instruction decoding and argument extraction.
- **Important symbols/config:** Field assemblers (`%assemble_*`), argument sets (`&ldst`, `&rrr*`), format templates (`@...`), opcode mappings for system/MMU/ALU/branch/FPU/diag.
- **Dependencies:** QEMU `decodetree` generator and translator implementation expecting matching decode op names/args.
- **Integration role:** Source-of-truth opcode grammar feeding generated decoder included in build.
- **Risks:** Overlapping patterns and PA1.x/PA2.0 variant encodings are easy to break; decode precedence errors can mis-decode silently.
- **Study notes:** For behavioral bugs, first verify decode path/op variant selected before inspecting helper semantics.

## `sources/virtualization-containers/qemu/target/hppa/int_helper.c`
- **Purpose:** Interrupt and exception dispatch machinery, including external interrupt register MMIO behavior.
- **Important symbols/config:** `eval_interrupt`, `hppa_io_eir_ops`, `hppa_cpu_do_interrupt`, `hppa_cpu_exec_interrupt`, `HELPER(write_eirr)`.
- **Dependencies:** main loop/BQL, plugin callbacks, CPU logging, memory read for IIR reconstruction, hardware constants.
- **Integration role:** Implements PA-RISC interruption sequencing (IPSW/IIASQ/IIAOQ/shadow regs/vectoring) and NMI/EXT interrupt eligibility logic.
- **Risks:** Highly stateful; wrong PSW/Q/W handling or IIR fetch path can break trap recovery. Uses physical instruction reload fallback with caveats.
- **Study notes:** Cross-check with architecture interruption steps and verify TOC/NMI path separately from maskable interrupts.

## `sources/virtualization-containers/qemu/target/hppa/machine.c`
- **Purpose:** VM migration serialization/deserialization for HPPA CPU/env/TLB state.
- **Important symbols/config:** `vmstate_psw`, `vmstate_tlb_entry`, `tlb_pre_load/post_load`, `vmstate_env`, `vmstate_hppa_cpu`.
- **Dependencies:** migration VMState API, interval tree rebuild logic, PSW conversion helpers.
- **Integration role:** Ensures live migration/savevm restores architectural and derived TLB structures consistently.
- **Risks:** Bit packing (`access_id` width/comment mismatch hints subtlety), partial-TLB reconstruction heuristics, and version coupling can cause migration incompatibilities.
- **Study notes:** Validate load/store symmetry and post-load invariants (`tlb_root`, `tlb_unused`, `tlb_partial`) with migration tests.

## `sources/virtualization-containers/qemu/target/hppa/mem_helper.c`
- **Purpose:** HPPA MMU/TLB translation, fault generation, TLB management, and MMU-related helper instructions.
- **Important symbols/config:** `hppa_get_physical_address`, `hppa_cpu_tlb_fill_align`, `hppa_ptlbe`, `HELPER(itlba_pa11/itlbp_pa11/idtlbt_pa20/iitlbt_pa20/ptlb/ptlbe/lpa/diag_btlb/b_gate_priv)`.
- **Dependencies:** CPUTLB APIs, interval tree, async CPU work APIs, tracing/logging, CPU MMU index logic.
- **Integration role:** Core translation backend for fetch/load/store and architectural TLB ops across PA1.x/PA2.0 and absolute/translated modes.
- **Risks:** Complex permission/fault ordering (`AR`, protection ID, T/D/B bits, unalign) is error-prone; SMP TLB purge synchronization and BTLB special cases add concurrency risk.
- **Study notes:** This is the highest-value file for MMU bugs; keep a matrix of mode x access x fault to reason about expected exceptions.

## `sources/virtualization-containers/qemu/target/hppa/meson.build`
- **Purpose:** Build integration for HPPA target sources and generated decoder.
- **Important symbols/config:** `decodetree.process('insns.decode')`, `hppa_ss` (common), `hppa_system_ss` (system-only), `target_arch` and `target_system_arch` maps.
- **Dependencies:** Meson `source_set`, decodetree generator.
- **Integration role:** Controls compilation unit inclusion for user-mode vs system-mode HPPA builds.
- **Risks:** Missing file entries can produce link/runtime feature gaps; user/system split must mirror `#ifdef CONFIG_USER_ONLY` boundaries.
- **Study notes:** When adding helpers/features, update this file first to avoid hidden build omissions.

## `sources/virtualization-containers/qemu/target/hppa/op_helper.c`
- **Purpose:** Misc instruction helpers: exceptions, partial-width stores (`stby/stdby` variants), probe, interval timer read, and packed halfword arithmetic.
- **Important symbols/config:** `HELPER(excp)`, `hppa_dynamic_excp`, atomic masked-store helpers, `HELPER(probe)`, `HELPER(read_interval_timer)`, `HELPER(hadd/hsub/havg/hshladd/hshradd...)`.
- **Dependencies:** probe/memory access helpers, atomic ops, timer APIs, trace/logging, user/system page-protection split.
- **Integration role:** Implements operations awkward for direct TCG lowering, including atomicity-preserving misaligned store semantics.
- **Risks:** `atomic_store_mask64` uses 32-bit endian helpers in 64-bit path, which is suspicious and worth focused review/testing.
- **Study notes:** Validate parallel store helpers under MTTCG and endian-sensitive paths; they are correctness-critical for atomic semantics.

## `sources/virtualization-containers/qemu/target/hppa/sys_helper.c`
- **Purpose:** System-instruction helpers (timer comparator, halt/reset, PSW system-mask swap, return-from-interrupt, firmware debug console diag).
- **Important symbols/config:** `HELPER(write_interval_timer/halt/reset/swap_system_mask/rfi/rfi_r/diag_console_output)`.
- **Dependencies:** QEMU virtual clock/timers, runstate/system reset APIs, serial chardev frontend, logging.
- **Integration role:** Connects guest privileged instructions and firmware diag hooks to QEMU platform behavior.
- **Risks:** Timer comparator “mooshing” logic and RFI address reconstruction depend on precise PSW/GVA semantics; mistakes affect interrupt return stability.
- **Study notes:** Test RFI paths with wide/narrow mode and Q-bit shadow register behavior.

## `sources/virtualization-containers/qemu/target/hppa/trace-events`
- **Purpose:** Declares HPPA tracepoints for MMU/TLB/probe diagnostics.
- **Important symbols/config:** `hppa_tlb_*` and `hppa_tlb_probe` events (default `disable`).
- **Dependencies:** QEMU tracing backend codegen; callsites in `mem_helper.c` and `op_helper.c`.
- **Integration role:** Low-overhead observability hooks for debugging translation/TLB behavior.
- **Risks:** Disabled-by-default means issues can be opaque unless tracing is explicitly enabled.
- **Study notes:** Enable selected events during MMU fault triage to confirm path/fault ordering.

## `sources/virtualization-containers/qemu/target/hppa/trace.h`
- **Purpose:** Includes generated trace header for HPPA target.
- **Important symbols/config:** `#include "trace/trace-target_hppa.h"`.
- **Dependencies:** Build-generated trace headers from `trace-events`.
- **Integration role:** Compile-time bridge allowing source files to emit tracepoints.
- **Risks:** If trace generation or include paths break, instrumentation compile fails.
- **Study notes:** Pure glue file; no target logic, but required for trace macro availability.

