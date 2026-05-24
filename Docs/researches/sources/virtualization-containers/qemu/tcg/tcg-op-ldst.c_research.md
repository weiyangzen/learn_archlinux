# Research: sources/virtualization-containers/qemu/tcg/tcg-op-ldst.c

Source group: `group-036787-a0f90f16e161`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/tcg/tcg-op-gvec.c`
- **Purpose:** Core gvec expansion layer that lowers abstract vector ops into one of three backends: native vector TCG ops, scalar i32/i64 loops, or out-of-line helper calls.
- **Important symbols/configuration:** `MAX_UNROLL`, `check_size_align`, `check_overlap_{2,3,4}`, `simd_desc`, `check_size_impl`, `choose_vector_type`, `do_dup`/`expand_clr`, `GVecGen{2,2i,2s,3,3i,4,4i}` dispatch tables, `tcg_swap_vecop_list`, `TCG_TARGET_HAS_v64/v128/v256`.
- **Dependencies:** TCG core ops (`tcg_gen_*`), vector capability checks from `tcg-has.h`, descriptor bitfields from `tcg-gvec-desc.h`, many `gen_helper_gvec_*` runtime helpers.
- **Integration role:** This is the main “policy engine” for target translators calling `tcg_gen_gvec_*`; it chooses legal/fast implementations per host capability and per operation width, then enforces tail clearing to `maxsz`.
- **Key behavior patterns:** Handles SVE-style non-power-of-two vector lengths via chunking (e.g., 32+16 tails), modulo semantics for variable shifts/rotates, and optimized special-cases for identities (`and(x,x)`, `xor(x,x)`, shift-by-0, etc.).
- **Risks:** Heavy path multiplicity (vec vs i64 vs i32 vs helper) can cause semantic drift; many correctness checks are debug assertions only; tail-zeroing (`oprsz < maxsz`) is easy to regress; signed/unsigned `simd_desc` data packing has subtle constraints.
- **Study notes:** Trace one op end-to-end (e.g., `tcg_gen_gvec_add` -> `tcg_gen_gvec_3` -> type selection -> fallback) and separately trace `do_dup` because clear/fill behavior is reused broadly.

## FILE: `sources/virtualization-containers/qemu/tcg/tcg-op-ldst.c`
- **Purpose:** Generates TCG memory load/store and atomic RMW/cmpxchg sequences, including memop normalization, endian handling, ordering barriers, and plugin memory callbacks.
- **Important symbols/configuration:** `tcg_canonicalize_memop`, `check_max_alignment`, `tcg_gen_req_mo`, `tci_extend_addr`, `use_two_i64_for_i128`, `canonicalize_memop_i128_as_i64`, `table_cmpxchg`, `GEN_ATOMIC_HELPER*` macro families, `CF_PARALLEL` gating.
- **Dependencies:** `tcg-mo.h` memop encoding, softmmu/page constants, plugin hooks (`plugin-gen.h`), target memory-order features (`tcg-target-mo.h`), helper calls like `gen_helper_atomic_*`, `gen_helper_ld_i128/st_i128`.
- **Integration role:** Sits between frontend translator memory intent and backend-emittable ops/helpers; central place where atomicity, endianness, sign extension, and interpreter/native address width differences are reconciled.
- **Key behavior patterns:** In non-parallel TB mode, atomicity is intentionally downgraded to nonatomic sequences; unsupported memory-bswap is lowered to explicit bswap ops; i128 can use native op, split i64 pair, or helper path based on legality/capability.
- **Risks:** Serial-mode atomic downgrades can surprise if caller assumptions are wrong; i128 split path legality depends on memop atomic flags; endian/sign handling paths are numerous and easy to regress; plugin callback value/address preservation is sensitive to ordering and temp lifetime.
- **Study notes:** Start from `_chk` wrappers (`tcg_gen_qemu_ld/st_*_chk`, `tcg_gen_atomic_*_chk`) to see validation contracts, then inspect corresponding `_int` bodies for canonicalization and fallback decisions.

## FILE: `sources/virtualization-containers/qemu/tcg/tcg-op-vec.c`
- **Purpose:** Low-level vector-op emission facade plus generic fallback composition for optional vector instructions.
- **Important symbols/configuration:** `tcg_assert_listed_vecop`, `tcg_can_emit_vecop_list`, emit primitives `vec_gen_{2,3,4,6}`, dispatch helpers `do_op2/do_op3/do_shifti/do_shifts`, and fallback constructors for `abs/neg/usadd/ussub/min/max/cmpsel/bitsel`.
- **Dependencies:** TCG opcode capability queries (`tcg_can_emit_vec_op`), target feature macros (`TCG_TARGET_HAS_*_vec`), and `tcg_expand_vec_op` for backend-specific expansions.
- **Integration role:** This is the backend-facing vector API used by gvec expansion code; it encapsulates “emit directly vs expand vs synthesize from simpler ops”.
- **Key behavior patterns:** Mandatory ops (`and/or/xor/mov/dup/ld/st`) are emitted directly; optional ops first try native, then target expansion (`tcg_expand_vec_op`), then algebraic composition (e.g., `eqv = not(xor)`).
- **Risks:** Correctness depends on accurate optional-op listing and capability checks; fallback chains can change performance/precision characteristics; debug-only list assertions mean release builds rely on caller discipline.
- **Study notes:** Read `tcg_can_emit_vecop_list` and `do_op{2,3}` first, then compare one composed op (`tcg_gen_abs_vec` or `tcg_gen_cmpsel_vec`) to understand the fallback hierarchy.

