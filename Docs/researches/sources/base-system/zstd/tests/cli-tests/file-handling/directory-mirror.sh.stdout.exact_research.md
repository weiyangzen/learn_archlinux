# Research: sources/base-system/zstd/tests/cli-tests/file-handling/directory-mirror.sh.stdout.exact

Source group: `group-009619-56e7d424abb9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/zstd/tests/cli-tests/file-handling/directory-mirror.sh`

**Purpose**
- CLI regression test for `zstd` recursive directory processing with `--output-dir-mirror`.
- Verifies that compress + decompress preserves directory tree and file contents across path styles, including hidden files.

**Important Symbols / Configuration**
- `set -e`: hard-fails on first command error.
- Test dirs: `src`, `mid`, `dst`.
- Inputs include visible and hidden files:
  - `src/file1`
  - `src/.file2`
  - `src/.hidden/.file3`
  - `src/dir/.file4`
- Core commands:
  - Compress: `zstd -q -r --output-dir-mirror <out> <input-dir>`
  - Decompress: `zstd -q -d -r --output-dir-mirror <out> <input-dir>`
- Validation: `diff --brief --recursive --new-file ...`
- Path variants tested:
  - Relative paths (`src/`, `mid/src/`)
  - Running from inside directories (`./`)
  - Absolute paths via `BASE_PATH="$(pwd)"`
  - Dot-normalized paths (`./src/./`)

**Dependencies**
- Shell: POSIX `sh`.
- External tools: `zstd`, `diff`, `mkdir`, `rm`, `pwd`, `cd`, `echo`.
- Assumes filesystem semantics that support dotfiles and recursive traversal.

**Integration Role**
- Part of `zstd` CLI test suite (`file-handling`) ensuring mirror-output path logic is stable.
- Confirms behavior consistency for multiple path canonicalization forms and for hidden files.

**Risks / Edge Cases**
- Absolute-path case intentionally produces deep mirrored path (`dst/${BASE_PATH}/...`); this is unusual and could be platform/path-policy sensitive.
- Uses `rm -rf mid dst`; safe in test context but destructive if variables were altered.
- Depends on `diff --recursive --new-file` behavior (GNU/BSD compatibility can vary slightly).
- Quiet mode `-q` suppresses output, so diagnostics rely on exit codes and `diff` failures.

**Study Notes**
- The test is primarily about *path-to-output mapping*, not compression ratio or metadata.
- Reset blocks isolate scenarios to prevent cross-contamination.
- Empty expected stdout/stderr fixtures (below) align with `-q` and successful run expectations.

---

## `sources/base-system/zstd/tests/cli-tests/file-handling/directory-mirror.sh.stderr.exact`

**Purpose**
- Golden file asserting no stderr output for successful test execution.

**Important Symbols / Configuration**
- File is empty by design.

**Dependencies**
- Consumed by the harness that compares actual stderr to expected exact output.

**Integration Role**
- Enforces silent success behavior for this scenario.

**Risks / Study Notes**
- Any warning text from `zstd`/shell environment would fail this exact match.
- Helps catch unexpected regressions in CLI messaging.

---

## `sources/base-system/zstd/tests/cli-tests/file-handling/directory-mirror.sh.stdout.exact`

**Purpose**
- Golden file asserting no stdout output for successful test execution.

**Important Symbols / Configuration**
- File is empty by design.

**Dependencies**
- Compared by test harness against command stdout.

**Integration Role**
- Confirms the script remains non-verbose during pass conditions.

**Risks / Study Notes**
- Any incidental output (tool/version noise, tracing, or future log changes) becomes a test failure.

