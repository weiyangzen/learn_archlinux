# Research: sources/arch-packaging/pacman/test/pacman/pmtest.py

## Purpose
Per-test execution engine: loads testcase script, builds synthetic pacman root, runs pacman (optionally under wrappers), and evaluates rules.

## Important symbols/config
- Constructor seeds pacman command with:
  - `--noconfirm`, `--config`, `--root`, `--dbpath`, `--hookdir`, `--cachedir`.
- Test data plumbing methods:
  - `addpkg2db`, `addpkg`, `findpkg`, `addrule`, `add_hook`, `add_script`, `add_simple_http_server`.
- `load()`:
  - resets state (`db`, filesystem, rules, env, expected failure flags).
  - executes testcase Python file via `exec` with `pmpkg` available.
- `generate(pacman)`:
  - rebuilds root tree and key dirs
  - copies `/bin/sh` and `ldconfig.stub`
  - writes `pacman.conf` via `util.mkcfgfile`
  - creates package archives and sync/local DB artifacts
  - populates filesystem and installs local DB packages
  - captures snapshots needed by rules
- `run(pacman)`:
  - optional wrappers: `fakechroot`, `fakeroot`, `gdb`, `valgrind`
  - resolves pacman executable from override or bindirs
  - logs output to `var/log/pactest.log` unless disabled
  - sets deterministic locale `LC_ALL=C`
  - starts/stops embedded HTTP servers around subprocess execution
  - checks stale lock/core indicators
- `check()` emits TAP assertions per rule.

## Dependencies
- Internal: `pmrule`, `pmserve`, `pmdb`, `pmfile`, `tap`, `util`.
- Standard: `subprocess`, `threading`, `time`, `shutil`, `shlex`, `os`, `stat`.
- External tools at runtime: `pacman`, optionally `fakechroot`, `fakeroot`, `libtool`, `gdb`, `valgrind`.

## Integration role
- Central orchestration node connecting test DSL scripts, fixture builders, process execution, and assertion reporting.

## Risks
- `exec`-based testcase loading is powerful but unsafe for untrusted inputs.
- Environment emulation uses host `/bin/sh` copy and stubs, so behavior can diverge from real system interactions.
- Wrapper-tool availability affects behavior; missing fakechroot/fakeroot only warns.

## Study notes
- Strongly deterministic design: fixed file mtimes for created files and locale forcing reduce flaky comparisons.
