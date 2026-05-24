# Research: sources/base-system/shadow/tests/convtools/19_pwconv_NIS/pwconv.test

Source group: `group-005081-aecde8194536`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/convtools/19_pwconv_NIS/config.txt`

### Purpose
Defines the test fixture scenario in one line: a user `foo` exists in passwd with a password and is **not** in shadow.

### Important symbols/configuration
- `user foo with a password, not in shadow`: declarative fixture input used by the test harness/config tooling.

### Dependencies
- Consumed indirectly by `change_config`/test setup logic from shared scripts (not shown here).
- Depends on the surrounding convtools test fixture parser format.

### Integration role
- Provides the initial account-state precondition that `pwconv` is expected to normalize into `/etc/shadow`.

### Risks
- Format is implicit; if fixture parser expectations change, this plain-text line may silently stop applying correctly.
- No inline metadata/versioning to validate the fixture schema.

### Study notes
- Track where this sentence-format fixture is parsed to confirm exact mapping into `/etc/passwd`/`/etc/shadow`.
- Verify whether NIS-specific behavior is actually modeled here or only by directory naming.

---

## `sources/base-system/shadow/tests/convtools/19_pwconv_NIS/pwconv.test`

### Purpose
Shell test validating `pwconv` behavior after removing `/etc/shadow`, then checking reconstructed account database files against expected outputs.

### Important symbols/configuration
- `set -e`: fail-fast on command errors.
- `log_start`, `log_status`: standardized test logging.
- `save_config` / `restore_config` / `change_config`: shared fixture lifecycle.
- `trap '... restore_config' 0`: ensures cleanup on exit/failure.
- `rm -f /etc/shadow`: forces missing-shadow starting state.
- `pwconv`: command under test.
- `../../common/compare_file.pl ...`: golden-file assertions for:
  - `/etc/passwd` vs `data/passwd`
  - `/etc/group` vs `config/etc/group`
  - `/etc/shadow` vs `data/shadow`
  - `/etc/gshadow` vs `config/etc/gshadow`

### Dependencies
- Shared test libs: `../../common/config.sh`, `../../common/log.sh`.
- Perl comparator: `../../common/compare_file.pl`.
- Expected fixture files under `data/` and `config/etc/`.
- System tool under test: `pwconv`.

### Integration role
- Part of Shadow’s convtools regression suite; exercises end-to-end conversion and validates no unintended changes in passwd/group/gshadow while shadow is regenerated.

### Risks
- Log title says `"pwconv removes the shadow only entries"` while file path/scenario focuses on missing shadow regeneration; potential naming mismatch can confuse intent.
- Writes directly to `/etc/*` in test environment; requires strict sandbox/isolation.
- Assertions are file-level snapshots; subtle semantic issues not represented in expected files may be missed.

### Study notes
- Confirm expected `data/passwd` and `data/shadow` contents to understand exact transformation rules for “password in passwd, absent in shadow”.
- Check nearby convtools tests for NIS-specific edge handling and whether this case is truly NIS-dependent.
- Review trap/restore behavior in shared scripts to ensure cleanup on both success and failure paths.

