# Research: sources/base-system/btrfs-progs/config/ax_gcc_builtin.m4

## Purpose
Defines `AX_GCC_BUILTIN`, an Autoconf macro that checks whether a specific GCC-style builtin is supported by the active compiler and conditionally defines `HAVE_<BUILTIN>`.

## Important Symbols and Config
- `AC_DEFUN([AX_GCC_BUILTIN], ...)`: macro entrypoint.
- Cache key: `ax_cv_have_<builtin>` via `AS_VAR_PUSHDEF`.
- Detection mechanism:
  - Uses `AC_LINK_IFELSE(AC_LANG_PROGRAM(...))`.
  - `m4_case` maps known builtins to argument forms that compile/link cleanly (for example `__builtin_expect(0,0)`, overflow builtins with typed pointer out-param).
  - Unknown builtin falls back to empty-arg call and emits `m4_warn([syntax], ...)`.
- On success:
  - Emits `AC_DEFINE_UNQUOTED(AS_TR_CPP(HAVE_$1), 1, ...)`.
  - Example macro shape can include multiple underscores (`HAVE___BUILTIN_EXPECT`).

## Dependencies
- Autoconf/M4: `AC_DEFUN`, `AC_CACHE_CHECK`, `AC_LINK_IFELSE`, `AC_LANG_PROGRAM`, `m4_case`, `m4_warn`, `AS_VAR_*`, `AS_TR_CPP`, `AC_DEFINE_UNQUOTED`.
- Compiler and linker support for GCC-compatible builtins.

## Integration Role
- Centralizes compiler intrinsic capability gating for low-level performance and safety code paths.
- Allows C source to branch on generated `HAVE_*` preprocessor symbols instead of compiler-specific version heuristics.
- Important for portability across GCC/Clang and toolchains with partial builtin coverage.

## Risks and Caveats
- Unknown builtins use generic empty-call probe and may produce false negatives/positives depending on signature.
- Link-based probing may fail for reasons unrelated to builtin presence (toolchain/link flags), which can under-report support.
- Builtin semantics can differ across compilers even when probe compiles; this macro checks availability, not behavioral equivalence.

## Study Notes
- The long `m4_case` table is the core asset: each builtin requires a signature-aware invocation.
- Pattern can be extended safely by adding exact argument templates for new intrinsics.
