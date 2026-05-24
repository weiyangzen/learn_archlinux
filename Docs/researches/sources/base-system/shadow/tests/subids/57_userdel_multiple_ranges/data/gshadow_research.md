# Research: sources/base-system/shadow/tests/subids/57_userdel_multiple_ranges/data/gshadow

Source group: `group-007205-54a5bd7de2bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/57_userdel_multiple_ranges/data/group`

- **Purpose**: Fixture `group` database for a Shadow test case (`57_userdel_multiple_ranges`) around `userdel` and subordinate ID cleanup behavior.
- **Important symbols/config**:
  - Standard `/etc/group` format: `name:passwd:gid:members`.
  - Contains many system groups plus `crontab` and `Debian-exim`.
  - Includes `root` group and normal Debian-style low GIDs; no explicit `roo` group.
- **Dependencies**:
  - Paired with `passwd`, `shadow`, `gshadow`, `subuid`, `subgid` in same fixture directory.
  - Consumed by Shadow test harness that stages these files as synthetic NSS/account DB inputs.
- **Integration role**:
  - Baseline group state before running `userdel`; helps verify primary/secondary group references remain consistent.
- **Risks/edge cases**:
  - Membership lists are sparse; tests depending on supplementary membership side effects may not be exercised.
  - If parser assumptions differ (ordering, missing groups), assertions could become brittle.
- **Study notes**:
  - Compare with `passwd` GIDs to detect orphaned or unmatched IDs (`sync` uses gid `65534` not explicitly named except `nogroup`).

---

### FILE: `sources/base-system/shadow/tests/subids/57_userdel_multiple_ranges/data/gshadow`

- **Purpose**: Secure group fixture (`/etc/gshadow`) matching the `group` file for the same test scenario.
- **Important symbols/config**:
  - Format: `name:passwd:admins:members`.
  - Most entries use `*`; `crontab` and `Debian-exim` use `x`.
  - `sys` and `adm` retain `root` in member/admin positions.
- **Dependencies**:
  - Must stay aligned with `group` entries for parser and consistency checks in Shadow tooling.
- **Integration role**:
  - Ensures `userdel` path can update/remove user references across both group stores.
- **Risks/edge cases**:
  - Divergence between `group` and `gshadow` can trigger behavior unrelated to subid cleanup, masking target assertions.
- **Study notes**:
  - No `roo` entry appears; useful when validating that near-name collisions are only in `subuid/subgid`, not group DB.

---

### FILE: `sources/base-system/shadow/tests/subids/57_userdel_multiple_ranges/data/passwd`

- **Purpose**: Fixture `/etc/passwd` user database for the `userdel` subordinate-range test.
- **Important symbols/config**:
  - Format: `user:passwd:uid:gid:gecos:home:shell`.
  - Includes `root` and multiple system users; includes `Debian-exim`; no `roo` user.
  - `root` UID/GID = `0`; `nobody` UID/GID = `65534`.
- **Dependencies**:
  - Cross-referenced by `shadow` for auth metadata and by `group/gshadow` for GID relationships.
- **Integration role**:
  - Defines existing accounts prior to `userdel`; target account likely `root` (implied by `subuid/subgid` entries).
- **Risks/edge cases**:
  - Deleting privileged/system users is atypical; test may intentionally stress protected paths.
  - Missing normal non-system users narrows behavior coverage.
- **Study notes**:
  - Key check is whether only exact user matches in subid files are modified, not similarly prefixed names (`roo`).

---

### FILE: `sources/base-system/shadow/tests/subids/57_userdel_multiple_ranges/data/shadow`

- **Purpose**: Fixture `/etc/shadow` aligned with `passwd` to emulate full account state during `userdel`.
- **Important symbols/config**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has a real hash; most system users `*`; `Debian-exim` is locked (`!`).
  - Common aging values (`0:99999:7`).
- **Dependencies**:
  - Must correspond one-to-one with users in `passwd`.
- **Integration role**:
  - Lets `userdel` run through normal account-file maintenance paths while test focus remains subid files.
- **Risks/edge cases**:
  - If user presence mismatches between `passwd` and `shadow`, failures may be unrelated to subordinate ID logic.
- **Study notes**:
  - Mostly control data; likely not the assertion target in this specific subids test.

---

### FILE: `sources/base-system/shadow/tests/subids/57_userdel_multiple_ranges/data/subgid`

- **Purpose**: Core fixture for subordinate GID range behavior under `userdel` with multiple ranges.
- **Important symbols/config**:
  - Format: `owner:start:count`.
  - Entries:
    - `roo:300000:10000`
    - `root:500000:1000`
  - Includes comment lines `#1`..`#4` (parser/noise tolerance).
- **Dependencies**:
  - Processed by Shadow subid helpers (libsubid/userdel cleanup path).
  - Paired with `subuid` for symmetric assertions.
- **Integration role**:
  - Validates exact-name deletion: removing `root` should not remove `roo` range.
- **Risks/edge cases**:
  - Prefix-collision (`roo` vs `root`) can expose buggy string matching (`strncmp`-style mistakes).
  - Comment preservation/rewrite behavior may vary depending on implementation.
- **Study notes**:
  - This file is likely the primary assertion surface for this test case.

---

### FILE: `sources/base-system/shadow/tests/subids/57_userdel_multiple_ranges/data/subuid`

- **Purpose**: Subordinate UID counterpart to `subgid`, testing same exact-match semantics.
- **Important symbols/config**:
  - Same structure and values as `subgid`:
    - `roo:300000:10000`
    - `root:500000:1000`
  - Leading comment lines `#1`..`#4`.
- **Dependencies**:
  - Parsed by subuid management routines invoked by `userdel`.
- **Integration role**:
  - Confirms UID-range cleanup mirrors GID-range cleanup and handles multiple/adjacent identity patterns safely.
- **Risks/edge cases**:
  - Any non-exact match bug could delete both lines or wrong line.
  - Rewrite stability (comments/order) may affect strict fixture diff assertions.
- **Study notes**:
  - Pairwise comparison with post-test output should verify: `root` removed, `roo` retained, comments intact (if expected by harness).

