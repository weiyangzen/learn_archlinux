# Research: `sources/base-system/acl/m4/visibility_hidden.m4`

## Purpose
Provides `AC_FUNC_GCC_VISIBILITY`, an Autoconf macro that detects compiler support for ELF visibility attributes and configures symbol export behavior.

## Important Symbols / Config
- `AC_FUNC_GCC_VISIBILITY`: main macro entrypoint.
- Cache variable `libc_cv_visibility_attribute`: stores detection result.
- Probe source declares:
  - `foo __attribute__ ((visibility ("hidden")))`
  - `bar __attribute__ ((visibility ("protected")))`
- Success path:
  - `AC_DEFINE(HAVE_VISIBILITY_ATTRIBUTE, ...)`
  - `AC_DEFINE(EXPORT, [__attribute__ ((visibility ("default"))) extern], ...)`
  - appends `-fvisibility=hidden` to `CFLAGS`.
- Fallback path defines `EXPORT` as plain `extern`.

## Dependencies
- Autoconf cache/check framework.
- C compiler available as `${CC-cc}`.
- Shell utilities: `grep`, `rm`.
- Compiler must emit recognizable assembly directives (`.hidden`, `.protected`) for the grep checks.

## Integration Role
- Enables hidden-by-default symbol visibility while preserving explicit API exports via `EXPORT`.
- Supports smaller symbol tables and cleaner ABI boundaries for shared libraries.
- Gives portable fallback when visibility attributes are not supported.

## Risks
- Detection logic depends on assembly text patterns and may be fragile with atypical toolchains/assemblers.
- Mutating global `CFLAGS` in configure can interact with caller-provided flags.
- Uses older Autoconf idioms and may need updates for strict modern toolchains.

## Study Notes
- The macro checks both `hidden` and `protected`, then uses `default` for exported APIs.
- This is an ABI-surface control mechanism, not just a warning/optimization flag.
- Caching avoids repeating compile tests across configure reruns.
