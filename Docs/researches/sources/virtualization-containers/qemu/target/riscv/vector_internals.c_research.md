# Research: sources/virtualization-containers/qemu/target/riscv/vector_internals.c

Source group: `group-036756-4fbcf0181a7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/riscv/vector_helper.c`

**Purpose**
- Core implementation file for RISC-V Vector (RVV) helper behavior in QEMU TCG.
- Handles vector state setup (`vsetvl`), vector memory ops (unit/strided/indexed/fault-first/whole-register), integer/fixed-point/floating-point arithmetic, reductions, mask ops, permutation, conversion, and extension instructions.

**Important symbols / configuration**
- State/control: `HELPER(vsetvl)`, `reset_ill_vtype`, `vtype_reserved`, `env->vl`, `env->vtype`, `env->vill`, `env->vstart`, `env->vxrm`, `env->vxsat`.
- Descriptor decoding via `vext_*` helpers/macros from `vector_internals.h` (`vext_vm`, `vext_vma`, `vext_vta`, `vext_nf`, `vext_lmul`, etc.).
- Feature/config gating: `cpu->cfg.ext_zvfbfa`, `rvv_vl_half_avl`, `rvv_vsetvl_x0_vill`, `elen`, `vlenb`.
- Macro-driven codegen: `RVVCALL`, `GEN_VEXT_*`, `OP*` type bundles, producing many `HELPER(...)` functions.

**Dependencies**
- QEMU memory/MMU/TLB interfaces: `probe_access[_flags]`, `cpu_ld*/cpu_st*`, `riscv_env_mmu_index`, page constants.
- QEMU bitfield/util macros: `FIELD_EX*`, `MAKE_64BIT_MASK`, `deposit64`, `extract64`, `ctzl`.
- SoftFloat APIs for FP arithmetic/classification/conversions (`float16/32/64`, `bfloat16`, `float_status`).

**Integration role**
- This is the execution backend for decoded RVV ops: translator emits calls to these helpers.
- Relies on shared vector internals (`vector_internals.c/.h`) for common masked-loop semantics and tail/mask policy handling.
- Connects architectural vector semantics to host memory access and exception model.

**Risks**
- Very macro-dense; easy to introduce semantic drift across one of many generated variants.
- Subtle correctness points: `vstart` restart behavior, masked-off/tail-agnostic fill rules, endian fixups (`H1/H2/H4/H8`), fault-first load edge handling.
- Potential performance/safety tension in host-fastpath vs TLB path and page-split logic.

**Study notes**
- Read in layers:  
  1) `vsetvl` + policy helpers,  
  2) load/store framework (`probe_pages`, `vext_ldst_us/stride/index/ldff`),  
  3) macro families (`GEN_VEXT_VV/VX/...`),  
  4) special math (`frsqrt7`, `frec7`, saturating/fixed-point).
- Verify any behavior change with targeted tests around mask/tail policy and exception boundaries.

---

## `sources/virtualization-containers/qemu/target/riscv/vector_internals.c`

**Purpose**
- Shared RVV utility implementations used by helper generators.
- Centralizes masked iteration behavior for common VV/VX operations and agnostic-element fill.

**Important symbols / configuration**
- `vext_set_elems_1s`: writes agnostic regions to all-ones, with big-endian handling.
- `do_vext_vv`, `do_vext_vx`: generic execution loops (mask check, `vstart` handling, tail fill).

**Dependencies**
- `vector_internals.h` for descriptor decode helpers/macros and callback typedefs.
- `HOST_BIG_ENDIAN` + `H1` mapping semantics for byte-level layout correctness.

**Integration role**
- Called by many generated helpers in `vector_helper.c` via `GEN_VEXT_VV`/`GEN_VEXT_VX`.
- Provides consistency for mask/tail behavior across instruction families.

**Risks**
- Any bug here propagates broadly across vector arithmetic helpers.
- Big-endian path is compact but subtle (alignment/chunk handling).

**Study notes**
- Treat `vext_set_elems_1s` and `VSTART_CHECK_EARLY_EXIT` behavior as foundational invariants.
- Good anchor file before diving into macro-expanded helpers.

---

## `sources/virtualization-containers/qemu/target/riscv/vector_internals.h`

**Purpose**
- Internal RVV helper interface/macros: descriptor field extraction, endian index mapping, generic helper templates.

**Important symbols / configuration**
- `VSTART_CHECK_EARLY_EXIT` macro.
- Descriptor extractors: `vext_nf`, `vext_lmul`, `vext_vm`, `vext_vma`, `vext_vta`, `vext_vta_all_1s`.
- Mask access: `vext_elem_mask`.
- Element count logic: `vext_get_total_elems` (uses current `vtype` and desc LMUL/SEW relation).
- Endian remap macros: `H1/H2/H4/H8`.
- Generator macros: `OPIVV1/2`, `OPIVX2`, `GEN_VEXT_V`, `GEN_VEXT_VV`, `GEN_VEXT_VX`, plus type bundles.

**Dependencies**
- CPU state/types (`cpu.h`), register field macros, TCG simd desc (`tcg-gvec-desc.h`), RV internals headers.

**Integration role**
- Contract between decode-generated helper wrappers and core helper implementations.
- Encodes shared semantics used throughout `vector_helper.c`.

