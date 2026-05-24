# Research: sources/virtualization-containers/qemu/target/riscv/sbi_ecall_interface.h

Source group: `group-036755-37bf6d7845eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/riscv/op_helper.c`
- **Purpose:** Runtime helper layer for translated RISC-V instructions: exception raising, CSR access, privilege-return instructions (`sret/mret/mnret`), cache-block ops (Zicbo*), TLB/hypervisor helpers, WFI/WRS behavior, and selected extension-specific traps.
- **Important symbols/config:**
  - `riscv_raise_exception()` is the central trap exit path (`exception_index` + `cpu_loop_exit_restore`).
  - CSR helpers (`helper_csrr/csrw/csrrw`, including i128 variants) wrap `riscv_csrr*` and convert returned error codes into architectural exceptions.
  - Zicbo permission gates: `check_zicbo_envcfg()`, `check_zicbom_access()`.
  - Privilege return state machines: `helper_sret`, `helper_mret`, `helper_mnret` update `mstatus/hstatus/mnstatus`, virtualization mode, CFI fields, and optional CTR logging.
  - `#ifndef CONFIG_USER_ONLY` encloses privileged/system-only behaviors.
- **Dependencies:** `cpu.h`, `internals.h`, TLB/probe APIs (`probe_write`, `probe_access_flags`, `cpu_st*`), tracing (`trace_riscv_exception`), PMP/MMU interaction via lower layers.
- **Integration role:** Called by TCG-generated code (`gen_helper_*`) to perform architectural side effects that are too complex/privileged for inline TCG ops.
- **Risks/edge cases:**
  - Explicit TODO notes `helper_hyp_hlvx_*` PMP semantics are incomplete (exec permission checked, required read+exec combined behavior not fully modeled).
  - Many conditionals on `priv`, `virt_enabled`, and extension bits; regressions likely if state bit handling changes.
  - CMO behavior on I/O pages writes byte-by-byte fallback; correctness depends on memory region handling.
- **Study notes:** Build tests around trap type selection (`ILLEGAL_INST` vs `VIRT_INSTRUCTION_FAULT`) and around mode transitions (`SPV/MPV`, CFI `*PELP`, double-trap bits).

## `sources/virtualization-containers/qemu/target/riscv/pmp.c`
- **Purpose:** Full PMP/Smepmp implementation: CSR read/write handling, region decode (OFF/TOR/NA4/NAPOT), privilege checks, mseccfg behavior, and TLB interaction.
- **Important symbols/config:**
  - Config/address mutators: `pmpcfg_csr_write/read`, `pmpaddr_csr_write/read`, `mseccfg_csr_write/read`.
  - Rule materialization: `pmp_update_rule_addr()`, `pmp_update_rule_nums()`, `pmp_decode_napot()`.
  - Access decision path: `pmp_hart_has_privs()` + `pmp_hart_has_privs_default()`.
  - Smepmp logic: `pmp_get_smepmp_operation()`, `pmp_is_invalid_smepmp_cfg()`, MML/MMWP/RLB handling.
  - TLB shaping: `pmp_get_tlb_size()` returns `1` for partial-page coverage to avoid unsafe caching.
- **Dependencies:** CPU config/state (`riscv_cpu_cfg`, `env->pmp_state`), page/TLB headers, QEMU logging/tracing.
- **Integration role:** Authoritative PMP policy backend used by memory translation/fault paths and CSR emulation.
- **Risks/edge cases:**
  - Priority/partial-overlap semantics are subtle; partial in-range access hard-fails.
  - `size==0` path assumes unknown access spans to page end (or max space without MMU), affecting permission outcomes.
  - MT field from `Smpmpmt` is stored but intentionally non-functional in access checks.
- **Study notes:** Validate lock + TOR-next-entry behavior, granularity masking rules, and sticky `mseccfg` transitions with TLB flush expectations.

