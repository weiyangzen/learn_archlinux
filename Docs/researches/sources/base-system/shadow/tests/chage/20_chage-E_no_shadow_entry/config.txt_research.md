# Research: sources/base-system/shadow/tests/chage/20_chage-E_no_shadow_entry/config.txt

Source group: `group-004605-bb3dfb47ccd5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chage/20_chage-E_no_shadow_entry/chage.test`

### Purpose
Regression/integration test for `chage -E` behavior when the target user (`bin`) has no existing `/etc/shadow` entry. It verifies that running `chage` both applies the expiry date and creates the missing shadow entry.

### Important symbols / configuration
- `set -e`: fail fast on any command error.
- `. ../../common/config.sh`, `. ../../common/log.sh`: imports shared test harness functions.
- `save_config` / `restore_config` / `change_config`: snapshot, mutate, and restore system auth files for isolated testing.
- `trap '...restore_config' 0`: ensures cleanup on exit and marks failure unless success path clears trap.
- `chage -E 2011-09-11 bin`: operation under test.
- `../../common/compare_file.pl <expected> <actual>`: golden-file assertions for:
  - `/etc/passwd` (expected `data/passwd`)
  - `/etc/group` (expected `config/etc/group`)
  - `/etc/shadow` (expected `data/shadow`)
  - `/etc/gshadow` (expected `config/etc/gshadow`)

### Dependencies
- Shadow test harness scripts and Perl comparator.
- Writable test environment with `/etc/{passwd,group,shadow,gshadow}` managed by harness.
- Test fixtures under `data/` and `config/etc/`.

### Integration role
Part of the `shadow` project’s `chage` test suite; validates data-file consistency across all account DB files after account-aging changes, especially missing-shadow-entry recovery.

### Risks / edge considerations
- Hard-coded date and user (`bin`) make fixture assumptions strict.
- Uses shell `trap ... 0` pattern; relies on explicit success path to clear failure trap.
- Touches system-like account files; incorrect harness isolation could be destructive outside test env.

### Study notes
- Good example of end-to-end CLI behavior verification via full file snapshots rather than single-field checks.
- Confirms non-target files (`group`, `gshadow`) remain unchanged while `shadow`/`passwd` match expectations.

---

## FILE: `sources/base-system/shadow/tests/chage/20_chage-E_no_shadow_entry/config.txt`

### Purpose
Minimal fixture input defining supplemental group state for this test scenario.

### Important symbols / configuration
- `group foo, GID 1000`: declares one group entry used by harness-generated `/etc/group`/`/etc/gshadow` fixtures.

### Dependencies
- Parsed by shared test config machinery (`change_config` flow from common scripts).

### Integration role
Provides deterministic baseline group data so file comparisons can assert no unintended group/gshadow changes.

### Risks / edge considerations
- Sparse fixture: if harness behavior changes, minimal config might omit assumptions implicitly required elsewhere.

### Study notes
- This test intentionally isolates the `chage`/shadow-entry behavior; group config is only baseline scaffolding.

