# Research: sources/graphics/mesa/src/intel/compiler/brw/tests/run-test.py

Source group: `group-021485-3a5087404ac5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/run-test.py`

### Purpose
Test harness for Intel `brw_asm` assembly tests.  
It runs every `*.asm` in a generation-specific folder, captures assembler output (`--type hex`), and diffs it against matching `*.expected` golden files.

### Important symbols and configuration
- `--brw_asm`: path to assembler binary under test.
- `--gen_name`: hardware generation string passed to `brw_asm --gen`.
- `--gen_folder` (`pathlib.Path`): directory containing `.asm` and `.expected` pairs.
- `MESON_EXE_WRAPPER` env var: optional execution wrapper (cross/emu scenarios), split via `meson.mesonlib.split_args` if available, otherwise `shlex.split`.
- Exit codes:
  - `99`: invalid/missing test folder.
  - `77`: host binary cannot execute (`ENOEXEC`) -> skip.
  - `1`: diff failures found.
  - `0`: all tests pass.

### Dependencies
- Python stdlib: `argparse`, `difflib`, `errno`, `os`, `pathlib`, `subprocess`, `sys`.
- Optional Meson Python module for robust argument splitting (`meson.mesonlib`).
- External tool: `brw_asm` binary compatible with requested `--gen`.

### Integration role
- Fits Mesa Intel compiler test flow as a golden-output regression checker.
- Designed for Meson-based execution, including wrapped execution environments.
- Compares assembler behavior per hardware generation folder, surfacing semantic/encoding regressions via unified diff.

### Risks and edge cases
- Assumes each `.asm` has a corresponding `.expected`; missing file raises unhandled exception.
- `timeout=1` may be too tight on slow/emulated CI and can produce flaky failures.
- Only `ENOEXEC` is handled as skip; other execution errors fail hard.
- Order of `glob('*.asm')` is filesystem-dependent (non-deterministic output order).
- Decodes subprocess output with default UTF-8 assumptions.

### Study notes
- Golden-file pairing logic: `foo.asm` -> `foo.expected`; output label in diff uses `foo.out`.
- Failure reporting is human-readable unified diff, good for CI logs.
- Wrapper handling is a portability detail worth reusing in other Mesa test scripts.
- Test success is aggregate (`success` flag), so all cases run before final failure exit.