## `sources/virtualization-containers/qemu/target/riscv/pmp.h`
- **Purpose:** PMP public interface and shared type/macro definitions.
- **Important symbols/config:** `pmp_priv_t`, `pmp_am_t`, `mseccfg_field_t`, `pmp_entry_t/pmp_addr_t/pmp_table_t`, plus API surface (`pmp_hart_has_privs`, CSR handlers, `pmp_get_tlb_size`).
- **Dependencies:** `cpu.h`, target integer types.
- **Integration role:** Contract used by CSR logic, MMU/TLB checks, and platform code manipulating PMP state.
- **Risks:** Bitfield enums/macros must remain aligned with spec and with `pmp.c` decoding logic.
- **Study notes:** Trace macros `MSECCFG_*_ISSET` usages across target code to understand policy branches.

## `sources/virtualization-containers/qemu/target/riscv/pmu.c`
- **Purpose:** RISC-V PMU support: event↔counter mapping, increment paths, overflow interrupt handling, timer scheduling, fixed-counter privilege accounting, and DT exposure.
- **Important symbols/config:**
  - DT export: `riscv_pmu_generate_fdt_node()` creates OpenSBI-style `riscv,event-to-mhpmcounters`.
  - Counter enable/valid checks: `riscv_pmu_counter_valid/enabled`.
  - Event updates: `riscv_pmu_incr_ctr()`, `riscv_pmu_update_event_map()`.
  - Overflow/timer path: `riscv_pmu_setup_timer()`, `riscv_pmu_timer_cb()`, `pmu_timer_trigger_irq()`.
  - Mode-aware fixed counters: `riscv_pmu_update_fixed_ctrs()` with cycle/icount snapshots per priv/virt mode.
- **Dependencies:** GLib hash table, `exec/icount.h`, virtual timer APIs, CPU interrupt update (`riscv_cpu_update_mip`), FDT writer.
- **Integration role:** Feeds architectural PMU CSRs and local counter overflow interrupt (`LCOFIP`), including cycle/instret virtualization-sensitive accounting.
- **Risks/edge cases:**
  - Supported event set is intentionally small; unsupported/raw events return errors.
  - Overflow scheduling constrained by `int64_t` timers; leftover logic is nontrivial.
  - Inhibit bits and privilege filters can make “counter value vs timer expectation” diverge.
- **Study notes:** Test RV32 high-half reads and overflow OF-bit behavior with/without `ext_sscofpmf`.

## `sources/virtualization-containers/qemu/target/riscv/pmu.h`
- **Purpose:** PMU API declarations for init, mapping, counting, timer, fixed-counter updates, and CSR reads.
- **Important symbols/config:** `riscv_pmu_incr_ctr`, `riscv_pmu_update_event_map`, `riscv_pmu_setup_timer`, `riscv_pmu_read_ctr`.
- **Dependencies:** CPU state types, QAPI error type.
- **Integration role:** Boundary between PMU core and CSR/CPU execution code.
- **Risks:** Interface assumes callers enforce CSR privilege/encoding rules elsewhere.

## `sources/virtualization-containers/qemu/target/riscv/riscv-qmp-cmds.c`
- **Purpose:** QMP-facing CPU model discovery/expansion for RISC-V.
- **Important symbols/config:**
  - `qmp_query_cpu_definitions()` lists static/dynamic CPU types.
  - `qmp_query_cpu_model_expansion(...FULL...)` instantiates a CPU object, validates props, finalizes features, and exports resolved property dictionary.
  - Property collectors include extension arrays (`riscv_cpu_extensions`, experimental/vendor), named features, profiles, plus boolean options (`mmu`, `pmp`).
- **Dependencies:** QAPI visitors, QOM object/property APIs, accelerator checks (`kvm_enabled/tcg`), CPU feature finalization.
- **Integration role:** Management plane introspection/config validation path, not execution fast path.
- **Risks/edge cases:**
  - Only `CPU_MODEL_EXPANSION_TYPE_FULL` supported.
  - Invalid user props fail via visitor/object property set.
  - Availability depends on accelerator compatibility checks.
- **Study notes:** Useful entry point for understanding externally visible CPU feature names and defaults.

