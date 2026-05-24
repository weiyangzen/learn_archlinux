# Research: sources/virtualization-containers/qemu/target/riscv/insn16.decode

Source group: `group-036754-b78432532cac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/riscv/debug.h`

- **Purpose**: Public internal header for RISC-V native debug trigger support (CSR-facing trigger model, breakpoint/watchpoint handling, and itrigger hooks).
- **Important symbols/config**:
  - `RV_MAX_TRIGGERS` is fixed at `2` in this tree (not architectural maximum).
  - Trigger CSR indices (`TDATA1..TDATA3`) and trigger/action enums (`trigger_type_t`, `trigger_action_t`).
  - Bitfield masks for `tdata1`, `mcontrol` (type2), `mcontrol6` (type6), and `itrigger`.
  - APIs: `tselect/tdata/tinfo` CSR handlers, debug exception/check helpers, trigger lifecycle (`riscv_trigger_realize/reset_hold`), itrigger state updates.
- **Dependencies**: `exec/breakpoint.h`, `exec/target_long.h`, `CPUState`/`CPURISCVState` types from RISC-V core headers.
- **Integration role**: Contract between CSR/debug core (`debug.c`, migration in `machine.c`, helper declarations in `helper.h`) and execution loop/watchpoint/breakpoint plumbing.
- **Risks**:
  - Hardcoded trigger count (`2`) can diverge from feature expectations.
  - Dense bitmask definitions are error-prone across RV32/RV64 if reused incorrectly.
  - `DBG_ACTION_NONE = -1` sentinel mixed with non-negative action encoding needs careful handling.
- **Study notes**: Cross-read with `machine.c` debug subsection and `helper.h` `itrigger_match` to trace runtime + migration correctness.

---

## `sources/virtualization-containers/qemu/target/riscv/fpu_helper.c`

- **Purpose**: Scalar FP helper implementations for translated RISC-V ops (F/D/H/BF16 + some Zfa behavior), backed by softfloat.
- **Important symbols/config**:
  - Exception flag bridge: `riscv_cpu_get_fflags` / `riscv_cpu_set_fflags`.
  - Rounding setup: `helper_set_rounding_mode` and stricter `helper_set_rounding_mode_chkfrm` (validates `frm`, supports `RISCV_FRM_ROD`).
  - Widespread use of `check_nanbox_*` and `nanbox_*` from `internals.h` (with zfinx-aware behavior).
  - Priv-spec version gating in min/max behavior (`< PRIV_VERSION_1_11_0` old minnum/maxnum vs newer minimum_number/maximum_number).
  - Zfa-ish helpers: `fminm*`, `fmaxm*`, `fround*`, quiet compares (`fleq*`, `fltq*`), `fcvtmod_w_d`.
- **Dependencies**: `fpu/softfloat.h`, `internals.h`, exception raiser (`riscv_raise_exception`), CPU env state (`env->fp_status`, `env->frm`, `env->priv_ver`).
- **Integration role**: Backend called by TCG helper stubs declared in `helper.h`, and opcode decode entries in `insn32.decode`.
- **Risks**:
  - Behavioral sensitivity to NaN-boxing and zfinx mode; wrong boxing breaks architectural compliance.
  - Rounding/flag side effects are subtle (e.g., `fround*` preserves/doesn’t preserve NX differently by design).
  - Priv-version conditional semantics can cause migration/test mismatches across CPU models.
- **Study notes**: Verify each helper has a decode entry + helper declaration alignment (`insn32.decode` + `helper.h`) and check tests around NaN, signaling/quiet compare, and NX behavior.

---

## `sources/virtualization-containers/qemu/target/riscv/gdbstub.c`

- **Purpose**: RISC-V GDB register access and dynamic target-feature generation (GPR/FPR/vector/CSR/virtual-state).
- **Important symbols/config**:
  - Core reg access: `riscv_cpu_gdb_read_register` / `write_register` for x0..x31+pc.
  - Endianness-safe loads via `ldn()` using `mo_endian_env`.
  - Optional coprocessor regsets:
    - FPU regset chosen by `RVD` vs `RVF`.
    - Vector regset when `ext_zve32x` via `ricsv_gen_dynamic_vector_feature` (note function name typo: `ricsv`).
    - Virtual register feature (`riscv-32bit-virtual.xml`/`64bit`).
    - Dynamic CSR XML feature built from `csr_ops` predicates.
  - Debug context toggle (`env->debugger`) during dynamic CSR feature generation in system mode.
