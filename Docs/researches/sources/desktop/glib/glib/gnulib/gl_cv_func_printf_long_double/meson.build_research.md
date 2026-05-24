# Research: sources/desktop/glib/glib/gnulib/gl_cv_func_printf_long_double/meson.build

Source group: `group-009874-701aa1c12dce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/glib/glib/gnulib/gl_cv_func_printf_long_double/meson.build`

**Purpose**
- Defines a Meson configure-time capability check: whether `printf`-family formatting correctly supports `long double` with `%L` specifiers (`%Lf`, `%Le`, `%Lg`).
- Produces boolean result `gl_cv_func_printf_long_double`, mirroring gnulib/autoconf-style feature probes.

**Important symbols / configuration**
- `printf_long_double_test`: inline C test program that:
  - Calls `sprintf` with `1.75L` and `%Lf/%Le/%Lg`.
  - Validates exact output via `strcmp`.
  - Returns bitmask errors (`1`, `2`, `4`) per failed format check.
- `meson.can_run_host_binaries()`:
  - If true, performs `cc.run(...)` and sets:
    - `gl_cv_func_printf_long_double = run_result.compiled() and run_result.returncode() == 0`.
- Cross/guess branch (cannot run host binaries):
  - `beos*` => `false`.
  - `windows` => `true` for `msvc`/`clang-cl`, else `false` (mingw guess).
  - other hosts => `true`.

**Dependencies**
- Meson build APIs: `cc.run`, `cc.get_id`, `host_system`, `meson.can_run_host_binaries`.
- C runtime behavior of `sprintf` and floating-point formatting.
- Host/compiler identity for fallback heuristics in cross builds.

**Integration role**
- Acts as a low-level portability gate in gnulib-in-GLib configuration.
- Downstream build logic can use `gl_cv_func_printf_long_double` to enable native behavior or activate replacements/workarounds for broken `printf` implementations.

**Risks / caveats**
- Exact-string comparison is locale-sensitive (`LC_NUMERIC` decimal separator) and assumes C-locale style output.
- Cross-build guesses may be wrong for nonstandard libc/compiler combinations.
- Test checks specific formatting outputs, not full `printf` conformance or edge cases (rounding modes, NaN/Inf, precision variants).

**Study notes**
- This is a classic “compile+run probe with heuristic fallback” portability pattern.
- Error-bit return design helps diagnose which specific format variant failed, though Meson currently reduces it to pass/fail.
- Windows handling encodes a known split: MSVC-family expected support vs mingw-family uncertainty/limitations.

