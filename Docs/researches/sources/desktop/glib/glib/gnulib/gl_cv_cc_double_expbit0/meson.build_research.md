# Research: sources/desktop/glib/glib/gnulib/gl_cv_cc_double_expbit0/meson.build

Source group: `group-009861-25077482ce6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/glib/glib/gnulib/gl_cv_cc_double_expbit0/meson.build`

**Purpose**
- Detects where the first exponent bit of C `double` is located (`word index` / `bit index`) for the target compiler/platform.
- Provides configure-time cache-style values used by gnulib/GLib portability logic.

**Important symbols / configuration**
- `double_exponent_test`: inline C probe program that:
  - Reinterprets `double` as `unsigned int[]` via `union`.
  - OR/AND-combines bit patterns from `0.25, 0.5, 1.0, 2.0, 4.0` to isolate changing exponent bits.
  - Prints `<word>/<bit>` or `-1/-1` if ambiguous/undetectable.
- `gl_cv_cc_double_expbit0_word`, `gl_cv_cc_double_expbit0_bit`: initialized to `-1`, then filled from probe output when valid.
- `meson.can_run_host_binaries()`: gates runtime probing vs cross-build fallback.
- Cross-build fallback:
  - For non-ARM (no `arm/__arm/__arm__` defines), assumes exponent bit offset `20`.
  - Chooses word `0` on big-endian hosts, `1` on little-endian hosts.

**Dependencies**
- Meson compiler object `cc` (`run`, `get_define`), `host_machine.endian()`.
- Standard C headers in probe: `float.h`, `stddef.h`, `stdio.h`, `string.h`.

**Integration role**
- Acts as a low-level architecture/ABI feature probe in gnulib’s Meson config layer.
- Output likely feeds generated config headers/macros that control floating-point bit-manipulation code paths.

**Risks / edge cases**
- Union type-punning and `unsigned int` word slicing rely on implementation behavior and integer word assumptions.
- Probe can return `-1/-1` on unusual `double` formats or if multiple words appear to carry exponent variation.
- Cross-compile fallback is heuristic; ARM mixed FPA/VFP format caveat is explicitly called out and not fully resolved.
- `cc.get_define('arm')` may vary by toolchain behavior; missed defines could misclassify target.

**Study notes**
- This is a Meson translation of classic Autoconf-style `gl_cv_*` detection patterns.
- Key outcome is not exponent width, but exact storage position, which is needed for portable bit-level float helpers.
- Useful follow-up: trace where `gl_cv_cc_double_expbit0_*` is consumed in adjacent gnulib Meson/config headers to understand downstream behavior when values remain `-1`.

