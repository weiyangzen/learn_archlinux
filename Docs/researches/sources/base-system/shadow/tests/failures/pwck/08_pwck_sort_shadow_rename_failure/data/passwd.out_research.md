# Research: sources/base-system/shadow/tests/failures/pwck/08_pwck_sort_shadow_rename_failure/data/passwd.out

Source group: `group-005431-56f088ac6057`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/pwck/08_pwck_sort_shadow_rename_failure/data/passwd`
- **Purpose:** Input `/etc/passwd` fixture for a `pwck` failure test (`sort_shadow_rename_failure`).
- **Important symbols/config:** Standard 7-field passwd records; key ordering signal is `nobody` (`uid 65534`) appearing *before* `Debian-exim` (`102`) and `foo` (`1000`), i.e., not UID-sorted.
- **Dependencies:** Consumed by the `pwck` test harness as initial account database state.
- **Integration role:** Baseline used to verify that `pwck` attempts normalization/sorting across account files.
- **Risks exposed:** Mixed system/service accounts plus a high-UID `nobody` can reveal sort/rewrite behavior and potential partial-update edge cases.
- **Study notes:** Compare directly with `passwd.out`; the only meaningful change is account order near the tail.

### `sources/base-system/shadow/tests/failures/pwck/08_pwck_sort_shadow_rename_failure/data/passwd.out`
- **Purpose:** Expected post-run passwd content.
- **Important symbols/config:** `nobody` moved to the end, yielding UID-ascending tail (`Debian-exim` 102, `foo` 1000, `nobody` 65534).
- **Dependencies:** Used as golden output by test assertions.
- **Integration role:** Confirms passwd-side rewrite/sort happened even though overall operation later reports failure.
- **Risks exposed:** Demonstrates non-atomic behavior across passwd/shadow updates (passwd may be changed while shadow write fails).
- **Study notes:** This fixture is central for proving “partial success + global failure” semantics.

### `sources/base-system/shadow/tests/failures/pwck/08_pwck_sort_shadow_rename_failure/data/pwck.err`
- **Purpose:** Expected stderr for the injected rename failure path.
- **Important symbols/config:**  
  - `rename FAILURE tmp/shadow+ tmp/shadow`  
  - `pwck: failure while writing changes to tmp/shadow`
- **Dependencies:** Relies on test harness/fault injection that forces `rename()` failure on shadow temp-file commit.
- **Integration role:** Verifies exact diagnostic messaging for write-commit failures.
- **Risks exposed:** Error text is path-sensitive; brittle if temp naming or wording changes.
- **Study notes:** Indicates failure occurs at final commit/rename stage, not during parsing/validation.

### `sources/base-system/shadow/tests/failures/pwck/08_pwck_sort_shadow_rename_failure/data/shadow`
- **Purpose:** Input shadow database paired with `passwd`.
- **Important symbols/config:** Password markers include hash (`root`), locked/service markers (`*`, `!`), and standard aging fields (`lastchg:min:max:warn...`).
- **Dependencies:** Parsed and potentially reordered by `pwck` to align with passwd ordering.
- **Integration role:** Target file for the simulated rename failure (`tmp/shadow+ -> tmp/shadow`), driving this negative test.
- **Risks exposed:** Shadow write failures can leave passwd/shadow ordering inconsistent if passwd update already committed.
- **Study notes:** Entry order mirrors unsorted tail pattern (`nobody` before `Debian-exim`/`foo`), which likely triggers attempted shadow rewrite.

