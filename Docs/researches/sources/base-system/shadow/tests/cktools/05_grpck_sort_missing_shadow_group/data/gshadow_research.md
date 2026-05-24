# Research: sources/base-system/shadow/tests/cktools/05_grpck_sort_missing_shadow_group/data/gshadow

Source group: `group-004841-160d19fdbc73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/05_grpck_sort_missing_shadow_group/data/group`

- **Purpose**: Primary `group(5)` fixture for a `grpck` test case focused on consistency/sorting when a corresponding `gshadow` entry is missing.
- **Important symbols/config**:
  - Standard 4-field group records: `name:passwd:gid:members`.
  - Includes many system groups plus:
    - `users:x:100:foo` (explicit member list)
    - `Debian-exim:x:102:` (present here, absent in paired `gshadow`)
    - `foo:x:1000:`
  - `nogroup:x:65534:` sentinel-style high GID entry.
- **Dependencies**:
  - Parsed by Shadow’s `grpck` test tooling.
  - Semantically paired with the sibling `gshadow` fixture; correctness depends on cross-file name alignment.
- **Integration role**:
  - Acts as the authoritative group list for this scenario.
  - Provides the “extra group” (`Debian-exim`) that should trigger missing-`gshadow` handling in the checker.
- **Risks/edge signals**:
  - Cross-file drift is intentional here; in real data this would indicate account database inconsistency.
  - Any test logic that assumes strict one-to-one ordering may be sensitive once one side omits an entry.
- **Study notes**:
  - Key anomaly to track: `Debian-exim` exists only in `group`.
  - Verify expected behavior in this case from the test driver/expected output files (not shown here).

---

### FILE: `sources/base-system/shadow/tests/cktools/05_grpck_sort_missing_shadow_group/data/gshadow`

- **Purpose**: Companion `gshadow(5)` fixture used to validate how `grpck` reacts when a `group` entry has no shadow-group counterpart.
- **Important symbols/config**:
  - Standard 4-field shadow-group records: `name:passwd:admins:members`.
  - Most entries use `*` as password lock marker.
  - `crontab:x::` is a notable variant (`x` instead of `*`).
  - **Missing** `Debian-exim` entry compared with `group`.
- **Dependencies**:
  - Consumed jointly with `data/group` by `grpck`/cktools tests.
  - Behavior depends on reconciliation logic between `group` and `gshadow`.
- **Integration role**:
  - Supplies near-mirrored shadow-group data while deliberately omitting one group to create the test condition.
- **Risks/edge signals**:
  - Password marker heterogeneity (`*` vs `x`) could affect strict validators if test logic checks token classes.
  - Omission of `Debian-exim` is the central inconsistency under test.
- **Study notes**:
  - Compare this file’s group-name set against `group` to isolate expected diagnostics/fixups.
  - Confirm whether the test expects reporting only, auto-repair suggestion, or sorted output normalization.