**Risks**
- Macro misuse can create hard-to-debug type/sign-extension issues.
- `vext_get_total_elems` is easy to misunderstand for LMUL<1 and widening/narrowing cases.

**Study notes**
- Keep a cheat sheet for `OP_*`/`WOP_*` type packs and `H*` index macros.
- Validate understanding of `emul` math before modifying widening/narrowing helpers.

---

## `sources/virtualization-containers/qemu/target/riscv/xlrbr.decode`

**Purpose**
- Decoder spec for `xlrbr` extension instructions (CRC32/CRC32C draft encodings in reserved space).

**Important symbols / configuration**
- Fields: `%rs1`, `%rd`.
- Argument set/format: `&r2`, `@r2`.
- RV32 ops: `crc32_{b,h,w}`, `crc32c_{b,h,w}`.
- RV64 additions: `crc32_d`, `crc32c_d`.

**Dependencies**
- QEMU decodetree parser conventions (`%field`, `&args`, `@format`).
- Backend translator/helpers must provide matching implementations.

**Integration role**
- Front-end decode map: binds bit patterns to mnemonic decode entries for translation.

**Risks**
- Draft/unratified encoding space implies future compatibility churn.
- Collision risk if reserved-space usage changes upstream/spec-wise.

**Study notes**
- Check corresponding translator implementation to confirm all listed mnemonics are wired.
- Verify RV32/RV64 gating behavior in translator.

---

## `sources/virtualization-containers/qemu/target/riscv/xmips.decode`

**Purpose**
- Decode definitions for a RISC-V custom “MIPS extension” set (referencing MIPS P8700).

**Important symbols / configuration**
- Rich field extraction including transformed immediates: `%imm_v/%imm_w/%imm_x/%imm_y` using `ex_shift_2/3`.
- Formats for 4-operand-like encodings: `@r4_immv`, `@r4_immw`, `@r4_immx`, `@r4_immy`.
- Declared ops include `ccmov`, `pref`, `ldp/lwp/sdp/swp`.

**Dependencies**
- Decodetree extraction functions (`ex_shift_*`) expected in decode infrastructure.
- Translator side must consume produced argument structures.

**Integration role**
- Adds instruction decode coverage for this vendor/partner extension subset on RV64.

**Risks**
- Non-standard/custom extension: long-term maintenance and spec drift risk.
- Dense bit patterns and custom immediate transforms are error-prone.

**Study notes**
- Cross-check immediates against reference manual examples.
- Confirm opcode constants (`0001011` custom space) don’t conflict with other enabled custom decodes.

---

## `sources/virtualization-containers/qemu/target/riscv/xthead.decode`

**Purpose**
- Decode table for T-Head XThead* extensions (bitmanip, cache ops, cond-move, memory indexed/pair, sync, etc.).

**Important symbols / configuration**
- Extensive reusable fields/arg sets: `&r`, `&r2`, `&th_bfext`, `&th_pair`, `&th_memidx`, `&th_meminc`.
- Formats include special ones for fence-style and memory-pair/indexed patterns.
- Instruction groups explicitly organized by extension family (`XTheadBa`, `XTheadBb`, `XTheadCmo`, `XTheadMemIdx`, etc.).

**Dependencies**
- Decodetree format parser.
- Translator/helper coverage for each mnemonic and extension gating in CPU features.

**Integration role**
- Primary decode mapping for T-Head vendor ISA support in RISC-V target.

**Risks**
- Large surface area; easy for decode and translator support to get out of sync.
- Some ops are privileged/cache-management; incorrect gating could affect emulation safety/correctness.

**Study notes**
- Validate family-by-family enable bits in CPU config against this decode list.
- Pay attention to memory indexed/incrementing formats (`imm2/imm5/sh2`) and signedness.

---

## `sources/virtualization-containers/qemu/target/riscv/zce_helper.c`

**Purpose**
- Helper for Zcmt-related jump-table behavior (`cm.jalt`) in RISC-V compressed extension support.

**Important symbols / configuration**
- `HELPER(cm_jalt)`:
  - Checks `smstateen` access (system mode).
  - Uses `env->jvt` fields (`JVT_MODE`, `JVT_BASE`).
  - Selects 32-bit vs 64-bit table element width by `xlen`.
  - Loads target via code MMU (`cpu_ldl_code_mmu`/`cpu_ldq_code_mmu`).
  - Clears bit 0 of target (`& ~0x1`).

**Dependencies**
- CPU state and exception helpers (`riscv_raise_exception`, `smstateen_acc_ok`).
- MMU/load helpers and `MemOpIdx` creation.

**Integration role**
- Runtime execution support called by translated Zcmt instruction path.
- Bridges architectural JVT semantics to memory fetch and privilege checks.

**Risks**
- Privilege/`smstateen` checks must exactly match spec expectations.
- JVT mode handling currently rejects nonzero mode as illegal; future mode expansions may require updates.
- Misaligned/invalid table entry behavior depends on MMU/load exception flow.

**Study notes**
- Confirm jvt CSR field definitions and mode semantics in matching headers/spec version.
- Add focused tests for RV32 vs RV64 table entry size, illegal mode, and inaccessible JVT cases.