- **Dependencies**: `exec/gdbstub.h`, `gdbstub/helpers.h`, `cpu.h`, `internals.h`, CSR debug accessor (`riscv_csrrw_debug`), hypervisor helpers.
- **Integration role**: Connects external debugger protocol to live CPU state and CSR visibility policy.
- **Risks**:
  - CSR feature generation relies on predicate correctness; bad predicate leaks/omits CSR exposure.
  - Vector register packing depends on `vlenb`; mismatch with tool expectations can break debugging.
  - Virtual-mode writes can swap hypervisor register banks; correctness depends on extension checks (`RVH`).
- **Study notes**: Validate generated XML against actual register widths/features per CPU model; inspect behavior in user-only vs system builds.

---

## `sources/virtualization-containers/qemu/target/riscv/helper.h`

- **Purpose**: Central TCG helper declaration map for RISC-V target; defines helper signatures/flags for translator-generated calls.
- **Important symbols/config**:
  - Macro families: `DEF_HELPER_*` and `DEF_HELPER_FLAGS_*` with call-side-effect flags (`TCG_CALL_NO_RWG`, `NO_WG`, `NO_RWG_SE`, etc.).
  - Declares helpers for exceptions, CSRs, FP (scalar + BF16), vector operations, bitmanip, crypto, hypervisor loads/stores, debug itrigger, cache block ops, 128-bit emulation ops.
  - Conditional sections under `#ifndef CONFIG_USER_ONLY` gate privileged/system-only helpers.
- **Dependencies**: TCG helper generation machinery + concrete implementations in files like `fpu_helper.c`, `vector_helper.c`, `m128_helper.c`, `debug.c`, etc.
- **Integration role**: ABI contract between decode/translate layer and C helper implementations.
- **Risks**:
  - Signature or flag drift between declaration and implementation causes subtle runtime bugs.
  - Very large surface area increases maintenance burden when extensions evolve.
  - Misused side-effect flags can enable incorrect TCG optimizations/reordering.
- **Study notes**: For any new instruction/helper, update decode entry + translator call + this header + implementation consistently.

---

## `sources/virtualization-containers/qemu/target/riscv/insn16.decode`

- **Purpose**: Decodetree specification for compressed (16-bit) instruction decoding, including C and newer Zc subsets.
- **Important symbols/config**:
  - Field/immediate extractors with transform helpers (`ex_rvc_register`, `ex_shift_*`, etc.).
  - Imported arg sets from `insn32.decode` + local formats (`@ci`, `@cl_w`, `@cm_pp`, etc.).
  - Quadrant-based decode blocks (0/1/2), with reserved/illegal pattern carve-outs.
  - Includes extension-specific entries: Zclsd, Zcmp/Zcmt (`cm_push/pop/popret`, `cm_jalt`), Zcb (`c_zext_*`, `c_mul`, byte/halfword ops), and zicfiss-related compressed carve-outs.
- **Dependencies**: Meson decodetree generation, translator handlers matching mnemonic names.
- **Integration role**: Produces static decoder (`decode_insn16`) used by translator dispatch for compressed stream.
- **Risks**:
  - Overlapping patterns and carve-outs are fragile; ordering mistakes alter decode behavior.
  - Reserved/illegal constraints (e.g., `rd=0` cases) must remain exact for spec compliance.
- **Study notes**: When debugging compressed decode issues, inspect pattern precedence and extension enable conditions in translator, not only this file.

---

## `sources/virtualization-containers/qemu/target/riscv/insn32.decode`

- **Purpose**: Primary 32-bit decodetree for base ISA + privileged + vector + crypto + many RISC-V extensions.
- **Important symbols/config**:
  - Canonical field/immediate definitions and reusable argument/format blocks (`@r`, `@i`, `@atom_*`, `@r_vm`, etc.).
  - Huge mnemonic-to-bitpattern map for RV32/64/128 integer, M/A/F/D/H, hypervisor, vector, bitmanip, crypto, BF16, Zc* adjuncts, and specialty ops.
  - Includes alias/split handlers for architecture-width differences (e.g., `rev8_32` vs `rev8_64`, `zext_h_32` vs `_64`).
- **Dependencies**: decodetree codegen (`decode_insn32`), translator handler functions, helper declarations in `helper.h`.
- **Integration role**: Decode authority for almost all non-compressed instructions in TCG path.
- **Risks**:
  - Extremely high complexity; easy to introduce ambiguous/incorrect patterns.
  - Handler naming drift with translator/helper implementation is a common failure mode.
  - Extension coexistence carve-outs (e.g., zicfiss vs mop encodings) are particularly sensitive.
