# Research: sources/base-system/shadow/tests/passwd/10_passwd_-d_root/passwd.test

Source group: `group-006862-75dcfcabc16e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/passwd/10_passwd_-d_root/passwd.test`

**Purpose**
- End-to-end regression test verifying that `root` can delete another user’s password using `passwd -d foo`.
- Confirms both command output and resulting account database state (`/etc/*` files).

**Important symbols / configuration**
- `set -e`: fail fast on any non-zero command.
- `log_start`, `log_status`: test lifecycle logging from `../../common/log.sh`.
- `save_config`, `change_config`, `restore_config`: fixture/environment management from `../../common/config.sh`.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: default exit handler ensures cleanup and failure logging unless explicitly cleared.
- Golden/reference files:
  - `data/passwd.out` for expected `passwd -d` output.
  - `data/shadow` for expected `/etc/shadow` result.
  - `config/etc/{passwd,group,gshadow}` for expected unchanged files.

**Dependencies**
- External command behavior: `passwd`, `diff`, `cat`, shell utilities.
- Project helper scripts: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
- Writable test workspace (`tmp/passwd.out`) and controlled `/etc` test environment prepared by `change_config`.

**Integration role**
- Part of `shadow` passwd test suite; validates privileged password-deletion path and state consistency across passwd/group/shadow/gshadow.
- Serves as a guard against regressions in both CLI messaging and backend file mutation logic.

**Risks / fragility**
- Output comparison (`diff` against `data/passwd.out`) is locale/text-fragile; upstream message wording changes can break test without functional regression.
- Assumes deterministic fixture setup and isolation around `/etc/*`; leakage from environment setup would cause false failures.
- Implicitly depends on user `foo` existing in prepared config.

**Study notes**
- This test checks not only mutation of `/etc/shadow` but also non-mutation expectations for related files.
- Cleanup discipline is strong: explicit restore on success and trap-based restore on failure.
- The `trap '' 0` at end intentionally disables failure trap after successful completion/restore.

