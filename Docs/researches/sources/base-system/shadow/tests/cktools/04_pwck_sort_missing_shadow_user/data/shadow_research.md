# Research: sources/base-system/shadow/tests/cktools/04_pwck_sort_missing_shadow_user/data/shadow

Source group: `group-004838-e48909f1f1d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/04_pwck_sort_missing_shadow_user/data/passwd`

- **Purpose**: Test fixture simulating an `/etc/passwd` input for a `pwck` scenario where at least one passwd user is missing in `shadow`.
- **Important symbols/configuration**:
  - Standard 7-field passwd format: `name:passwd:uid:gid:gecos:home:shell`.
  - `x` in field 2 indicates shadowed passwords.
  - Contains system users plus `foo` (`uid=1000`) and `Debian-exim` (`uid=102`).
  - `nobody` uses `uid/gid=65534`, common edge-case account.
- **Dependencies**:
  - Paired directly with the sibling `data/shadow` fixture.
  - Consumed by test tooling under `cktools`/`pwck` logic (cross-file account consistency check).
- **Integration role**:
  - Provides the authoritative account list that `pwck` should reconcile against `shadow`.
  - Key mismatch driver: `Debian-exim` exists here but not in `shadow`.
- **Risks / edge cases**:
  - If parser assumptions change (shell paths, empty GECOS/home fields), fixture behavior may shift.
  - Account ordering is meaningful for “sort” behavior tests; reordering lines could invalidate expected output.
- **Study notes**:
  - Verify expected test outcome specifically for missing `Debian-exim` shadow entry.
  - Confirm whether test asserts only detection, or also normalized/sorted diagnostic output order.

---

### FILE: `sources/base-system/shadow/tests/cktools/04_pwck_sort_missing_shadow_user/data/shadow`

- **Purpose**: Companion `/etc/shadow` fixture used to trigger passwd↔shadow inconsistency checks.
- **Important symbols/configuration**:
  - Standard 9-field shadow format: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - Locked/service accounts mostly use `*`; `foo` uses `!` (locked password).
  - `root` uses an MD5-crypt style hash prefix `$1$...` (legacy but valid fixture data).
  - `Debian-exim` entry is intentionally absent.
- **Dependencies**:
  - Must be interpreted together with the provided passwd file.
  - Relies on `pwck` logic that maps entries by username and checks one-to-one presence.
- **Integration role**:
  - Negative-test input establishing a missing-shadow-user condition while keeping most other users aligned.
  - Supports validation of message ordering/formatting in “sort” flavored checks.
- **Risks / edge cases**:
  - Date field values (`12977`, `12991`) are static historical values; tests should not depend on current date semantics.
  - Any accidental addition of `Debian-exim` would collapse the intended failure condition.
- **Study notes**:
  - Cross-check exact delta vs passwd: only `Debian-exim` should be missing.
  - If test fails unexpectedly, inspect whether tool treats `*` and `!` differently for account validity versus mere presence.

