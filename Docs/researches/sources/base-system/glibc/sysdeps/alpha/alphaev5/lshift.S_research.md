# Research: sources/base-system/glibc/sysdeps/alpha/alphaev5/lshift.S

Source group: `group-002636-10482353bdde`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/alpha/alphaev5/add_n.S`
- **Purpose:** Alpha EV5 assembly implementation of `__mpn_add_n` for adding two same-length limb arrays (`size > 0`) and returning final carry.
- **Important symbols/config:**
  - Exported symbol: `__mpn_add_n`.
  - ABI/register mapping in comments: `res_ptr=$16`, `s1_ptr=$17`, `s2_ptr=$18`, `size=$19`.
  - Uses `.set noreorder` and `.set noat` (manual scheduling, no assembler temp register use).
  - Carry state tracked in `$25`; temporary carry bit in `$8`; return value moved to `$0`.
  - Two-phase structure: 4-limb software-pipelined loop (`.Loop`), then 1–3 limb tail loop (`.Loop0`).
- **Dependencies:** Alpha ISA (`ldq/stq/addq/subq/cmpult/blt/bge`), GMP/glibc `mpn` limb convention (64-bit limbs on Alpha), external caller contract for valid pointers/length.
- **Integration role:** Low-level hot path used by higher `mpn`/big-integer arithmetic in glibc’s GMP-derived code for Alpha EV5.
- **Risks:** Highly schedule-sensitive; modifying instruction order can break performance or carry propagation correctness. No runtime checks for zero size or invalid overlap; correctness depends on caller invariants.
- **Study notes:** `cmpult` is used twice per limb-add path (carry from carry-in add + carry from main add), then OR’d to form next carry.

### `sources/base-system/glibc/sysdeps/alpha/alphaev5/lshift.S`
- **Purpose:** `__mpn_lshift` shifts a limb vector left by `cnt` bits, writes shifted limbs, and returns high bits shifted out.
- **Important symbols/config:**
  - Exported symbol: `__mpn_lshift`.
  - Inputs: `res_ptr=r16`, `s1_ptr=r17`, `size=r18`, `cnt=r19`.
  - End-pointer traversal: converts pointers to end-of-array and processes backwards.
  - `subq $31,$19,$20` computes `64-cnt` for cross-limb bit transfer.
  - Pipeline layout: small alignment loop (`.Loop0`) for remainder modulo 4, then warm-up, 4-limb main loop, cool-down blocks (`.Lend2/.Lend1/.Lend`).
  - Commented throughput target: **3.25 cycles/limb on EV5**.
- **Dependencies:** Alpha EV5 scheduling assumptions, 64-bit limb semantics, caller-provided valid `cnt` range per `mpn_lshift` contract.
- **Integration role:** Primitive bit-shift kernel used by normalization, multiplication/division setup, and other big-int transforms.
- **Risks:** Very brittle software pipeline; pointer direction and store offsets are easy to break during edits. Shift-count edge cases are not checked here (enforced by caller/API contract).
- **Study notes:** Result return (`$0`) is computed early from first loaded top limb via right shift by `64-cnt`; body writes from high limb toward low limb.

### `sources/base-system/glibc/sysdeps/alpha/alphaev5/rshift.S`
- **Purpose:** `__mpn_rshift` shifts a limb vector right by `cnt` bits, stores result, and returns low bits shifted out.
- **Important symbols/config:**
  - Exported symbol: `__mpn_rshift`.
  - Inputs mirror `lshift`: `res_ptr=r16`, `s1_ptr=r17`, `size=r18`, `cnt=r19`.
  - Forward traversal (from low to high limbs), opposite direction of `lshift`.
  - `subq $31,$19,$20` again forms `64-cnt` for cross-limb merge.
  - Same structural pattern: modulo-4 pre-loop, warm-up phases, 4-limb pipelined main loop, cool-down labels.
  - Throughput comment also states **3.25 cycles/limb on EV5**.
- **Dependencies:** Alpha EV5 instruction timing/scheduling, 64-bit limb convention, external `mpn_rshift` preconditions.
- **Integration role:** Core right-shift primitive in big-int normalization, quotient/remainder operations, and bit-level transformations.
- **Risks:** Pipeline correctness depends on exact load/store and carry-bit merge ordering (`sll`/`srl` + `or`). No guardrails for invalid `cnt` or size.
- **Study notes:** Return value (`$0`) is from first source limb left-shifted by `64-cnt`, matching “bits shifted out” semantics for right shift.

### `sources/base-system/glibc/sysdeps/alpha/alphaev5/sub_n.S`
- **Purpose:** Alpha EV5 `__mpn_sub_n` subtracts two equal-length limb arrays and returns final borrow.
- **Important symbols/config:**
  - Exported symbol: `__mpn_sub_n`.
  - Register contract: `res_ptr=$16`, `s1_ptr=$17`, `s2_ptr=$18`, `size=$19`.
  - Borrow tracked in `$25`; temporary carry/borrow helper in `$8`; return in `$0`.
  - Same two-tier structure as `add_n`: 4-limb software pipeline + 1–3 limb tail loop.
  - Borrow propagation implemented via `cmpult` on subtraction/add-with-borrow intermediates.
- **Dependencies:** Alpha ISA and GMP/glibc `mpn` subtraction semantics, valid caller-provided vector bounds.
- **Integration role:** Fundamental subtraction kernel for multi-precision arithmetic (comparison-normalized subtraction, division internals, modular arithmetic).
- **Risks:** Borrow logic is nontrivial (`addq` of subtrahend + borrow before `subq`); small register misuse can silently corrupt outputs. No defensive checks for input invariants.
- **Study notes:** Pattern mirrors `add_n` closely; reading them side-by-side is useful to map carry-vs-borrow transformations and shared pipeline strategy.

