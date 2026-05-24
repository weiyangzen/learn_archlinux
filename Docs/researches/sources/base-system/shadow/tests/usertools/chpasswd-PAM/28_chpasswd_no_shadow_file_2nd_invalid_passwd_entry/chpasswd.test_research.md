# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/28_chpasswd_no_shadow_file_2nd_invalid_passwd_entry/chpasswd.test

Source group: `group-007654-af4ba1029bda`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/usertools/chpasswd-PAM/28_chpasswd_no_shadow_file_2nd_invalid_passwd_entry/chpasswd.test](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd-PAM/28_chpasswd_no_shadow_file_2nd_invalid_passwd_entry/chpasswd.test)

- **Purpose**
  - Negative/partial-success test for `chpasswd` in PAM mode when `/etc/shadow` is missing.
  - Verifies behavior when two updates are requested and the second password entry is invalid: script expects exit status `1`, specific stderr output, and deterministic file state afterward.

- **Important symbols/configuration**
  - `set -e`: fail-fast shell execution (except in guarded command patterns).
  - `save_config`, `change_config`, `restore_config`: test fixture lifecycle from shared helpers.
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`: default cleanup/failure logging on exit; cleared at end on success.
  - Input to `chpasswd`:
    - `nobody:test`
    - `lp:test2`
  - Captures stderr to `tmp/chpasswd.err`, asserts `status == 1`.
  - Golden comparisons:
    - `diff -au data/chpasswd.err tmp/chpasswd.err`
    - `compare_file.pl data/passwd /etc/passwd`
    - `compare_file.pl config/etc/group /etc/group`
    - `test ! -f /etc/shadow`
    - `compare_file.pl config/etc/gshadow /etc/gshadow`

- **Dependencies**
  - Shared test libs: `../../../common/config.sh`, `../../../common/log.sh`.
  - Tools: `chpasswd`, `diff`, `rm`, `cat`, shell `test`.
  - Local helper script: `../../../common/compare_file.pl`.
  - Fixture files under `data/` and `config/etc/`.

- **Integration role**
  - Part of shadow suite’s `usertools/chpasswd-PAM` coverage.
  - Encodes expected rollback/consistency guarantees across account DB files when shadow backend is absent and update batch fails.

- **Risks / fragility**
  - Checks exact stderr text via diff; sensitive to message wording/localization.
  - Assumes fixed system account state and deterministic ordering/content in `/etc/passwd`.
  - Global file mutation (`/etc/passwd`, `/etc/shadow`) requires strict fixture isolation; failure before restore could contaminate environment.
  - `set -e` plus command-group error handling is subtle; future edits could accidentally change control flow.

- **Study notes**
  - Key assertion is not only failure exit code, but **post-failure file integrity** against golden files.
  - Test name implies “2nd invalid passwd entry”; understanding which entry is invalid depends on fixture data, not visible in this file.
  - Useful companion files for deeper analysis: `data/chpasswd.err`, `data/passwd`, and `common/config.sh` implementation of environment setup/restore.

