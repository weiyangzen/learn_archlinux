# Research: `sources/base-system/bash/aclocal.m4`

## Purpose
`aclocal.m4` defines Bash-specific Autoconf macros used by `configure` to detect platform behavior, libc quirks, headers, types, signal/job-control semantics, readline versioning, multibyte support, and fallback-object selection.

## Important symbols/config
- Core helper macros: `BASH_CHECK_TYPE`, `BASH_CHECK_DECL`, `BASH_HEADER_INTTYPES`.
- Runtime feature probes: `BASH_FUNC_POSIX_SETJMP`, `BASH_SYS_SIGNAL_VINTAGE`, `BASH_CHECK_WCONTINUED`, `BASH_CHECK_RTSIGS`, `BASH_FUNC_DUP2_CLOEXEC_CHECK`.
- Library/OS probes: `BASH_CHECK_LIB_TERMCAP`, `BASH_CHECK_LIB_SOCKET`, `BASH_FUNC_GETHOSTBYNAME`.
- Compatibility/fallback toggles: `SIGLIST_O`, `GETCWD_BROKEN`, `UNUSABLE_RT_SIGNALS`, `WEXITSTATUS_OFFSET`, `FNMATCH_EQUIV_FALLBACK`.
- I18N/wide-char checks: `BASH_CHECK_MULTIBYTE`, `RL_LIB_READLINE_VERSION`.

## Dependencies
- Autoconf/Automake primitives (`AC_DEFUN`, `AC_RUN_IFELSE`, `AC_CACHE_VAL`, `AC_CHECK_*`, `AM_*`).
- Compile-time headers and runtime programs on target host during configure.
- `config.h` generation and optional `AC_LIBOBJ(...)` replacements (`getcwd`, `strchrnul`, etc.).

## Integration role
This file is the portability decision engine for Bash build-time behavior. Macros here gate C source paths throughout the project (signals, arrays, I/O, libc workarounds, and multibyte behavior), and determine when Bash links bundled compatibility objects.

## Risks
- Heavy use of `AC_RUN_IFELSE`: cross-compilation often forces defaults; incorrect defaults can misconfigure target behavior.
- Some tests rely on host filesystem/runtime layout (`/dev/fd`, locale names); container/minimal images may skew detection.
- Macro sprawl raises maintenance cost; changing one probe can ripple into many `#if` paths.

## Study notes
- Read together with generated `configure` and `config.h.in` to map probe result -> C preprocessor symbols.
- Prioritize understanding signal/job-control and multibyte probes; these drive many subtle runtime branches.
