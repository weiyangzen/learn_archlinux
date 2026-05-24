# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/16_chpasswd_password_NONE/chpasswd.test

Source group: `group-007606-bd1dab6a044e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/16_chpasswd_password_NONE/chpasswd.test`

- **Purpose:** End-to-end regression test that verifies `chpasswd -c NONE` accepts plaintext input and updates account password state exactly as expected under the shadow test harness.
- **Important symbols/configuration:** Uses `set -e` (fail-fast), `cd $(dirname $0)` (run relative to test dir), `log_start`/`log_status` for harness reporting, `save_config`/`change_config`/`restore_config` lifecycle, and an `EXIT` trap (`trap ... 0`) that marks failure unless explicitly cleared at success.
- **Core test action:** Pipes two user/password pairs (`nobody:test`, `lp:test2`) into `chpasswd -c NONE`, then validates resulting `/etc/passwd`, `/etc/group`, `/etc/shadow`, and `/etc/gshadow` against fixture files via `../../../common/compare_file.pl`.
- **Dependencies:** Requires shell helpers `../../../common/config.sh` and `../../../common/log.sh`, Perl comparator `../../../common/compare_file.pl`, fixture files under `config/etc/*` and `data/shadow`, and a usable `chpasswd` binary supporting `-c NONE`.
- **Integration role:** This is a PAM/usertools test case in the shadow suite, focused on the “NONE” encryption mode path and ensuring no unintended side effects to group/gshadow while shadow contents match expected output.
- **Risks/edge cases:** Test assumes deterministic account ordering and exact file formatting; any distro/environment variation in managed system files can cause false failures. The title text says “encrypted passwords” but `-c NONE` is plaintext handling, which can mislead readers. Uses real `/etc/*` paths, so correctness depends on harness isolation done by `change_config`.
- **Study notes:** Good example of the suite pattern: setup via shared config, destructive operation, full-file golden comparison, explicit success status, and trap-based cleanup/failure signaling. Potential follow-up is checking neighboring `chpasswd` mode tests to compare expected shadow hashing behavior versus this NONE path.

