# Research: sources/desktop/glib/glib/gnulib/gl_cv_func_printf_directive_f/meson.build

Source group: `group-009866-d49023850f77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/glib/gnulib/gl_cv_func_printf_directive_f/meson.build`

**Purpose**
- Probes whether the C `printf` family supports uppercase `%F` formatting (C99/POSIX behavior), storing result in `gl_cv_func_printf_directive_f`.
- Uses a runtime test when possible; otherwise falls back to OS/compiler-based guesses for cross/host-unrunnable builds.

**Important symbols / configuration**
- `printf_directive_f_test`: inline C test program compiled/run by Meson.
- `gl_cv_func_printf_directive_f`: final boolean capability flag.
- `meson.can_run_host_binaries()`: branch between real runtime probe vs heuristic guess.
- `host_system` and `cc.get_id()`: inputs for fallback matrix.
- Runtime checks validate:
  - `%F` with regular float (`"1234567.000000 33"`),
  - `%F` with infinity (`"INF"` or `"INFINITY"`),
  - `"%.F"` edge case (historical Cygwin bug guard).

**Dependencies**
- Meson build APIs (`cc.run`, string predicates, host detection).
- C standard library behavior (`sprintf`, `%F`, floating-point infinity formatting).
- Compiler identity (`msvc` / `clang-cl` special-cased on Windows).

**Integration role**
- Acts as a gnulib configure-style feature test in Meson form.
- Produces a portability capability flag that downstream build logic can use to enable/disable replacements/workarounds.

**Risks / caveats**
- Heuristic fallback can drift from real libc/compiler behavior on newer platforms.
- Solaris parsing branch uses fixed string indices (`host_system[9]`, `[10]`), which is brittle.
- Solaris condition contains a suspicious expression (`'23456789'.contains (host_system[9]) == '1'`) that looks logically inconsistent and may be a porting artifact.

**Study notes**
- This file mirrors classic Autoconf portability tests but implemented in Meson.
- Key learning point: runtime probe is authoritative; fallback table is a cross-compilation compromise and should be treated as legacy-sensitive.

