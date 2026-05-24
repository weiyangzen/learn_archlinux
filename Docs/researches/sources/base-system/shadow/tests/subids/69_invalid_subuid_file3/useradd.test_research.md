# Research: sources/base-system/shadow/tests/subids/69_invalid_subuid_file3/useradd.test

Source group: `group-007250-f21348185229`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/subids/69_invalid_subuid_file3/config.txt`

- **Purpose**: No content is present in the provided view; likely a per-test override file that is intentionally unused for this case.
- **Important symbols/configuration**: None visible.
- **Dependencies**: Indirectly depends on the test harness only if harness expects/loads `config.txt`; no explicit references in provided files.
- **Integration role**: Acts as a placeholder in the test directory structure; may signal “default behavior only” for this test.
- **Risks**: Empty config can be ambiguous for maintainers (intentional vs. missing setup).
- **Study notes**: Confirm in the shared test framework whether empty `config.txt` has semantic meaning or is just conventional scaffolding.

## `sources/base-system/shadow/tests/subids/69_invalid_subuid_file3/useradd.test`

- **Purpose**: Validates that `useradd` succeeds even when `/etc/subuid` contains invalid lines (specifically “no login name”), and that account database outputs remain correct.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - `log_start`, `log_status`: structured test logging.
  - `save_config` / `change_config` / `restore_config`: harness-managed system file sandboxing.
  - `trap '... restore_config' 0`: ensures rollback on exit/failure.
  - Core action: `useradd foo`.
  - Assertions via `../../common/compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
  - Assertions via `diff -au` for `/etc/subgid` and `/etc/subuid`.
- **Dependencies**:
  - Shell environment and `useradd` binary from shadow tools.
  - Shared harness scripts: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
  - Golden files under local `data/` directory.
- **Integration role**: One case in the `subids` test suite, targeting parser robustness for subordinate ID files during user creation.
- **Risks**:
  - Test is sensitive to distro/useradd defaults (UID/GID policies, skeleton behavior) unless fully normalized by harness.
  - External state leakage risk is mitigated by config save/restore, but failures before restore would be high impact without trap (trap is present).
  - Exact file diffs can be brittle if unrelated defaults change in upstream shadow behavior.
- **Study notes**:
  - Compare with sibling `subids` invalid-file tests to identify exact malformed line pattern being exercised here.
  - Inspect `data/subuid` expected output to understand whether invalid lines are preserved, removed, or ignored during writeback.
  - Confirm whether this test also implicitly verifies `subgid` consistency when only `subuid` input is malformed.

