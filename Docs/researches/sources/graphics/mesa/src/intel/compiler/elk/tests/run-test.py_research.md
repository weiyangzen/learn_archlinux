# Research: sources/graphics/mesa/src/intel/compiler/elk/tests/run-test.py

Source group: `group-021505-2d1cd17eafa0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/run-test.py`

### Purpose
Test harness for Intel ELK assembler golden tests.  
It runs `elk_asm` on each `*.asm` file in a generation-specific folder, compares output against corresponding `*.expected`, prints per-test results, and exits with CI-friendly status codes.

### Important Symbols / Configuration
- `argparse` options:
  - `--elk_asm`: path to assembler binary.
  - `--gen_name`: hardware generation string passed to assembler (`--gen`).
  - `--gen_folder`: directory containing `*.asm` and `*.expected`.
- `MESON_EXE_WRAPPER` env var:
  - If set, prepends wrapper command (via `split_args`) before `elk_asm`; needed for wrapped execution (e.g., cross/emu contexts).
- Exit codes:
  - `99`: invalid/missing test directory.
  - `77`: skip when host binaries cannot execute (`ENOEXEC`), typical automake/meson skip semantics.
  - `1`: one or more output mismatches.
  - `0`: all tests passed.

### Dependencies
- Python stdlib: `argparse`, `difflib`, `errno`, `os`, `pathlib`, `subprocess`, `sys`.
- Optional Meson API: `meson.mesonlib.split_args`, fallback to `shlex.split`.
- External binary: `elk_asm`.
- File convention dependency: for every `foo.asm`, expects `foo.expected` in same folder.

### Integration Role
- Sits in Mesa Intel compiler test flow as a deterministic golden-output checker.
- Supports Meson-driven test environments, including wrapper-based execution.
- Produces human-readable unified diffs for regressions (`expected` vs produced `.out` label).

### Risks / Edge Cases
- `subprocess.check_output(..., timeout=1)` may be too aggressive on slow/loaded environments, causing flaky failures.
- Missing `.expected` file causes unhandled exception (`FileNotFoundError`) and abrupt failure.
- Output ordering depends on filesystem glob iteration (`Path.glob`), which may vary across platforms/filesystems.
- Only catches `ENOEXEC`; other runtime issues from `elk_asm` propagate as hard failures.

### Study Notes
- Key behavior to verify when modifying:
  - Wrapper parsing path (`MESON_EXE_WRAPPER`) and Windows argument splitting intent.
  - Exact diff labeling in `difflib.unified_diff` (`expected_file` vs `<stem>.out`).
  - Skip/fail exit-code contract, since CI infrastructure may rely on these numeric semantics.
- Useful extension points:
  - deterministic sort of asm files,
  - configurable timeout,
  - explicit check/report for missing expected baselines.

