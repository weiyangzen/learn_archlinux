# Research: sources/base-system/shadow/tests/convtools/15_pwconv_remove_shadow_only_entries/pwconv.test

Source group: `group-005070-efdd1935f5bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/convtools/15_pwconv_remove_shadow_only_entries/config.txt`

**Purpose**
- Test fixture metadata describing account/group setup for the scenario: `pwconv` should remove entries that exist only in shadow/gshadow-backed files.

**Important symbols / configuration**
- `user foo, in group users`
- `group bar is gshadow, not group`
- This implies a deliberately inconsistent state where `bar` exists in `gshadow` but not in `group`, matching the test name (“remove shadow only entries”).

**Dependencies**
- Likely consumed by shared test harness utilities (`change_config`/fixture setup) rather than executed directly.
- Coupled to expected files under `config/etc/*` and `data/*` used by the test script.

**Integration role**
- Defines the precondition for the conversion tool test (`pwconv` run).
- Works with expected-output comparisons in `pwconv.test` to validate cleanup behavior.

**Risks**
- Format appears free-text; parser expectations are not visible here. Small wording changes could silently break fixture interpretation.
- Ambiguity: exact mapping from these lines to generated `/etc/*` state is external to this file.

**Study notes**
- Confirm where `config.txt` is parsed in the test framework (likely under `tests/common`).
- Check sibling tests for the same mini-language to infer strict syntax rules.

---

## `sources/base-system/shadow/tests/convtools/15_pwconv_remove_shadow_only_entries/pwconv.test`

**Purpose**
- End-to-end regression test asserting `pwconv` removes shadow-only entries and preserves expected passwd/group/shadow/gshadow outputs.

**Important symbols / configuration**
- `set -e`: fail fast on any command error.
- `save_config` / `change_config` / `restore_config`: harness-managed filesystem/account fixture lifecycle.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: ensures cleanup and failure logging on abnormal exit.
- `pwconv`: system conversion command under test.
- `../../common/compare_file.pl`: canonical file comparison utility against expected fixtures:
  - `config/etc/passwd` vs `/etc/passwd`
  - `config/etc/group` vs `/etc/group`
  - `data/shadow` vs `/etc/shadow`
  - `config/etc/gshadow` vs `/etc/gshadow`

**Dependencies**
- Shared harness scripts: `../../common/config.sh`, `../../common/log.sh`.
- Perl comparator `compare_file.pl`.
- System tool availability and behavior of `pwconv`.
- Test-local fixture directories: `config/` and `data/`.

**Integration role**
- Part of `shadow` convtools test suite validating account database normalization after conversion.
- Verifies cross-file consistency, not just one target file, so it protects broader conversion invariants.

**Risks**
- Uses real `/etc/*` paths; isolation relies entirely on harness setup. Misconfigured environment could affect host state.
- Trap uses exit-status hook (`0`), then explicitly clears with `trap '' 0`; correctness depends on all paths restoring config before script end.
- If expected fixture files lag upstream `pwconv` semantics, test may fail despite intentional behavior changes.

**Study notes**
- Review `config.sh` to confirm sandbox/chroot strategy and whether `/etc/*` writes are redirected.
- Compare with nearby `pwconv` tests to understand what “shadow-only entry removal” specifically means in expected `data/shadow`.

