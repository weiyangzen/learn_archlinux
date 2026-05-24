# Research: sources/virtualization-containers/qemu/target/i386/tcg/excp_helper.c

Source group: `group-036718-873bde619df9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/target/i386/tcg/emit.c.inc`

**Purpose**
- Core i386 TCG emission layer for decoded instructions: turns `X86DecodedInsn` + `DisasContext` into TCG IR ops.
- Covers scalar integer/control-flow, MMX/SSE/AVX vector paths, flag modeling, atomic/LOCK semantics, and helper dispatch.

**Important symbols / configuration**
- Operand/vector addressing helpers: `MMX_OFFSET`, `ZMM_OFFSET`, `mmx_offset`, `xmm_offset`, `vector_reg_offset`, `vector_elem_offset`.
- Operand movement lifecycle: `gen_load(...)` and `gen_writeback(...)` centralize per-unit load/store behavior (`INT`, `SEG`, `CR/DR`, `MMX`, `SSE`, memory/register variants).
- Alignment and vector length policy: `sse_needs_alignment(...)`, `vector_len(...)`.
- Flags/CC plumbing: `prepare_update*`, `prepare_update_cf`, `gen_eflags_adcox`, `gen_shift_dynamic_flags`; many ops defer precise EFLAGS computation via `decode->cc_*` + `CC_OP_*`.
- Large macro families generate many handlers:
  - FP/SSE families (`FP_SSE`, `UNARY_FP_SSE`, `FMA_SSE`, etc.).
  - Integer gvec families (`UNARY_INT_GVEC`, `BINARY_INT_GVEC`, `BINARY_INT_MMX/SSE`).
  - Immediate/permute/shift helpers (`UNARY_IMM_SSE`, `BINARY_IMM_SSE`, `VEXW_AVX`, `VSIB_AVX`).
- Compile-time gates:
  - `#ifdef TARGET_X86_64` for 64-bit variants.
  - `#ifndef CONFIG_USER_ONLY` for privileged/system instructions.
- Runtime decode controls: prefix bits (`PREFIX_DATA/REPZ/REPNZ/VEX/LOCK`), `s->vex_l`, `s->vex_w`, decoded `special` / `vex_class`.

**Dependencies**
- Heavy use of TCG core ops (`tcg_gen_*`, gvec ops, atomics, memory barriers, labels/branches).
- Depends on i386 translator/runtime structures (`DisasContext`, `X86DecodedInsn`, `X86DecodedOp`, `CPUX86State`, `cpu_regs`, `cpu_cc_*`).
- Calls many helper functions (`gen_helper_*`) for complex ISA semantics (FP exceptions, AES/SHA, system instructions, xsave/xrstor, etc.).
- Uses translator-side support functions (`gen_op_*`, `gen_repz*`, `gen_far_*`, `gen_interrupt`, `gen_check_io`, etc.) from surrounding i386 TCG code.

**Integration role**
- This file is the instruction-emission engine between decode tables and final TCG IR, and is responsible for preserving x86 architectural behavior while still enabling TCG optimizations (deferred flags, gvec lowering, fast-path arithmetic).

**Risks / correctness hotspots**
- EFLAGS lazy-state transitions are subtle; wrong `CC_OP` selection or `decode->cc_*` wiring can break conditionals later in TB.
- LOCK/atomic sequences (`cmpxchg`, bit test/modify, xadd/xchg, neg/not) are correctness-critical for SMP memory behavior.
- SSE alignment fault behavior relies on prefix/class logic; regressions here become guest-visible #GP differences.
- Mixed-width + zero/sign-extension rules (8/16/32/64 + x86_64 differences) are frequent bug sources.
- VEX.128 upper-lane zeroing is manually enforced in several handlers; missed zeroing can violate AVX architectural state.
- Many ops are helper-backed; drift between helper semantics and emitter assumptions can be hard to diagnose.

**Study notes**
- Read alongside decode/micro-op tables to map which `gen_*` handlers are selected.
- For bug tracing: follow `gen_load` → op-specific `gen_*` → `gen_writeback` → deferred flags commit path.
- For vector issues: inspect `vector_len`, `compute_xmm_offset`, and per-op VEX/legacy prefix branching first.

---

## FILE: `sources/virtualization-containers/qemu/target/i386/tcg/excp_helper.c`

**Purpose**
- Central x86 exception/interrupt raising helpers used by TCG helper calls.
- Normalizes transition from helper/emitted code into CPU loop exit with correct exception metadata.

**Important symbols / configuration**
- Public raisers: `helper_raise_interrupt`, `helper_raise_exception`, `raise_interrupt`, `raise_exception*`.
- Core dispatcher: `raise_interrupt2(...)` sets `exception_index`, `error_code`, `exception_is_int`, `exception_next_eip`, triggers plugin callback, exits loop.
- Nested-fault logic: `check_exception(...)` converts contributory combinations to `#DF`, handles triple-fault behavior.
- Special-case trap: `helper_icebp(...)` models ICEBP as trap-like `#DB` with distinct behavior.
- Alignment fault mapping: `handle_unaligned_access(...)` raises `#GP(0)` for alignment-required SSE/AVX memory accesses.
- System-only behavior (`!CONFIG_USER_ONLY`):
  - Triple fault path can force VM-exit in guest mode (`cpu_vmexit(...SVM_EXIT_SHUTDOWN...)`) or request VM reset.

**Dependencies**
- CPU core and runstate APIs (`env_cpu`, `cpu_loop_exit_restore`, `cpu_loop_exit`, `qemu_system_reset_request`).
- SVM intercept hooks (`cpu_svm_check_intercept_param`, `cpu_vmexit`).
- Logging/plugins (`qemu_log_mask`, `qemu_plugin_vcpu_exception_cb`).

**Integration role**
- Runtime exception boundary between translated execution and main CPU loop, ensuring architectural exception sequencing and virtualization intercept behavior are enforced consistently.

**Risks / correctness hotspots**
- `env->old_exception` state management in nested exceptions is delicate; mistakes alter #DF/#TF behavior.
- `exception_next_eip`/`next_eip_addend` correctness affects restart/trap semantics.
- ICEBP path intentionally bypasses normal #DB intercept behavior; changes here risk virtualization incompatibility.
- Unaligned-access policy currently assumes SSE/AVX alignment faults map to `#GP(0)`; widening usage needs careful audit.

**Study notes**
- Pair this file with x86 interrupt delivery code (`do_interrupt*`) to see full fault handling.
- For virtualization debugging, trace SVM intercept checks in `raise_interrupt2` before loop exit.


