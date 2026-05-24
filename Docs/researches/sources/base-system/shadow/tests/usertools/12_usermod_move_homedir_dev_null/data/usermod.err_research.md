# Research: sources/base-system/shadow/tests/usertools/12_usermod_move_homedir_dev_null/data/usermod.err

Source group: `group-007357-33c4cdf9f479`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/12_usermod_move_homedir_dev_null/data/passwd`

- **Purpose**: Test fixture for a Shadow `usermod` scenario where moving a home directory interacts with an invalid/edge old home path (`/dev/null`).
- **Important symbols/configuration**:
  - Standard `/etc/passwd`-style entries (`name:passwd:uid:gid:gecos:home:shell`).
  - Target account appears to be `foo:x:1000:1000::/home/foo2:/bin/false`.
  - Presence of many system users keeps fixture realistic and avoids accidental assumptions about minimal passwd content.
- **Dependencies**:
  - Consumed by Shadow test harness under `tests/usertools`.
  - Semantics depend on `usermod` behavior for home-directory migration (`-d`/`-m` style flows).
- **Integration role**:
  - Provides deterministic account database input for test case `12_usermod_move_homedir_dev_null`.
  - Likely paired with filesystem setup where previous home resolves to `/dev/null`, validating safe error handling.
- **Risks / edge conditions**:
  - Fixture correctness is brittle if test harness expects exact UID/user ordering or exact target user fields.
  - If parsing logic changes (strictness around shells/gecos), this fixture may need updates.
- **Study notes**:
  - Compare with sibling test cases in `tests/usertools` to see how `foo` is mutated before/after `usermod`.
  - Confirm where `/dev/null` is injected (not visible in this file alone).

## FILE: `sources/base-system/shadow/tests/usertools/12_usermod_move_homedir_dev_null/data/usermod.err`

- **Purpose**: Golden stderr output for the failure-path behavior when previous home is `/dev/null` (not a directory).
- **Important symbols/configuration**:
  - Exact expected message: previous home is not a directory; it is not removed; no home directories are created.
  - String is likely matched exactly by test assertions.
- **Dependencies**:
  - Depends on `usermod` diagnostic text emitted by Shadow build under test.
  - Coupled to locale/wording stability (typically C locale in test environments).
- **Integration role**:
  - Verifies defensive behavior: no destructive removal and no unintended directory creation when old home is invalid.
  - Acts as regression guard for error messaging and control flow.
- **Risks / edge conditions**:
  - Highly sensitive to wording/punctuation changes in upstream error strings.
  - Translation/localization differences could break matching if locale isn’t pinned.
- **Study notes**:
  - Check test driver to confirm whether assertion is full-string, substring, or regex.
  - If maintaining tests across versions, prefer stable pattern matching if message churn is common.

