# Research: sources/base-system/grep/m4/pcre.m4

Source group: `group-003291-d83f97ed471d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/grep/m4/pcre.m4`

### Purpose
Autoconf macro `gl_FUNC_PCRE` detects and configures optional PCRE2 support (used for `grep` Perl-compatible regex mode), controlled by `--disable-perl-regexp`.

### Important symbols / configuration
- `AC_ARG_ENABLE([perl-regexp], ...)`
  - Accepts `yes|no`; default is `maybe`.
  - Invalid values trigger `AC_MSG_ERROR`.
- Exported substitution vars:
  - `PCRE_CFLAGS`
  - `PCRE_LIBS`
- Internal state:
  - `test_pcre` (`yes/no/maybe`)
  - `use_pcre` (`yes/no`)
  - cache var `pcre_cv_have_pcre2_compile`
- Defines `HAVE_LIBPCRE` when link test succeeds.

### Detection flow
1. If not explicitly disabled, tries `PKG_CHECK_MODULES([PCRE], [libpcre2-8], [], [:])` unless `PKG_CONFIG=false` or both flags already unset.
2. Runs cached link check for symbol `pcre2_compile` with:
   - `#define PCRE2_CODE_UNIT_WIDTH 8`
   - `#include <pcre2.h>`
3. If first attempt fails, falls back once to:
   - `PCRE_CFLAGS=`
   - `PCRE_LIBS=-lpcre2-8`
4. Outcomes:
   - success: `use_pcre=yes`
   - optional mode (`maybe`) failure: warning, continue without PCRE
   - required mode (`yes`) failure: configure error

### Dependencies
- Autoconf / Automake macros (`AC_DEFUN`, `AC_ARG_ENABLE`, `AC_LINK_IFELSE`, etc.)
- `pkg-config` path via `PKG_CHECK_MODULES`
- PCRE2 8-bit library and headers (`libpcre2-8`, `pcre2.h`)

### Integration role
This macro centralizes build-time capability gating for PCRE in `grep`:
- propagates compiler/linker flags into generated build files (`AC_SUBST`)
- sets compile-time feature macro (`HAVE_LIBPCRE`)
- ensures graceful degradation when PCRE is optional

### Risks / edge cases
- Fallback assumes `-lpcre2-8` is sufficient; nonstandard install paths may still fail.
- Uses symbol link-test, not runtime checks; ABI/runtime mismatches are not caught here.
- Behavior depends on `pkg-config` availability and environment overrides (`PCRE_CFLAGS`, `PCRE_LIBS`).

### Study notes
- Good example of “optional feature with strict/lenient modes” (`yes` vs `maybe`).
- Shows robust configure practice: cache check + temporary `CFLAGS/LIBS` save/restore + fallback probing.
- `HAVE_LIBPCRE` naming reflects historical PCRE support while implementation targets PCRE2.

