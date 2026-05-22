# Research: sources/base-system/btrfs-progs/config/ax_check_define.m4

## Purpose
Provides macros to test whether preprocessor defines exist, both globally and within a specific header, plus a helper `AX_CHECK_FUNC` variant for function link checks.

## Important Symbols and Config
- Aliases:
  - `AU_ALIAS([AC_CHECK_DEFINED], [AC_CHECK_DEFINE])`
  - `AU_ALIAS([AX_CHECK_DEFINED], [AX_CHECK_DEFINE])`
- `AC_CHECK_DEFINE(symbol, [if-found], [if-not])`:
  - Cache key `ac_cv_defined_<symbol>`.
  - Compiles snippet using `#ifdef <symbol>` and intentionally invalid token `choke me` in false branch to force failure.
- `AX_CHECK_DEFINE(includes, symbol, [if-found], [if-not])`:
  - Same check, but prepends `#include <includes>`.
  - Cache key `ac_cv_defined_<symbol>_<includes>`.
- `AX_CHECK_FUNC(includes, func, [if-found], [if-not])`:
  - Link-time function availability check using `AC_LINK_IFELSE` and function pointer comparison pattern.

## Dependencies
- Autoconf constructs: `AC_DEFUN`, `AU_ALIAS`, `AC_CACHE_CHECK`, `AC_COMPILE_IFELSE`, `AC_LINK_IFELSE`, `AS_VAR_*`, `AS_IF`.
- C compiler/linker behavior for probe success/failure.

## Integration Role
- Supplements standard configure checks where projects need macro presence rather than symbol/function declarations alone.
- Useful in portability layers to gate feature macros (`_GNU_SOURCE`, `_XOPEN_SOURCE`, libc feature toggles).
- Header-specific variant helps model platform differences where defines are exposed only after include ordering.

## Risks and Caveats
- Probe quality depends on include correctness (`AX_CHECK_DEFINE` takes a single include token and does not manage complex include stacks).
- `AX_CHECK_FUNC` duplicates behavior similar to standard function checks; maintaining both may cause inconsistency if used interchangeably.
- Cache keys include raw include/symbol tokens; unusual token formatting can complicate cached result inspection.

## Study Notes
- Uses classic “intentional compile error in else branch” method for macro detection.
- Distinguishes compile-time macro visibility from link-time function availability in one file.