- **Study notes**: Treat as executable spec; use generated decode output and targeted instruction tests to validate edits.

---

## `sources/virtualization-containers/qemu/target/riscv/instmap.h`

- **Purpose**: Legacy/manual opcode mask/value definitions and immediate/register extraction macros for RISC-V decode helpers.
- **Important symbols/config**:
  - Major opcode enums (`OPC_RISC_*`), masked subclasses (arith, branch, load/store, atomics, system, FP).
  - Encoded constants for many integer and FP op families.
  - Bit extract/deposit macros (`GET_*`, `SET_*`) and compressed-immediate decode helpers (`GET_C_*`).
- **Dependencies**: bit helpers (`extract32`, `sextract64`, `deposit32`) and users in older decode/translation logic.
- **Integration role**: Utility layer for non-decodetree/manual decode paths and instruction rewriting helpers.
- **Risks**:
  - Potential duplication/divergence with `*.decode` authoritative patterns.
  - Macros can hide sign-extension pitfalls; mixed 16/32-bit extract calls need care.
- **Study notes**: Prefer decodetree for new decode work; use this header mainly when touching legacy/manual paths.

---

## `sources/virtualization-containers/qemu/target/riscv/internals.h`

- **Purpose**: Internal RISC-V target helper header for MMU indexing, endian policy, FP classify/NaN-box helpers, address masking, and shared constants.
- **Important symbols/config**:
  - MMU index model (`MMUIdx_*`, `MMU_2STAGE_BIT`, `MMU_IDX_SS_WRITE`) + accessors `mmuidx_priv/sum/2stage`.
  - `mo_endian_env()` currently hardwired to `MO_LE` (endianness control bits noted but unimplemented).
  - Vector shared field pack definitions (`FIELD(VDATA, ...)`).
  - FP rounding mode enum includes nonstandard internal `RISCV_FRM_ROD`.
  - NaN-boxing and zfinx-aware helpers: `nanbox_s/h`, `check_nanbox_s/h/bf16`.
  - `get_xepc_mask()` depends on compressed/Zc extension availability to enforce IALIGN mask.
  - Pointer masking helpers (`adjust_addr*`) with RV32 bypass and PMM/PMLEN logic.
  - `insn_len()` 16-vs-32 quick check.
- **Dependencies**: CPU config/state APIs (`env_archcpu`, `riscv_has_ext`, pointer masking helpers), softfloat types, registerfields macros.
- **Integration role**: Shared low-level behavior used across decode, helper execution, monitor, gdbstub, and MMU code.
- **Risks**:
  - Endianness stub (`MO_LE` always) is a known functional gap.
  - NaN-box/zfinx behavior is globally impactful; misuse causes broad FP inconsistencies.
  - IALIGN mask logic must track all compressed extension flags.
- **Study notes**: Good first stop for “why does helper X behave differently under extension Y” questions.

---

## `sources/virtualization-containers/qemu/target/riscv/m128_helper.c`

- **Purpose**: Helpers implementing 128-bit integer div/rem operations for RV128-like emulation paths.
- **Important symbols/config**:
  - Helpers: `divu_i128`, `remu_i128`, `divs_i128`, `rems_i128`.
  - Uses `Int128` utility ops (`int128_divu/divs/remu/rems`, `int128_make128`, `getlo/gethi`).
  - Returns low half via function result and stores high half in `env->retxh`.
  - Handles architectural corner cases: divide-by-zero and signed overflow `(-2^127 / -1)`.
- **Dependencies**: QEMU int128 helpers, `CPURISCVState`.
- **Integration role**: Called from TCG helpers declared in `helper.h` and corresponding decode/translate paths for 128-bit arithmetic.
- **Risks**:
  - Correctness relies on exact overflow/zero semantics matching ISA expectations.
  - Dual-result convention (`ret` + `env->retxh`) can be mishandled by callers.
- **Study notes**: Validate with directed tests around zero divisor, sign edge cases, and high-half propagation.

---

## `sources/virtualization-containers/qemu/target/riscv/machine.c`

- **Purpose**: VM migration state description and subsection gating/post-load fixups for RISC-V CPU state.
- **Important symbols/config**:
  - Main `vmstate_riscv_cpu` (`version_id = 11`) with core env fields and subsection list.
  - Subsections with `needed` predicates:
    - PMP, hypervisor, vector, rv128, KVM timer, envcfg, debug, smstateen, jvt, elp, ssp, ctr, sstc timer.
  - Post-load hooks:
    - `pmp_post_load` rebuilds PMP rules.
    - `debug_post_load` recomputes `itrigger_enabled` when icount is on.
    - `riscv_cpu_post_load` recomputes `env->xl`.
    - KVM timer marks dirty after load.
  - `pointermasking_needed()` currently hardcoded `false` (placeholder subsection retained).
