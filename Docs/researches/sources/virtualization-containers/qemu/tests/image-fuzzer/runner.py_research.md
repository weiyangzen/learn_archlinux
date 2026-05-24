# Research: sources/virtualization-containers/qemu/tests/image-fuzzer/runner.py

Source group: `group-036857-1932ebf179a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/tests/image-fuzzer/runner.py`

### Purpose
`runner.py` is a fuzz-test harness for QEMU image tooling. It repeatedly generates a fuzzed disk image (via a pluggable `IMG_GENERATOR` module), runs a command set against that image (`qemu-img`/`qemu-io`), and records failures, especially signal-based crashes/timeouts.

### Important Symbols and Configuration
- `MAX_BACKING_FILE_SIZE`, `MIN_BACKING_FILE_SIZE`: backing image size bounds (1–10 MiB).
- `run_app(fd, q_args)`: executes one command with a 600s alarm timeout, captures stdout/stderr, returns exit code or negative signal number.
- `TestEnv`:
  - Sets per-test working directory `test-<id>`.
  - Reads binaries from env vars `QEMU_IMG`, `QEMU_IO` (default `qemu-img`, `qemu-io`).
  - Defines default fuzz command corpus (`check`, `info`, `read/write/aio/flush/discard/truncate`, `convert` to multiple output formats).
  - `_create_backing_file()`: randomly selects backing format and size, creates via `qemu-img create`.
  - `execute(...)`: creates `test.img` through `image_generator.create_image(...)`, runs each command on `copy.img`, substitutes placeholders (`$test_img`, `$off`, `$len`), flags failure on signal termination.
  - `finish()`: closes logs, restores cwd, deletes passed test dirs unless `--keep_passed`.
- CLI options:
  - `--command` JSON array overrides default command set.
  - `--config` JSON array passed through to image generator fuzz config.
  - `--seed` makes run deterministic and single-test.
  - `--duration` limits continuous fuzzing by seconds.
  - `--verbose` logs passing test output; default logs mostly failures.
  - `--keep_passed` disables cleanup.
- Dynamic module loading:
  - Adds generator path to `sys.path`, imports module by filename stem.
  - Expects `create_image(...)` function in imported module.

### Dependencies
- Standard libs: `subprocess`, `signal`, `resource`, `getopt`, `random`, `shutil`, `io`, etc.
- External runtime tools: `qemu-img`, `qemu-io` binaries.
- External Python module at runtime: user-supplied image generator script/module.
- Optional JSON parser fallback: `json` then `simplejson`.

### Integration Role
This script is the orchestration layer of the image-fuzzer test stack:
- Input side: fuzz config/commands/seed/duration from CLI, generator module for image mutation.
- Execution side: invokes QEMU tooling against generated images with randomized sector-aligned ranges.
- Output side: per-test logs (`test.log`) + aggregate `run.log`, with PASS/FAIL summaries and crash-oriented diagnostics.

### Risks / Weak Spots
- Global `signal.alarm`-based timeout is Unix/process-global and can be brittle in threaded/embedded contexts.
- Uses `os.kill(process.pid, SIGKILL)` only; no process-group kill, so child subprocess trees could survive.
- Random backing format includes legacy/possibly unsupported formats (`qed`, `vpc`, etc.); this may create noise from expected tool limitations.
- Minimal validation of user-provided JSON command schema; malformed command entries may fail late.
- `except (KeyboardInterrupt, SystemExit): sys.exit(1)` treats normal completion via `SystemExit` as failure status.
- Dynamic `sys.path` + `__import__` has trust assumptions about generator path/module.

### Study Notes
- Key contract to inspect next: expected API and behavior of `image_generator.create_image(...)`.
- Failure semantics: only signal-based termination marks `self.failed`; nonzero exit codes are not necessarily failures unless `--verbose` enabled for visibility.
- Repro workflow: rerun with captured `Seed:` and same generator/config to reproduce a specific command crash.