## `sources/virtualization-containers/qemu/target/riscv/sbi_ecall_interface.h`
- **Purpose:** Constant definitions for SBI return codes, extension IDs, function IDs, HSM states, and version masks.
- **Important symbols/config:** `SBI_EXT_*`, `SBI_EXT_*_*` function IDs, `SBI_ERR_*`, `SBI_HSM_HART_STATUS_*`.
- **Dependencies:** None beyond preprocessor usage.
- **Integration role:** Shared numeric ABI contract for SBI ecall dispatch/handling code.
- **Risks:** Spec evolution can stale constants; this header itself contains no runtime validation.
- **Study notes:** Acts as a canonical map when tracing SBI call decode paths.

## `sources/virtualization-containers/qemu/target/riscv/th_csr.c`
- **Purpose:** Registers T-Head vendor-specific CSR(s), currently `th.sxstatus`.
- **Important symbols/config:**
  - CSR number `0x5c0` (`CSR_TH_SXSTATUS`).
  - Insertion gate `test_thead_mvendorid()` ensures CSR exists only for matching vendor ID.
  - Privilege gate `smode()` requires S-mode extension (`RVS`).
  - Read handler returns `UCME|THEADISAEE`; `MAEE` intentionally not implemented.
- **Dependencies:** CPU config/vendor ID (`cpu_vendorid.h`), CSR registration framework (`RISCVCSR` list).
- **Integration role:** Vendor extension hook into generic CSR decode/access pipeline.
- **Risks:** Partial emulation of sxstatus bits may affect guest software expecting full T-Head semantics.
- **Study notes:** Check where `th_csr_list` is merged into global CSR tables.

## `sources/virtualization-containers/qemu/target/riscv/time_helper.c`
- **Purpose:** Sstc-related S/VS timer compare handling and timer object lifecycle.
- **Important symbols/config:**
  - Callbacks: `riscv_stimer_cb` sets `MIP_STIP`; `riscv_vstimer_cb` sets virtual timer pending (`vstime_irq` + mip update).
  - Core scheduler: `riscv_timer_write_timecmp()` validates extension/`STCE` gating, handles immediate-fire when compare is in past, clears pending bits, computes ns deadlines, and arms/deletes timer.
  - `riscv_timer_stce_changed()` toggles timer behavior when `menvcfg/henvcfg.STCE` changes.
  - `riscv_timer_init()` allocates per-CPU S and VS timers.
- **Dependencies:** QEMU timer subsystem, ACLINT timebase (`RISCVAclintMTimerState`), `rdtime_fn` callback wiring.
- **Integration role:** Bridges architectural `stimecmp/vstimecmp` semantics to QEMU virtual clock events.
- **Risks/edge cases:**
  - Careful overflow handling needed for tick→ns conversion and `INT64_MAX` timer limits.
  - `timecmp == UINT64_MAX` special-case suppresses restart by design (level-trigger behavior).
  - Behavior depends on extension and config bits (`ext_sstc`, `RVH`, `STCE`).
- **Study notes:** Verify interrupt level semantics during wraparound and `htimedelta` offset paths.

## `sources/virtualization-containers/qemu/target/riscv/time_helper.h`
- **Purpose:** Public timer-helper API declarations.
- **Important symbols/config:** `riscv_timer_write_timecmp`, `riscv_timer_stce_changed`, `riscv_timer_init`.
- **Dependencies:** CPU and QEMU timer types.
- **Integration role:** Interface consumed by CSR/time management code.
- **Risks:** Minimal; correctness lives in implementation and caller sequencing.

## `sources/virtualization-containers/qemu/target/riscv/trace-events`
- **Purpose:** Declares tracepoints for RISC-V trap/exception and PMP/mseccfg CSR accesses.
- **Important symbols/config:** `riscv_trap`, `riscv_exception`, `pmpcfg_*`, `pmpaddr_*`, `mseccfg_*`.
- **Dependencies:** QEMU trace generation pipeline.
- **Integration role:** Produces low-overhead observability hooks used by `trace.h`/instrumented call sites.
- **Risks:** Limited event set; missing tracepoints can hinder debugging of other paths.
- **Study notes:** Correlate these events with op_helper/pmp call sites to build execution timelines.

