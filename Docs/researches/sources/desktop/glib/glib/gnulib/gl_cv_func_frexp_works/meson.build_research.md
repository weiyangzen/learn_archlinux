# Research: sources/desktop/glib/glib/gnulib/gl_cv_func_frexp_works/meson.build

Source group: `group-009862-1bcc7ea7d417`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/glib/gnulib/gl_cv_func_frexp_works/meson.build`

**Purpose**
- Meson probe that determines whether the platform `frexp()` is correct enough for GLib/gnulib use.
- Produces two config booleans:
  - `gl_cv_func_frexp_works`
  - `gl_cv_func_frexp_broken_beyond_repair`

**Important symbols / logic**
- `frexp_test` C program checks `frexp()` behavior on:
  - denormalized values (sets result bit `1`)
  - infinities (bit `2`)
  - negative zero sign-preservation (bit `4`)
  - positive zero exactness (bit `8`)
- `minus_zero` handling avoids known compiler/platform constant-folding bugs (`__hpux`, `__sgi`, `__ICC`).
- If host binaries can run: `cc.run(..., dependencies: [libm])` executes probe and inspects return code.
- “Beyond repair” heuristic is based on specific nonzero return codes (not all failures are treated equally).
- If host binaries cannot run (cross-build), fallback decisions are made from `host_system` and compiler ID (`msvc`, `clang-cl`).

**Dependencies**
- Meson compiler object `cc`, `libm`, `host_system`, `meson.can_run_host_binaries()`.
- C headers: `<float.h>`, `<math.h>`, `<string.h>` (and optionally signal/alarm headers, though `HAVE_DECL_ALARM` is hardcoded `0` here).

**Integration role**
- Feeds gnulib feature-detection layer during configure/build.
- Likely drives whether replacement/wrapper math code is enabled or whether system `frexp()` is trusted.

**Risks / caveats**
- Cross-compilation path relies on hardcoded OS/compiler heuristics; may misclassify newer or unusual targets.
- “Beyond repair” classification is return-code-pattern based and somewhat opaque; maintenance risk if test semantics change.
- `memcmp` on `double` bit patterns is intentional for signed-zero checks but depends on raw representation behavior.
- Alarm-based infinite-loop guard is disabled (`HAVE_DECL_ALARM 0`), so the legacy NeXTstep safeguard is inactive in this Meson variant.

**Study notes**
- Return code is a bitmask; decoding bits is key to understanding why some failures are considered patchable vs non-patchable.
- NetBSD/IRIX are explicitly treated as known-bad in non-runnable-host scenarios, indicating historical libc math edge-case issues.

