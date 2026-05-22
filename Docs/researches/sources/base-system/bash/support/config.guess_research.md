# Research: sources/base-system/bash/support/config.guess

## Purpose
GNU config helper that guesses canonical build system triplet from host environment (`uname`, compiler probes, platform heuristics).

## Important symbols/config
- Version marker: `timestamp='2024-07-27'`.
- CLI: `--help`, `--version`, `--time-stamp`.
- Core probes:
  - `UNAME_MACHINE/RELEASE/SYSTEM/VERSION`
  - `set_cc_for_build()` chooses compiler and secure tempdir.
  - Linux libc detection via preprocessor (`__GLIBC__`, `__UCLIBC__`, etc.) + `ldd` musl heuristic.
- Massive `case` dispatch mapping many OS/CPU combos to canonical tuples.
- Fallback compiles `dummy.c` for otherwise-unrecognized systems.

## Dependencies
- POSIX shell plus common tools (`uname`, `sed`, `grep`, `awk`, compiler if available).
- May call system-specific tools (`hostinfo`, `oslevel`, `lsattr`, etc.) conditionally.

## Integration role
Feeds Autoconf configure machinery with normalized build/host IDs, impacting compiler flags, ABI assumptions, and platform-specific code paths.

## Risks
- Heuristic-heavy; stale script versions can mis-detect new platforms/ABIs.
- Behavior can differ with/without compiler installed.
- Large compatibility matrix is hard to regression-test exhaustively.

## Study notes
- Do not hand-edit for package-local quirks; upstream sync from GNU config is standard practice.
- Pair with `config.sub` updates to avoid mismatched guess/canonicalize behavior.
