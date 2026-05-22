# Research: sources/arch-packaging/pacman/test/pacman/pmenv.py

## Purpose
Top-level test session orchestrator: maintains shared runtime config and executes testcase files through `pmtest`.

## Important symbols/config
- Class `pmenv` with main state:
  - `root` absolute path
  - `pacman` runtime options (`bin`, `bindir`, `debug`, `gdb`, `valgrind`, `nolog`)
  - capability switches in `config` (`gpg`, `nls`, `curl`)
  - `testcases` list
- Methods:
  - `addtest(path)`: validates file existence and queues testcase.
  - `run()`: for each testcase instantiate `pmtest.pmtest`, `load()`, conditionally skip all, else generate/run/check as TAP subtest.

## Dependencies
- Internal: `pmtest`, `tap`.
- Standard: `os`.

## Integration role
- Serves as session coordinator between CLI (`pactest.py`) and per-test executor (`pmtest.py`), including Meson-specific TODO behavior toggle via `RUNNING_UNDER_MESON`.

## Risks
- `testcases` is declared at class level; mutable shared state across instances is possible.
- Uses `exec` downstream via `pmtest.load()`, so testcase trust model is fully trusted code execution.

## Study notes
- Small module but crucial control-plane layer for consistent TAP framing and skip semantics.
