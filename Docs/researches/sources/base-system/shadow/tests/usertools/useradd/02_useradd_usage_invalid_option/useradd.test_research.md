# Research: sources/base-system/shadow/tests/usertools/useradd/02_useradd_usage_invalid_option/useradd.test

Source group: `group-007701-e0c4ec611572`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/useradd/02_useradd_usage_invalid_option/config.txt`

### Purpose
Defines the pre-test account/group state assumptions for this `useradd` negative-usage test fixture.

### Important symbols / configuration
- Commented credential notes:
  - root password: `rootF00barbaz`
  - myuser password: `myuserF00barbaz`
- Group topology for user `foo`, including intentionally inconsistent placement across files:
  - In `users` only in `/etc/group`
  - In `tty` only in `/etc/gshadow`
  - Member/admin combinations for `floppy`, `disk`, `fax`, `cdrom`

### Dependencies
- Consumed indirectly by test harness setup (`save_config` / `change_config` flow in common scripts), which appears to materialize `config/etc/*` baselines used later for file comparisons.

### Integration role
- Acts as fixture metadata for synthetic `/etc/{passwd,group,shadow,gshadow}` state.
- Supports invariant checking that `useradd --foo` does not mutate account databases.

### Risks
- If fixture generation from this description drifts from actual `config/etc/*` files, test intent and validation can diverge.
- Cross-file asymmetries (group vs gshadow only) are deliberate but fragile; future maintainers may “fix” them and weaken edge-case coverage.

### Study notes
- Treat this file as scenario documentation, not executable logic.
- Verify how `change_config` translates this into actual system file overlays when tracing failures.

---

## `sources/base-system/shadow/tests/usertools/useradd/02_useradd_usage_invalid_option/useradd.test`

### Purpose
Validates that `useradd` called with an invalid long option (`--foo`) fails correctly:
1. exits with status `2`
2. prints the expected usage text
3. leaves account/group databases unchanged

### Important symbols / configuration
- `set -e`: hard-fail on unexpected command errors.
- Common harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status ... "FAILURE"; restore_config' 0` for cleanup on any exit path.
- Core assertion block:
  - `useradd --foo 2>tmp/usage.out && exit 1 || { status=$?; }`
  - `test "$status" = "2"`
  - `diff -au data/usage.out tmp/usage.out`
- Postcondition checks:
  - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`

### Dependencies
- Runtime `useradd` binary from shadow toolset.
- Harness utilities/functions from `common/`.
- Golden output file `data/usage.out`.
- Perl comparator `../../../common/compare_file.pl`.
- Writable `tmp/` directory.

### Integration role
- Part of shadow’s usertools test suite; specifically covers CLI misuse/usage behavior.
- Guards contract that invalid-option handling is non-destructive to system account files.

### Risks
- Exact `diff` against usage text is brittle across localization, minor wording, or formatting changes.
- Assumes exit code `2` is stable API behavior.
- Uses real `/etc/*` paths under harness-controlled config switching; any harness failure risks host contamination or false negatives.
- `set -e` + shell boolean constructs can be subtle; future edits may accidentally alter control flow.

### Study notes
- On failure, first classify whether it is:
  1. semantic regression (exit code/behavior),
  2. message drift (`data/usage.out` stale),
  3. harness/environment issue (`change_config` not isolating files).
- The final `trap '' 0` is important to avoid double-restore after explicit success path cleanup.

