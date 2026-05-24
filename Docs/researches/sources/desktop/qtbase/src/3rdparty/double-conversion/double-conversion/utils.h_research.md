# Research: sources/desktop/qtbase/src/3rdparty/double-conversion/double-conversion/utils.h

Source group: `group-013891-cb6de76911f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [utils.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/3rdparty/double-conversion/double-conversion/utils.h)

- **Purpose**: Core portability/safety utility header for `double-conversion`; centralizes compiler/arch feature macros, fixed-width type fallbacks, lightweight container/string helpers, and bit reinterpretation helpers used across numeric conversion code.
- **Important symbols/configuration**:
  - `DOUBLE_CONVERSION_*` macro suite: `ASSERT`, `UNIMPLEMENTED`, `UNREACHABLE`, `NO_RETURN`, `UNUSED`, `STACK_UNINITIALIZED`, `NULLPTR`.
  - Backward-compat switch: `DOUBLE_CONVERSION_NON_PREFIXED_MACROS` exposes legacy unprefixed macro names.
  - Arch gate: `DOUBLE_CONVERSION_CORRECT_DOUBLE_OPERATIONS` is set/unset via large target-arch preprocessor matrix; unknown targets trigger `#error`.
  - Utility macros: `DOUBLE_CONVERSION_UINT64_2PART_C`, `DOUBLE_CONVERSION_ARRAY_SIZE`, copy/constructor-disabling macros.
  - Core helpers in namespace: `StrLength`, `Vector<T>`, `StringBuilder`, `BitCast` overloads.
- **Dependencies**: C headers (`cstdlib`, `cstring`, `cassert`, `stdint.h` except custom Win32 typedef branch); compiler attributes (`__attribute__`, `__declspec`), target macros, and C++ version macros.
- **Integration role**: Foundational header likely included broadly in the third-party library; enforces consistent behavior across compilers/architectures and supplies common primitives for dtoa/strtod internals without STL-heavy dependencies.
- **Risks / sharp edges**:
  - Bounds/invariant checks rely on `assert`; release builds can bypass safety checks if callers misuse `Vector`/`StringBuilder`.
  - `StringBuilder` requires explicit capacity discipline (`position_ + n < length` for writes + final NUL); misuse can overflow in non-assert builds.
  - `SubVector` forbids empty ranges (`from < to`), which may surprise callers expecting `[from, from)` support.
  - Architecture detection can fail hard on new/unsupported targets due to `#error`.
  - Enabling unprefixed macros increases macro-collision risk in large projects.
  - `BitCast` uses `memmove`-based type punning; size-safe but still representation-dependent semantics.
- **Study notes**:
  - Trace where `DOUBLE_CONVERSION_CORRECT_DOUBLE_OPERATIONS` is consumed to understand x87/rounding-sensitive algorithm branches.
  - Review call sites of `StringBuilder` for capacity proofs, since correctness depends on caller-side bounds planning.
  - Compare `BitCast` usage patterns with modern `std::bit_cast` intent (this file keeps pre-C++20 portability behavior).

