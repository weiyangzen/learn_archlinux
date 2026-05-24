# Research: sources/multimedia/ffmpeg/compat/djgpp/math.h

Source group: `group-023271-8c3cd12424f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/compat/djgpp/math.c`

- **Purpose**: DJGPP compatibility implementation for math functions that may be missing in that libc (`fmin/fmax` families plus `fmodl/scalbnl/copysignl`).
- **Important symbols/configuration**:
  - `FUN(name, type, op)` macro generates `fmin`, `fmax`, `fminf`, `fmaxf`.
  - NaN handling is explicit via `fpclassify(...) == FP_NAN`.
  - `fmodl`, `scalbnl`, `copysignl` are thin wrappers calling `fmod`, `scalbn`, `copysign`.
- **Dependencies**:
  - `<math.h>` APIs/macros: `fpclassify`, `FP_NAN`, `fmod`, `scalbn`, `copysign`.
  - Assumes these base double-precision functions exist even if long-double variants do not.
- **Integration role**:
  - Portability shim in `compat/djgpp`: lets FFmpeg code compile/link on DJGPP without changing higher-level math call sites.
- **Risks / behavioral gaps**:
  - `fmin/fmax` semantics are simplified and order-dependent for signed zeros (`+0`/`-0`), unlike strict C99 behavior.
  - No IEEE exception/signaling-NaN nuance handling.
  - `long double` wrappers may lose precision if `long double` is wider than `double` on target.
- **Study notes**:
  - Verify whether DJGPP `long double` width makes wrapper precision loss relevant.
  - If numeric bit-exactness matters, audit callers that depend on strict `fmin/fmax` edge semantics.

## `sources/multimedia/ffmpeg/compat/djgpp/math.h`

- **Purpose**: Header-side declarations for the DJGPP math compatibility functions implemented in `math.c`.
- **Important symbols/configuration**:
  - Declares: `fmin`, `fmax`, `fminf`, `fmaxf`, `fmodl`, `scalbnl`, `copysignl`.
  - No feature-test macros or conditional guards shown in this snippet.
- **Dependencies**:
  - Depends on matching definitions in `compat/djgpp/math.c` and include-path precedence so these prototypes are visible where needed.
- **Integration role**:
  - Provides compile-time function signatures to satisfy builds on platforms missing these libc declarations.
- **Risks**:
  - If system headers also declare/define these with different linkage/attributes, potential declaration conflicts.
  - Lack of include guards in snippet implies guarding may be done externally; confirm include discipline.
- **Study notes**:
  - Check where this header is injected in DJGPP builds (compiler include order / compat include strategy).

