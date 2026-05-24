# Research: sources/desktop/glib/glib/gnulib/gl_cv_func_frexpl_works/meson.build

Source group: `group-009863-ec81e76d1700`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/desktop/glib/glib/gnulib/gl_cv_func_frexpl_works/meson.build](/home/sansha/Github/learn_archlinux/sources/desktop/glib/glib/gnulib/gl_cv_func_frexpl_works/meson.build)

**Purpose**
- Defines a Meson feature test for `frexpl` correctness and declaration behavior, then stores results in `gl_cv_*` variables.

**Important symbols / configuration**
- `frexpl_test`: embedded C program that validates `frexpl` across cases:
  - finite (`16.0L`, `1.01L`)
  - large magnitudes (loop until overflow behavior boundary)
  - denormals (`LDBL_MIN_EXP` path)
  - infinity handling
- Platform/header overrides for `LDBL_MIN_EXP` on specific targets (`__i386__` + BSD/BeOS, AIX PPC, IRIX/SGI).
- Output flags:
  - `gl_cv_func_frexpl_works`
  - `gl_cv_func_frexpl_broken_beyond_repair`
  - `gl_cv_func_frexpl_decl` (from re-declaration compile test)

**Dependencies**
- Meson compiler object `cc`
- `meson.can_run_host_binaries()` (runtime vs cross fallback)
- math library dependency `libm`
- Meson host identifier `host_system`

**Integration role**
- Acts as a configure-time capability gate: determines whether system `frexpl` is usable and whether its prototype can be re-listed.
- Supplies `gl_cv_*` booleans for later build decisions (e.g., whether to trust system function vs workaround/replacement logic).

**Risks / oddities**
- `gl_cv_func_frexpl_broken_beyond_repair` is first set from `not gl_cv_func_frexpl_works` but then overwritten unconditionally by `if (rc == 16) ... else ...`; this means even `rc == 0` ends as `true`. That looks logically inconsistent within this file.
- Cross-compile fallback is heuristic by OS name (`aix`, `beos`, `irix`, `windows`), so unknown/changed platform behavior may be misclassified.
- `rc == 16` special case encodes a very specific failure mode (infinity test bit), which may not generalize if compiler/libm changes return-code patterns.

**Study notes**
- Return code bits map to specific test failures (`1,2,4,8,16`), so diagnostics can be interpreted without rerunning under debugger.
- The `frexpl_test_decl` compile probe (`TEST_FREXPL_DECL`) specifically checks if redeclaring `frexpl` is accepted by headers/toolchain.

