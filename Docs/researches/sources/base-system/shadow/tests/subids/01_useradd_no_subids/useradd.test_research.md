# Research: sources/base-system/shadow/tests/subids/01_useradd_no_subids/useradd.test

Source group: `group-006978-45d920e0576d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/01_useradd_no_subids/config.txt`

**Purpose**
- No test-local config overrides are defined in this file (it is empty).

**Important symbols/configuration**
- None present.
- Implies the test relies on shared defaults from `../../common/config.sh` and runtime setup in `useradd.test`.

**Dependencies**
- Indirectly depends on the common test harness honoring an empty config file.

**Integration role**
- Acts as a placeholder for per-test config in the `subids` test suite; here it intentionally contributes nothing.

**Risks**
- If future maintainers expect this file to configure subid behavior, the emptiness may be misread and lead to incorrect assumptions.

**Study notes**
- Verify how `save_config`/`change_config` in `common/config.sh` treat empty per-test config files.


### FILE: `sources/base-system/shadow/tests/subids/01_useradd_no_subids/useradd.test`

**Purpose**
- Regression/behavior test: confirms `useradd` can add a user without creating `/etc/subuid` or `/etc/subgid` when those files are absent.

**Important symbols/configuration**
- `set -e`: fail-fast on any command error.
- `. ../../common/config.sh`, `. ../../common/log.sh`: imports shared config and logging helpers.
- `save_config` / `restore_config` / `change_config`: harness lifecycle around system account files.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: ensures cleanup and failure logging on abnormal exit.
- `useradd foo`: core action under test.
- `../../common/compare_file.pl ...`: golden-file checks for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- `test ! -f /etc/subgid` and `test ! -f /etc/subuid`: asserts subid files remain uncreated.

**Dependencies**
- System tools: `sh`, `rm`, `useradd`, `test`.
- Test harness scripts: `common/config.sh`, `common/log.sh`, `common/compare_file.pl`.
- Fixture files under `data/` for passwd/group/shadow/gshadow expected state.

**Integration role**
- Part of `shadow` subid test coverage, specifically validating non-creation semantics for subid files during user creation.
- Guards against behavioral drift where `useradd` might auto-create subordinate ID files unexpectedly.

**Risks**
- High environment sensitivity: directly manipulates `/etc/*` files; must run in isolated test environment/container.
- Assumes deterministic passwd/group/shadow ordering/content matching fixture files.
- Potential residue risk if trap/restore path is bypassed (e.g., external kill signals not handled here).

**Study notes**
- Inspect `data/*` fixtures to understand exact expected account metadata for `foo`.
- Check `common/config.sh` to confirm what `change_config` toggles regarding subid/subordinate ID features.
- Compare with neighboring `subids` tests to map intended matrix (file exists vs missing, feature enabled vs disabled).