## `sources/virtualization-containers/qemu/target/riscv/trace.h`
- **Purpose:** Includes generated per-target trace header.
- **Important symbols/config:** `#include "trace/trace-target_riscv.h"`.
- **Dependencies:** Build-generated trace artifacts.
- **Integration role:** Single include used by source files emitting trace events.
- **Risks:** Build/config mismatch can break trace symbol availability.
- **Study notes:** No logic; just wiring.

## `sources/virtualization-containers/qemu/target/riscv/translate.c`
- **Purpose:** Core TCG translator for RISC-V: instruction fetch/decode, `DisasContext` management, IR emission helpers, control-flow linking, exception generation, and translator op callbacks.
- **Important symbols/config:**
  - Global TCG regs: `cpu_gpr/gprh/fpr`, `cpu_pc`, vector state globals.
  - `DisasContext` carries TB flags-derived execution mode, ISA ext state, vector mode, CFI/BCFI flags, decoder table, etc.
  - Decode pipeline: `decode_opc()` handles 16/32-bit fetch, decoder dispatch (`ctx->decoders`), illegal fallback.
  - Exception helpers: `generate_exception`, `gen_exception_illegal`, `gen_exception_inst_addr_mis`.
  - TB lifecycle: `riscv_tr_*` ops, page-crossing limits, goto-tb chaining.
  - Inclusion model: many auto-generated decode/trans files (`decode-insn*.inc`, `insn_trans/*.inc`, vendor decoders).
- **Dependencies:** TCG APIs, translator framework, helper prototypes, MMU load ops, CPU/TB flags.
- **Integration role:** Main execution frontend from guest instruction stream to host TCG IR for RISC-V target.
- **Risks/edge cases:**
  - Highly stateful interactions (privilege, virtualization, vector, CFI) create large combinatorial behavior space.
  - PC-relative TB chaining and boundary checks are correctness-critical.
  - `fcfi_lp_expected` path injects noreturn exception mid-translation; easy to regress if instruction-start ordering changes.
- **Study notes:** Start from `riscv_tr_translate_insn()` + `decode_opc()`, then follow helper generators used by included `trans_*` modules.

## `sources/virtualization-containers/qemu/target/riscv/vcrypto_helper.c`
- **Purpose:** Runtime helpers for RISC-V vector crypto/bit-manip instructions (Zv*): carry-less multiply, rotates/reversals, AES round/key-schedule ops, SHA-2 schedule/compress ops, SM3/SM4 ops, GHASH/GMUL.
- **Important symbols/config:**
  - Macro-generated vector op families via `RVVCALL` + `GEN_VEXT_*` for per-element operations.
  - Grouped crypto helpers enforce vector semantics (`VSTART_CHECK_EARLY_EXIT`, `env->vstart` reset, tail fill via `vext_set_elems_1s`).
  - AES helpers use `crypto/aes*.h`; SM4 helpers use `crypto/sm4.h`; SHA/SM3 logic implemented inline.
  - `HELPER(egs_check)` enforces element-group alignment constraints.
- **Dependencies:** QEMU bit/host utils, vector internals, RISC-V helper framework, crypto backends.
- **Integration role:** Called from translated vector crypto instructions to perform complex per-lane/group computation and architectural side effects.
- **Risks/edge cases:**
  - Endianness and lane-index helpers (`H4/H8`, `bswap`, `brev8`) are easy sources of subtle bugs.
  - Many operations assume VL and VSTART are multiples of group size; violations trap.
  - Tail policy handling is explicit; mismatches with vtype/vta expectations can cause visible guest differences.
- **Study notes:** Validate against spec vectors per instruction class (AES/SHA/SM3/SM4/GHASH) with varied `vl`, `vstart`, and `SEW`.

