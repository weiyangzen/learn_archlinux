# Research: sources/base-system/shadow/tests/usertools/43_usermod_-g_invalid_group_ID/usermod.test

Source group: `group-007478-03ac106d6c35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/43_usermod_-g_invalid_group_ID/config.txt`

**Purpose**
- Declares precondition for the test fixture: user `foo` must exist before running the `usermod` negative test.

**Important symbols/configuration**
- Single requirement line: `user foo exists.`

**Dependencies**
- Consumed by the surrounding shadow test harness setup (not directly executable).
- Implies fixture population of `/etc/passwd` and related account DB files includes `foo`.

**Integration role**
- Serves as human-readable/fixture metadata for this specific test case directory.
- Aligns with `usermod.test` expectation that target account `foo` is modifiable.

**Risks**
- If fixture generation drifts and `foo` is missing, test failure cause may be misleading (would fail for missing user instead of invalid group ID path).

**Study notes**
- Verify where these `config.txt` preconditions are enforced in the shared harness (`../../common/*`) when mapping full test lifecycle.


### FILE: `sources/base-system/shadow/tests/usertools/43_usermod_-g_invalid_group_ID/usermod.test`

**Purpose**
- Validates `usermod -g <gid> <user>` rejects a non-existent primary group ID (`12345`) and leaves account databases unchanged.

**Important symbols/configuration**
- `set -e`: aborts on unexpected command failure.
- Harness includes:
  - `. ../../common/config.sh`
  - `. ../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status ... "FAILURE"; restore_config' 0` for cleanup-on-exit.
- Core assertion path:
  - `usermod -g 12345 foo 2>tmp/usermod.err && exit 1 || { status=$?; }`
  - Expects `status` equals `6`.
  - Compares stderr with golden file: `diff -au data/usermod.err tmp/usermod.err`.
- State integrity checks via `../../common/compare_file.pl` for:
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Dependencies**
- Runtime tools: `usermod`, `diff`, shell utilities.
- Test artifacts: `data/usermod.err`, `config/etc/*`, writable `tmp/`.
- Perl helper: `../../common/compare_file.pl`.
- Shared test framework functions from `../../common/*.sh`.

**Integration role**
- Negative regression test in the `shadow` usertools suite ensuring:
  - correct error code semantics for invalid primary group,
  - correct diagnostics,
  - no unintended mutation of account files.

**Risks**
- Hardcoded expected exit code `6` may be version/platform-sensitive if upstream semantics change.
- Exact stderr diff can be brittle across localization or wording updates.
- Echo text says “invalid shell” while testing invalid group ID; likely copy/paste artifact that can confuse readers without affecting behavior.

**Study notes**
- Confirm canonical meaning of exit code `6` in this codebase’s `usermod` implementation/docs.
- Check whether tests are run in a controlled locale (`LC_ALL=C`) elsewhere to stabilize stderr comparisons.


