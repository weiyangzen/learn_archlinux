# Research: sources/base-system/attr/m4/visibility_hidden.m4

## Purpose
This file defines an Autoconf macro, `AC_FUNC_GCC_VISIBILITY`, that detects whether the active C compiler supports GCC-style symbol visibility attributes (`hidden`, `protected`, and `default`). It then configures preprocessor symbols and compiler flags so the project can hide non-API symbols by default.

## Important Symbols and Configuration
- `AC_DEFUN([AC_FUNC_GCC_VISIBILITY], [...])`: registers the reusable configure-time macro.
- `AC_CACHE_CHECK(..., libc_cv_visibility_attribute, ...)`: caches probe result to avoid recompiling on repeated configure runs.
- Test source (`conftest.c`): declares
  - `foo` with `__attribute__((visibility("hidden")))`
  - `bar` with `__attribute__((visibility("protected")))`
- Probe compile command: `${CC-cc} -Werror -S conftest.c -o conftest.s`.
  - Uses `-S` to emit assembly and `-Werror` to make warnings fail the probe.
- Assembly verification:
  - `grep '\.hidden.*foo' conftest.s`
  - `grep '\.protected.*bar' conftest.s`
- If supported:
  - `AC_DEFINE(HAVE_VISIBILITY_ATTRIBUTE, [], ...)`
  - `AC_DEFINE(EXPORT, [__attribute__ ((visibility ("default"))) extern], ...)`
  - `CFLAGS="${CFLAGS} -fvisibility=hidden"`
- If unsupported:
  - `AC_DEFINE(EXPORT, [extern], ...)`

## Dependencies
- Autoconf/M4 (`AC_DEFUN`, `AC_CACHE_CHECK`, `AC_DEFINE`).
- A C compiler compatible with `${CC-cc}` invocation.
- Build tools/utilities available during configure:
  - compiler driver
  - `grep`
  - shell file operations (`rm`, redirection)

## Integration Role
- This macro is part of the configure-time feature detection layer for the `attr` source tree.
- It creates a consistent API-export contract via the `EXPORT` macro in generated configuration headers.
- It hardens symbol boundaries by appending `-fvisibility=hidden` globally when supported, reducing exported ABI surface and helping shared-library hygiene.

## Risks and Caveats
- Probe reliability depends on assembly text patterns; non-GNU assemblers or unusual compiler output formats may cause false negatives.
- Appending directly to `CFLAGS` can interact with caller-provided flags ordering.
- For toolchains that partially support visibility attributes, strict `-Werror` may reject otherwise workable builds.
- Uses cache variable name `libc_cv_visibility_attribute`; cross-project reuse could be confusing if copied without namespace review.

## Study Notes
- `EXPORT` is the key abstraction for public symbols; inspect downstream headers/sources for `EXPORT` usage to understand ABI exposure policy.
- The macro simultaneously checks language support and backend emission (`.hidden`/`.protected`), making it stricter than syntax-only probes.
- Cleanup removes only `conftest.[cs]`; generated artifacts outside this pattern are not expected from the current command path.
