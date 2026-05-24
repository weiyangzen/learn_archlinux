# Research: sources/base-system/shadow/tests/usertools/useradd/01_useradd_usage/useradd.test

Source group: `group-007697-d6153d722703`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/useradd/01_useradd_usage/config.txt`

### Purpose
Defines the fixture state description for this `useradd` usage test case.

### Important symbols / configuration
- Password comments indicate test fixture credentials are known but not exercised here.
- Group membership/admin lines for `foo` describe intentionally asymmetric data across:
  - `/etc/group` only
  - `/etc/gshadow` only
  - both files
- This looks designed to preserve and verify nuanced group/gshadow relationships during test setup/restore.

### Dependencies
- Consumed indirectly by the test harness/common config utilities (`save_config`, `change_config`, `restore_config`) and expected config snapshots under `config/etc/*`.

### Integration role
- Serves as fixture metadata for the test directory; supports reproducible baseline system account/group files before `useradd -h` is run.

### Risks
- If fixture interpretation in common scripts changes, this metadata can drift from actual generated `config/etc/*`.
- Subtle group/gshadow asymmetries are easy to break in future fixture edits.

### Study notes
- The key detail is not credentials but the mixed group/gshadow presence patterns; they likely protect against regressions in account database handling.

---

## `sources/base-system/shadow/tests/usertools/useradd/01_useradd_usage/useradd.test`

### Purpose
Validates that `useradd -h` prints the expected usage text and does not mutate account database files.

### Important symbols / configuration
- `set -e`: fail fast on command errors.
- `trap '... restore_config' 0`: always restore fixture files on exit; logs failure unless success path clears trap.
- Common harness calls:
  - `save_config`
  - `change_config`
  - `restore_config`
  - `log_start`, `log_status`
- Core assertions:
  1. `useradd -h > tmp/usage.out`
  2. `diff -au data/usage.out tmp/usage.out`
  3. `compare_file.pl` checks `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged vs `config/etc/*`.

### Dependencies
- Shell runtime (`/bin/sh`).
- Shared test libs: `../../../common/config.sh`, `../../../common/log.sh`.
- Perl comparator: `../../../common/compare_file.pl`.
- Golden file: `data/usage.out`.
- Writable `tmp/` directory.

### Integration role
- A behavioral/CLI contract test in Shadow’s `usertools/useradd` suite.
- Confirms help output stability and side-effect safety for a non-mutating command path.

### Risks
- Output diff is brittle across upstream wording changes, build options, localization, or platform-specific help formatting.
- Redirection captures stdout only; if help text moves to stderr, test may fail unexpectedly.
- Requires controlled fixture environment and permissions to compare system files.

### Study notes
- This test is primarily a regression guard for CLI UX and “no file mutation” guarantees.
- The post-command file comparisons are as important as the usage-text diff.

