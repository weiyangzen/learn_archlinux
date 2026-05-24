# Research: sources/base-system/glibc/sysdeps/x86_64/x32/nptl/rseq-access.h

Source group: `group-003265-34e9e2e64eb1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/x32/nptl/rseq-access.h`

### Purpose
Defines low-level macros to read/write members of `struct rseq_area` on x86_64 x32 with direct `%fs`-relative inline assembly, aiming for single-copy atomicity for supported member sizes.

### Important symbols and configuration
- `RSEQ_GETMEM_ONCE(member)`
  - Loads one `rseq_area` field into a temporary `__value`.
  - Enforces size constraints via `_Static_assert`: only `1`, `4`, or `8` bytes.
  - Uses size-specific instructions:
    - `movzbl` for 1-byte read (zero-extend),
    - `movl` for 4-byte read,
    - `movq` for 8-byte read.
  - Addressing uses `%%fs:%c1(%2)` with:
    - `offsetof(struct rseq_area, member)` as immediate offset,
    - `__rseq_offset` as runtime base.
- `RSEQ_GETMEM(member)` is an alias of `RSEQ_GETMEM_ONCE`.
- `IMM_MODE`
  - `__pic__` => `"nr"` (special handling for address/immediate constraints in PIC),
  - otherwise `"ir"`.
- `RSEQ_SETMEM_ONCE(member, value)`
  - Same size assertion (`1/4/8` only).
  - Uses `movb`/`movl`/`movq` stores to `%fs`-relative location.
  - Cast path uses `cast_to_integer(value)` then width cast (`uint8_t/uint32_t/uint64_t`).
  - 8-byte case uses `"er"` constraint (signed 32-bit immediate or register) due to `movq` immediate encoding limits.
- `RSEQ_SETMEM(member, value)` is an alias of `RSEQ_SETMEM_ONCE`.

### Dependencies
- Requires:
  - `struct rseq_area` definition,
  - `__rseq_offset`,
  - `cast_to_integer`,
  - `offsetof`,
  - fixed-width integer types (`uint8_t`, `uint32_t`, `uint64_t`).
- Compiler/GNU C extensions:
  - statement expressions `({ ... })`,
  - `_Static_assert`,
  - GCC-style inline asm and constraints.
- Architecture assumptions:
  - x86_64/x32 ABI semantics,
  - `%fs` TLS-like addressing.

### Integration role
This header is an architecture-specific backend for NPTL/rseq access primitives. Higher-level rseq logic can use `RSEQ_GETMEM*`/`RSEQ_SETMEM*` without duplicating per-size asm details, while preserving direct thread-local rseq-area access.

### Risks / caveats
- Strictly limited to 1/4/8-byte fields; other sizes fail at compile time.
- Correctness depends on external definitions (`__rseq_offset`, layout of `struct rseq_area`).
- Inline asm constraints (`IMM_MODE`, `"er"`) are subtle and ABI/compiler-sensitive.
- “Single-copy atomicity semantics” here are per-load/store width assumptions, not a full synchronization primitive.
- `%fs` base misconfiguration would silently target wrong memory.

### Study notes
- Compare with non-x32 and other-arch `rseq-access.h` variants to understand ABI-specific differences.
- Verify where `__rseq_offset` is initialized and how `struct rseq_area` is mapped into thread state.
- Pay attention to why PIC affects operand constraints (`IMM_MODE`) and why 64-bit store immediate handling requires `"er"`.

