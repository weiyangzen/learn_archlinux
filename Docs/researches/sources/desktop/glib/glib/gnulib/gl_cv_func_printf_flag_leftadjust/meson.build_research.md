# Research: sources/desktop/glib/glib/gnulib/gl_cv_func_printf_flag_leftadjust/meson.build

Source group: `group-009870-3484de18b955`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/glib/glib/gnulib/gl_cv_func_printf_flag_leftadjust/meson.build`

**Purpose**
- Defines a Meson configure-time feature test for `gl_cv_func_printf_flag_leftadjust`.
- Verifies whether `sprintf` handles `%-*s` correctly when width is negative (left-adjust behavior per C99).

**Important symbols / configuration**
- `printf_flag_leftadjust_test`: inline C program used as probe.
- Probe condition:
  - Runs `sprintf(buf, "a%-*sc", -3, "b")`
  - Expects exact output `"ab  c"`.
- `gl_cv_func_printf_flag_leftadjust`: boolean result consumed by later build logic.
- `meson.can_run_host_binaries()`: key branch deciding runtime test vs heuristic defaults.

**Dependencies**
- Build-side:
  - Meson language/runtime (`meson`, `cc.run`, `host_system`).
- Probe-side:
  - C headers: `<stdio.h>`, `<string.h>`.
  - Host C runtime `sprintf` semantics.

**Integration role**
- This file is one gnulib portability check in GLib’s Meson flow.
- It feeds a cached capability variable (`gl_cv_*` style) used to gate compatibility paths for `printf` behavior on different platforms/toolchains.

**Risks / portability concerns**
- Cross-compilation path cannot execute probe, so it relies on hardcoded platform assumptions.
- Assumptions are broad (`windows => true`, fallback `else => true`) and may hide libc/toolchain-specific edge cases.
- `host_system.startswith('hpux11')` vs `startswith('hpux')` implies known HP-UX version split; future/variant identifiers could bypass intended branching.

**Study notes**
- This is a classic gnulib-style runtime conformance test migrated into Meson.
- The specific bug class: negative width should imply left adjustment and must not cancel `-` formatting behavior.
- If debugging formatting bugs, inspect where `gl_cv_func_printf_flag_leftadjust` is later consumed (e.g., generated config headers or conditional source paths).

