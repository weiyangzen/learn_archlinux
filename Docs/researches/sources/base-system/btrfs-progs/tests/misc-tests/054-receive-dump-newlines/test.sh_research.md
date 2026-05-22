# Research: sources/base-system/btrfs-progs/tests/misc-tests/054-receive-dump-newlines/test.sh

## Purpose
This shell test validates that `btrfs receive --dump` safely escapes newline characters embedded in stream-visible fields. It specifically protects against malformed dump output where unescaped newlines could start a new line with sentinel text (`failed`) and create false-positive parsing or readability issues.

## Important Symbols and Config
- `source "$TEST_TOP/common"`: imports the btrfs-progs test harness helpers and environment.
- `setup_root_helper`, `prepare_test_dev`, `run_check_mkfs_test_dev`, `run_check_mount_test_dev`: provision and mount an isolated test filesystem.
- `run_check`: wrapper enforcing command success for setup and data creation steps.
- `run_check_stdout "$TOP/btrfs" receive --dump -f send.stream | grep '^failed'`: core assertion path; detects leak of unescaped newline into line starts.
- `_fail "newlines not escaped in stream dump"`: explicit failure path when dump output contains unsafe line breaks.
- Crafted file/xattr names and values include literal newlines plus `failed ...` fragments to make escaping regressions easy to detect.

## Dependencies
- Test harness from `tests/common` (via `$TEST_TOP/common`).
- Built `btrfs` binary at `$TOP/btrfs` with working `send`/`receive --dump` support.
- System tools: `ln`, `touch`, `setfattr`, `dd`, `cp` (with `--reflink=always`), `grep`, `rm`.
- Privilege wrapper `$SUDO_HELPER` for filesystem operations.

## Integration Role
- Located under `tests/misc-tests`, this is a regression/behavior test for text dump formatting of send streams.
- Exercises multiple stream operations that emit path-like or string-like fields in dumps:
  - symlink destination (`dest=` context)
  - hardlink destination
  - clone source path
  - xattr name/value
- Acts as a guardrail for tooling and humans that inspect `receive --dump` output and expect one logical record per line.

## Risks and Edge Cases
- Environment sensitivity: requires xattr support and reflink-capable behavior for clone scenario; unusual test environments may fail for infra reasons.
- Pattern narrowness: only checks for lines beginning with `failed`; escaping bugs that do not produce this prefix could evade this specific grep.
- Quoting/newline complexity: script intentionally embeds literal newlines in quoted path arguments; portability depends on consistent shell behavior (bash is declared and required).

## Study Notes
- The test is intentionally adversarial: it plants newline + `failed` in values that appear in dump output, then asserts that no output line starts with `failed`.
- Cleanup is minimal but sufficient for harness-driven runs: unmount test device and delete temporary stream file.
- This is a focused negative test for serialization/escaping correctness rather than broader receive functional correctness.
