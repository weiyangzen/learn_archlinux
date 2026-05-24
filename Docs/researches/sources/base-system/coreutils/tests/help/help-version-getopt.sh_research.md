# Research: sources/base-system/coreutils/tests/help/help-version-getopt.sh

Source group: `group-001194-30d0e4a1553b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/coreutils/tests/help/help-version-getopt.sh`

**Purpose**
- Regression test to ensure selected coreutils programs prioritize `--help`/`--version` parsing regardless of argument position, except documented `nohup` behavior.
- Verifies end-of-options semantics: after `--`, `--help` must be treated as data (tested via `yes`).

**Important Symbols / Configuration**
- `programs`: curated subset (`cksum dd hostid ... yes`) expected to share common option-handling path.
- `built_programs`: gate to skip binaries not built on this platform/config.
- `opt` loop: tests both `--help` and `--version`.
- `BEFORE` special-case for `nohup`: switches expected output baseline to `df $opt`.
- Temporary files: `exp`, `out1`, `out2`, `out3`, `out`.

**Dependencies**
- Test harness from `tests/init.sh`: `path_prepend_`, `print_ver_`, `compare`, `framework_failure_`, `Exit`.
- Runtime tools: `env`, `rm`, `cat`, `head`, and `df` for `nohup` exception path.
- Built binaries in `./src` added to `PATH`.

**Integration Role**
- Complements broader help/version coverage by specifically stress-testing argument ordering behavior and option terminator handling.
- Protects shared getopt-like dispatch logic used by multiple utilities.

**Risks / Fragility**
- `nohup` branch depends on `df` output consistency with selected option.
- Uses exact output comparison; any harmless formatting changes in help/version text will fail tests.
- Assumes `yes -- --help | head -n1` is stable and representative for shared parser behavior.

**Study Notes**
- This file is targeted: ordering + parser edge behavior, not full command validity.
- `env $prog ...` avoids shell builtins/aliases and forces executable resolution from test path.
- Good companion to inspect when touching common option-processing code.

---

## `sources/base-system/coreutils/tests/help/help-version.sh`

**Purpose**
- Broad conformance test ensuring all built coreutils commands handle `--help`/`--version` sanely and mostly successfully.
- Validates exit status behavior when output write fails (`/dev/full`) and verifies commands also work in a minimal “real invocation” mode.

**Important Symbols / Configuration**
- `expected_failure_status_*`: per-program expected exit codes for write-error path; defaults to `1` if unspecified.
- Sanity checks:
  - `built_programs` must be set.
  - `VERSION` must match parsed `--version` from first built binary.
- Massive `*_setup` function table: program-specific arguments/environment to produce successful runs (e.g., `dd_setup`, `grep_setup`, `mktemp_setup`, `kill_setup`, `parted_setup`).
- Temp artifacts and workspace: `tmp=tmp-$$`, `tmp_in`, `tmp_in2`, `tmp_dir`, `tmp_out`, plus compressed fixtures (`zin.gz`, `zin2.gz`, `bigZ-in.Z`).
- `cleanup_` kills background process started by `kill_setup`.

**Dependencies**
- Harness utilities from `tests/init.sh`: `fail_`, `returns_`, `Exit`, plus environment setup.
- External commands/utilities used in setup and test flow: `sed`, `gzip`, `cp`, `dd`, `ln`, `mkdir`, `rm`, etc.
- Device/filesystem assumptions: `/dev/full` availability and behavior, writable temp area, executable test binaries in `./src`.

**Integration Role**
- Acts as high-coverage smoke/regression layer across the whole built binary set.
- Encodes historical per-utility quirks (special exit codes, non-deterministic commands) so global interface guarantees remain stable.
- Bridges pure help/version checks with minimal functional execution checks to catch startup/arg-parse regressions.

**Risks / Fragility**
- Large matrix of command-specific setup is maintenance-heavy; renames/behavior changes can silently desync expectations.
- Platform sensitivity: `/dev/full`, shell behavior, availability of optional programs (e.g., `parted`), and environment differences may cause false negatives.
- Dynamic invocation via `type ${prog}_setup` + `eval`-style variable indirection can hide mistakes until runtime.
- Some commands are intentionally “punted” with `args=--version`, reducing depth for those cases.

**Study Notes**
- Key mental model: two phases per program.
  - Phase 1: `--help`/`--version` success + `/dev/full` expected failure code.
  - Phase 2: command-specific normal invocation expected to succeed.
- Useful reference for expected exit-code semantics under output failures.
- If adding/removing utilities, update:
  - skip list,
  - `expected_failure_status_*` overrides,
  - optional `*_setup` function for deterministic success paths.

