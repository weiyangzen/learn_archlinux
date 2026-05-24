# Research: sources/base-system/shadow/tests/convtools/06_grpconv_error_group_locked/grpconv.test

Source group: `group-005044-6c96e787bc0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/convtools/06_grpconv_error_group_locked/config.txt`

- **Purpose**: Declares the fixture scenario: a `group` entry (`foo`) has a password in `/etc/group` but no corresponding `/etc/gshadow` entry.
- **Important config/symbols**: Plain-text scenario description only; no executable symbols.
- **Dependencies**: Consumed by surrounding test harness/fixture setup (`change_config` flow in shared scripts), not by itself.
- **Integration role**: Documents and anchors the specific negative test case for `grpconv` when lock handling is exercised.
- **Risks**: Very terse; if fixture generation logic changes, this description can drift from actual prepared files.
- **Study notes**: Treat this as metadata for expected preconditions, not as the source of truth for fixture content.

## `sources/base-system/shadow/tests/convtools/06_grpconv_error_group_locked/grpconv.test`

- **Purpose**: Validates that `grpconv` fails correctly when `/etc/group` is locked, returns exit code `5`, emits expected error text, and leaves account databases unchanged.
- **Important symbols/configuration**:
  - `set -e` for fail-fast behavior.
  - Shared helpers: `. ../../common/config.sh`, `. ../../common/log.sh`.
  - Lifecycle helpers: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
  - Lock simulation: writes current PID (`$$`) to `/etc/group.lock`.
  - Error assertion: runs `grpconv 2>tmp/grpconv.err`, captures non-zero `status`.
  - Output normalization: `sed -i -e "s/$$/<PID>/"` before `diff -au data/grpconv.err tmp/grpconv.err`.
  - Integrity checks: `../../common/compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**:
  - `grpconv` binary from shadow tools.
  - Root-level writable `/etc/*` test environment.
  - External files/scripts: `../../common/config.sh`, `../../common/log.sh`, `data/grpconv.err`, `config/etc/*`, `compare_file.pl`.
  - Standard tools: `sed`, `diff`, `cat`, shell trap semantics.
- **Integration role**: Negative-path regression test in `convtools` suite ensuring lock-file handling is safe and non-destructive.
- **Risks**:
  - Requires privileged/system-level test context; unsafe on non-isolated hosts.
  - Hardcoded lock path `/etc/group.lock` can conflict with concurrent tests/processes.
  - Assumes stable exit code (`5`) and near-stable stderr text format.
  - Uses PID substitution only for `$$`; other dynamic stderr content could still cause flaky diffs.
- **Study notes**:
  - The `trap` defaults to logging failure + cleanup; success path explicitly logs success, restores config, and disables trap.
  - Main behavioral contract: lock detection must fail early and preserve all auth/group files exactly.