- **Dependencies**: migration VMState framework, `cpu.h`, `debug.h`, KVM hooks, PMP update APIs, icount.
- **Integration role**: Authoritative migration contract between source/destination QEMU for RISC-V CPUs.
- **Risks**:
  - Versioning mistakes or missing fields break migration compatibility.
  - Conditional subsection predicates must align with runtime feature enablement.
  - Not migrating some feature state (e.g., pointer masking currently disabled) may become a correctness gap once enabled.
- **Study notes**: Any new CPU architectural state should be evaluated for migration inclusion + subsection gating + post-load recomputation needs.

---

## `sources/virtualization-containers/qemu/target/riscv/meson.build`

- **Purpose**: Build wiring for RISC-V target sources and decodetree generation.
- **Important symbols/config**:
  - Generates static decoders:
    - `decode_insn16` from `insn16.decode` (`--insnwidth=16`)
    - `decode_insn32`, plus vendor/ext decoders (`xthead`, `XVentanaCondOps`, `xmips`, `xlrbr`).
  - Splits source sets:
    - `riscv_ss` (common/TCG-side)
    - `riscv_system_ss` (system-mode only: pmp/debug/monitor/machine/pmu/time/etc.).
  - Registers arch mappings via `target_arch` and `target_system_arch`.
- **Dependencies**: Meson `decodetree.process`, QEMU source-set infrastructure.
- **Integration role**: Controls what compiles for riscv user/system targets and which decode specs become generated C.
- **Risks**:
  - Missing file registration leads to link/build failures or silent feature absence.
  - Decode generation flags must match translator expectations (`insnwidth`, static decode symbol names).
- **Study notes**: When adding decode files/helpers, ensure both generation and source-set inclusion are updated.

---

## `sources/virtualization-containers/qemu/target/riscv/mips_csr.c`

- **Purpose**: Adds a MIPS-specific CSR block within RISC-V target via custom CSR registrations.
- **Important symbols/config**:
  - Static process-global storage `mips_csr_state` for `tvec`, `config[12]`, `pmacfg[16]`.
  - CSR number range `0x7c0..0x7ef` with read/write handlers and permissive predicate `any()` (always accessible).
  - Exported registration array `mips_csr_list[]` mapping CSR numbers to names/ops.
- **Dependencies**: CSR core types (`RISCVCSR`, `RISCVException`), `cpu_vendorid.h`.
- **Integration role**: Vendor/custom CSR extension surface likely consumed by CSR registration path elsewhere.
- **Risks**:
  - Global static state is not per-CPU/hart; can cause cross-hart interference in SMP/multi-CPU setups.
  - No privilege checks in predicate (`any`) may violate expected access control.
  - No migration linkage shown here; state may be lost/misaligned across VM save/restore.
- **Study notes**: Confirm how `mips_csr_list` is registered and whether per-hart storage/migration hooks are required.

---

## `sources/virtualization-containers/qemu/target/riscv/monitor.c`

- **Purpose**: RISC-V monitor/HMP support: page-table dump (`info mem`) and legacy register lookup by name.
- **Important symbols/config**:
  - Page-table walker:
    - `hmp_info_mem` -> `mem_info_svxx` -> recursive `walk_pte`.
    - Supports Sv32/Sv39/Sv48/Sv57 mode decoding from `satp`.
    - Coalesces contiguous PTE ranges with same attrs before printing.
  - Canonical VA sign-extension helper `addr_canonical` (RV64).
  - Register lookup:
    - Integer regs (low + high halves), FPU regs, vector name detection, CSR lookup via `csr_ops` and `riscv_csrrw_debug`.
- **Dependencies**: monitor APIs, memory subsystem (`address_space_read`), CPU/MMU constants (`PTE_*`, `SATP*`, `PGSHIFT`), CSR table.
- **Integration role**: Human-facing introspection/debugging utilities for system-mode RISC-V emulation.
- **Risks**:
  - Page-table walk assumes mode coverage limited to listed Sv* values; unexpected mode would assert.
  - Vector register retrieval path only reports inability via message in this API.
  - CSR scan loops full `csr_ops` table; correctness depends on predicate/name integrity.
- **Study notes**: Useful operational path to validate MMU mappings and CSR visibility during debugging; pair with GDB stub behavior for consistency checks.

