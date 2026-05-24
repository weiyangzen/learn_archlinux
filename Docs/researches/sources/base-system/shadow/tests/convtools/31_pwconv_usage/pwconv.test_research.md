# Research: sources/base-system/shadow/tests/convtools/31_pwconv_usage/pwconv.test

Source group: `group-005117-e72936a8a507`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/convtools/31_pwconv_usage/config.txt`

**Purpose**
- No content is present, so this case defines no local config overrides in this file.

**Important symbols/configuration**
- None in-file.
- Effective behavior likely comes from shared harness defaults (`../../common/config.sh`) and fixture files under `config/`.

**Dependencies**
- Indirect only: test harness scripts that read this directory structure.

**Integration role**
- Serves as a placeholder/expected artifact for this test case directory.

**Risks**
- Empty file can be misleading if contributors expect per-test knobs here.
- If harness logic assumes non-empty config metadata, failures could be non-obvious (not visible from this snippet).

**Study notes**
- Confirm whether `config.txt` is optional by checking sibling tests and harness parsing rules.


### FILE: `sources/base-system/shadow/tests/convtools/31_pwconv_usage/pwconv.test`

**Purpose**
- Verifies `pwconv` can print its usage/help text and does not mutate account database files when invoked for help.

**Important symbols/configuration**
- `set -e`: abort on first failing command.
- `save_config`, `change_config`, `restore_config`: test-environment file snapshot/swap lifecycle from `../../common/config.sh`.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: ensures cleanup + failure status on early exit.
- `pwconv -h > tmp/usage.out`: captures help output.
- `diff -au data/usage.out tmp/usage.out`: golden-output check.
- `../../common/compare_file.pl ...`: validates `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged versus fixtures.

**Dependencies**
- Shell + core utils: `sh`, `diff`, `cat`, `rm`.
- External binary under test: `pwconv`.
- Harness libraries: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
- Fixture files: `data/usage.out`, `config/etc/{passwd,group,shadow,gshadow}`.

**Integration role**
- Belongs to `shadow` convtools tests as a regression guard for CLI help behavior and no-side-effects guarantees on critical auth files.

**Risks**
- Message mismatch: log says `pwconv -Z` but command uses `pwconv -h` (stale test text can confuse debugging).
- Help output assertions are brittle across localization/version wording changes.
- Uses real `/etc/*` paths; correctness depends on harness isolation (`change_config`) working reliably.

**Study notes**
- Inspect `data/usage.out` to see exact expected help contract.
- Review `config.sh` to confirm `/etc` redirection/sandbox mechanism and safety model.
- Verify whether `-h` output target stream (stdout vs stderr) is stable across versions.

