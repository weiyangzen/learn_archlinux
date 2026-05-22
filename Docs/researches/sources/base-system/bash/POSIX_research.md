# Research: sources/base-system/bash/POSIX

## Purpose
Defines Bash’s relationship to POSIX and documents exact behavior deltas in Bash POSIX mode. It is the authoritative in-tree explanation of how `--posix`, `set -o posix`, or invoking as `sh` changes shell semantics.

## Important Symbols and Config
- Mode entry points: `--posix`, `set -o posix`, invocation as `sh`.
- Environment marker: `POSIXLY_CORRECT` is ensured in POSIX mode.
- Enumerates 75 concrete behavior changes, covering:
  - startup files and alias expansion timing,
  - parsing/expansion/quoting differences,
  - command lookup precedence,
  - job control notification format/timing,
  - fatal-error/exit semantics in non-interactive shells,
  - builtin behavior (`cd`, `echo`, `fc`, `kill`, `printf`, `read`, `set`, `test`, `trap`, `ulimit`, `unset`, `wait`, etc.).
- Additional “not fully default even in POSIX mode” notes include IFS multibyte handling, `fc` editor fallback behavior, and `xpg_echo` requirement for fully conformant `echo`.
- Build-time strictness switch: `--enable-strict-posix-default`.

## Dependencies
- Semantic dependency on POSIX Shell and Utilities specification (document points to current Open Group publication).
- Runtime dependency on shell options implied by POSIX mode (`inherit_errexit`, `shift_verbose`, `interactive_comments`).

## Integration Role
- Serves as compatibility contract for script portability analysis.
- Critical reference for debugging “works in bash default, fails in sh/posix mode” issues.
- Bridges normative standard requirements to practical Bash behavior switches.

## Risks
- POSIX mode is broad and can change failure modes (especially non-interactive exits) in scripts unexpectedly.
- Teams may assume `sh` behaves like default Bash; this document shows many nontrivial divergences.
- Some behaviors remain intentionally non-identical to strict POSIX defaults unless extra options/build flags are used.

## Study Notes
- For scripting reliability, map each script dependency (expansion, `read`, `trap`, `unset`, `command`, etc.) against the numbered list.
- Validate CI and production shells for invocation name (`bash` vs `sh`) and option state to avoid hidden semantic drift.
