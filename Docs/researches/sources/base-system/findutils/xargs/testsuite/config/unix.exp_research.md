# Research: sources/base-system/findutils/xargs/testsuite/config/unix.exp

Source group: `group-002099-1dfdd8fdfe45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/findutils/xargs/testsuite/config/unix.exp`

### Purpose
DejaGNU/Tcl test harness support file for GNU `xargs` tests on Unix-like systems. It locates the test binary, sets shared test globals, defines reusable runner procedures, validates exit/output behavior, and cleans temporary artifacts.

### Important Symbols / Configuration
- `env(GNU_FINDUTILS_FD_LEAK_CHECK)="1"`: enables fd-leak checking behavior expected by the test environment.
- `XARGS`: absolute path to `xargs` under test, resolved via `findfile` and `transform`.
- `XARGSFLAGS`: optional global extra flags (defaults to empty).
- `xargs_version`: prints first line of `xargs --version`.
- `xargs_start passfail options {infile ""} {errh ""} {command ""}`:
  - Core execution/verification routine used by individual tests.
  - Maps `passfail` to expected exit code (`p*` => 0, `f*` => 1, numeric allowed).
  - Resolves input fixture from `../inputs/`.
  - Writes runtime outputs to `xargs.out` and `xargs.err`.
  - Compares against expected `.xo` (stdout) and optional `.xe` (stderr).
  - Normalizes stderr prefixes via `sed -i s/^.*xargs:/xargs:/ xargs.err`.
- `xargs_exit`: final cleanup (`xargs.out`, `xargs.err`).

### Dependencies
- DejaGNU/Tcl runtime functions: `verbose`, `which`, `findfile`, `transform`, `clone_output`, `send_log`, `send_user`, `pass`, `fail`, `warning`.
- External Unix tools invoked through `exec`: `rm`, `cat`, `cmp`, `diff`, `sed`.
- Filesystem conventions:
  - expected outputs adjacent to test script (`.xo`, `.xe`)
  - optional inputs under sibling `inputs/` directory.

### Integration Role
This file is the shared execution backend for the `xargs` testsuite. Individual `.exp` tests call `xargs_start`, while DejaGNU calls `xargs_version` and `xargs_exit` lifecycle hooks. It centralizes process spawning, result normalization, and pass/fail reporting.

### Risks / Fragility
- `sed -i` behavior can differ across platforms; this assumes in-place edit support without backup suffix handling issues.
- Shell-style redirection is embedded in command strings passed to `exec`; correctness depends on Tcl exec parsing and environment behavior.
- Temporary files (`xargs.out`, `xargs.err`) are shared names in current working dir; concurrent/parallel test execution could collide.
- Exit-code logic treats `f*` as expected code `1`; tests expecting other nonzero codes must pass numeric values explicitly.

### Study Notes
- `passfail` parsing is a key contract for test authors; mislabeling changes expected status semantics.
- Stderr normalization (`^.*xargs:` → `xargs:`) intentionally strips path/program-prefix variability before comparison.
- Output checks are strict: if no golden file exists, output must be empty.
- Initial binary existence checks are duplicated (early `objfile/path` check and later `findfile` absolute-path check), reflecting defensive setup validation.

