# Research: sources/base-system/shadow/tests/usertools/usermod/11_usermod_usage_bad_option/usermod.test

Source group: `group-008053-4e4895522ecb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/11_usermod_usage_bad_option/config.txt`

**Purpose**
Defines the fixture state comments and intended account/group relationships used by this `usermod` negative-option test scenario.

**Important symbols/configuration**
- Password notes:
  - “no testsuite password”
  - reference plaintexts for `root` and `myuser` (likely documentation for fixture generation, not consumed directly by script shown).
- Group topology for user `foo`:
  - membership/admin split across `/etc/group` and `/etc/gshadow`
  - explicit asymmetry cases:
    - `users` only in `/etc/group`
    - `tty` only in `/etc/gshadow`
    - `cdrom` admin+member only in `/etc/gshadow`

**Dependencies**
- Consumed indirectly by test harness helpers (`change_config`, `save_config`, etc.) from shared scripts.
- Paired with `config/etc/{passwd,group,shadow,gshadow}` compared later by test script.

**Integration role**
Provides a deliberately non-trivial identity/group state so the test can prove `usermod --foo` does not mutate any account databases, even with edge-case group/gshadow inconsistencies.

**Risks**
- If fixture generation logic changes interpretation of these comments, expected baseline files may drift.
- Asymmetric group/gshadow entries are intentional; maintainers may “fix” them and accidentally weaken coverage.

**Study notes**
- This file is descriptive fixture metadata; behavior validation is in `usermod.test`.
- Key insight: test protects against side effects, not just exit code/output.

---

### FILE: `sources/base-system/shadow/tests/usertools/usermod/11_usermod_usage_bad_option/usermod.test`

**Purpose**
Validates that `usermod` given an unrecognized option (`--foo`) returns usage text, exits with status `2`, and performs no changes to passwd/group/shadow databases.

**Important symbols/configuration**
- `set -e`: fail-fast shell behavior.
- Shared includes:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Logging:
  - `log_start`, `log_status`.
- Environment lifecycle:
  - `save_config`, `change_config`, `restore_config`.
  - `trap '... restore_config' 0` ensures restoration on failure/exit.
- Core assertions:
  - `usermod --foo 2>tmp/usage.out` must fail.
  - captured `status` must equal `2`.
  - `diff -au data/usage.out tmp/usage.out` checks exact usage output.
  - `compare_file.pl` checks `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged vs fixture baselines.

**Dependencies**
- Runtime tools: `usermod`, `diff`, shell utilities.
- Project scripts: `config.sh`, `log.sh`, `compare_file.pl`.
- Expected artifact: `data/usage.out`.
- Test fixture tree under `config/etc/*` and writable `tmp/`.

**Integration role**
Acts as a regression test for CLI error handling contract:
1. invalid option -> status `2`
2. usage/help emitted to stderr
3. zero persistent system-account side effects

This is important for distro/package QA where accidental file mutation would be high impact.

**Risks**
- `diff` against full usage text is brittle across localization/version/help-format changes.
- Assumes deterministic stderr ordering/content.
- Writes and compares real `/etc/*` (or test-mounted equivalents); environment isolation is critical.
- Trap uses exit status logging as `FAILURE` by default until success path resets trap; subtle but intentional.

**Study notes**
- Negative test pattern: command expected to fail, then verify both failure semantics and immutability.
- The strongest check is post-command file equality across all four account databases, not just `passwd`.

