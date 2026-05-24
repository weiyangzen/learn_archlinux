## Chunk Notes: `sources/desktop/qtbase/src/testlib/3rdparty/valgrind/valgrind_p.h` (partial)

### Purpose
- Embedded Valgrind client header (guarded as `__VALGRIND_H`) that lets normal client code issue Valgrind requests and build wrapper/replacement hooks.
- Designed to compile/run both under and outside Valgrind; outside Valgrind it falls back to default-return behavior or can be compiled out with `NVALGRIND`.

### Important symbols and configuration
- Version macros: `__VALGRIND_MAJOR__ = 3`, `__VALGRIND_MINOR__ = 25`.
- Platform detection macros: `PLAT_*` for many OS/arch pairs (x86/amd64/ppc/arm/arm64/s390x/mips/nanomips/riscv64 across Linux/FreeBSD/Darwin/Solaris/Windows variants).
- Core request macros:
  - `VALGRIND_DO_CLIENT_REQUEST_EXPR`
  - `VALGRIND_DO_CLIENT_REQUEST`
  - `VALGRIND_DO_CLIENT_REQUEST_STMT`
- Wrapper/replacement naming helpers:
  - `I_WRAP_SONAME_FNNAME_ZU/ZZ`
  - `I_REPLACE_SONAME_FNNAME_ZU/ZZ`
  - `VALGRIND_GET_ORIG_FN`
- Function-call wrapper families:
  - `CALL_FN_W_*` and `CALL_FN_v_*` for varied arities (seen up to `12W` in this chunk).
- Per-arch `OrigFn` carries call target metadata (`nraddr`; plus `r2` TOC pointer on ppc64).

### Dependencies
- Requires compiler inline assembly support and architecture-specific register constraints.
- Uses compiler predefined macros for platform selection.
- Uses `stdarg.h`; relies on GNU extensions in many branches (`__extension__`, asm dialect, GCC-style constraints).
- Some branches explicitly require/compiler-limit behavior (`_MSC_VER`, GCC DWARF CFI support, etc.).

### Integration role
- Acts as the ABI bridge between user/test code and Valgrind’s JIT-recognized “magic instruction” sequences.
- Supports two major integration paths:
  - Client requests (tool control/queries).
  - No-redirection wrapper calls (interposition while still reaching original functions reliably).
- In this repo, it sits under Qt’s third-party Valgrind testlib area, so it is infrastructure for tooling-aware tests/instrumented paths rather than core Qt logic.

### Risks and maintenance concerns
- Highly fragile, architecture-specific inline asm; small edits can break correctness silently.
- Heavy ABI assumptions (`sizeof(unsigned long)` vs pointer width, calling convention, stack alignment/redzone behavior).
- Compiler/version sensitivity (CFI/unwinding handling on amd64, MSVC/GNU split, unsupported branches).
- Large macro duplication across architectures increases drift risk and review burden.
- Misunderstanding fallback semantics (`NVALGRIND` returning defaults) can hide logic issues in non-Valgrind runs.

### Study notes
- Read in layers:
  1. Platform selection (`PLAT_*`, `NVALGRIND` fallback).
  2. Request path (`VALGRIND_DO_CLIENT_REQUEST_*`).
  3. Wrapper path (`OrigFn`, `VALGRIND_GET_NR_CONTEXT`, `CALL_FN_*`).
- Pay special attention to:
  - Stack alignment macros per ABI.
  - Redzone/unwind handling on amd64 (`__builtin_dwarf_cfa`, CFI prologue/epilogue).
  - ppc64 TOC (`r2`) save/restore logic.
- This chunk is truncated mid-`CALL_FN_W_WWW` for arm64, so remaining arities/closing sections are not visible here.
