# Research: sources/base-system/shadow/tests/libsubid/02_get_subid_owners/config/etc/subuid

Source group: `group-006303-56a7fcb25e05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/libsubid/02_get_subid_owners/config/etc/passwd`

- **Purpose**
  - Test fixture for user-name resolution in `libsubid` owner lookup tests (`02_get_subid_owners`).
  - Provides a realistic `/etc/passwd` with many system users plus target users (`foo`, `root`).

- **Important symbols/configuration**
  - Standard passwd schema: `name:x:uid:gid:gecos:home:shell`.
  - Key identities for this test set:
    - `root` → UID/GID `0`.
    - `foo` → UID/GID `1000`, shell `/bin/false`.
  - Many Debian-style service accounts are present to simulate non-trivial account namespace.

- **Dependencies**
  - Parsed by libc/NSS-style passwd readers (or test harness equivalents).
  - Indirectly tied to `subuid`/`subgid` files where owners are referenced by name.

- **Integration role**
  - Acts as authoritative username source for matching subid owners listed in companion files.
  - Ensures owner resolution is tested against realistic account data, not minimal synthetic entries.

- **Risks / edge cases**
  - If parser assumes only minimal accounts, large fixture may expose ordering/scan assumptions.
  - If test environment accidentally uses host NSS instead of this fixture, outcomes may drift.

- **Study notes**
  - Focus on how `foo` and `root` are resolved; other users are mostly background realism.
  - Verify whether code path requires valid shell/home fields or only name/uid mapping.

---

## FILE: `sources/base-system/shadow/tests/libsubid/02_get_subid_owners/config/etc/subgid`

- **Purpose**
  - Fixture for subordinate **group** ID ownership mapping in `get_subid_owners` tests.

- **Important symbols/configuration**
  - Format: `owner:start_id:count`.
  - Entries:
    - `foo:200000:10000`
    - `root:500000:1000`

- **Dependencies**
  - Depends on owner names existing in `/etc/passwd` (`foo`, `root`).
  - Parsed by libsubid/subid file readers.

- **Integration role**
  - Provides deterministic subgid ownership records for lookup/enumeration behavior checks.

- **Risks / edge cases**
  - No overlap between listed ranges here; may not stress overlap conflict logic for GID path.
  - Name-based ownership means failures can come from passwd lookup, not subgid parsing alone.

- **Study notes**
  - Compare behavior with `subuid` where overlap exists; this file is a cleaner baseline case.

---

## FILE: `sources/base-system/shadow/tests/libsubid/02_get_subid_owners/config/etc/subuid`

- **Purpose**
  - Fixture for subordinate **user** ID ownership mapping, including multi-range and overlap cases.

- **Important symbols/configuration**
  - Format: `owner:start_id:count`.
  - Entries:
    - `foo:300000:10000`
    - `foo:400000:10000`
    - `foo:500000:10000`
    - `root:500000:1000`
  - `foo` has multiple ranges; one overlaps `root` at `500000+`.

- **Dependencies**
  - Owner name resolution via `/etc/passwd`.
  - Subuid parser behavior for repeated owners and overlapping allocations.

- **Integration role**
  - Drives tests for owner retrieval semantics when:
    - one owner has multiple ranges,
    - multiple owners map to intersecting ranges.

- **Risks / edge cases**
  - Overlap (`foo` vs `root`) can produce ambiguous owner results depending on API contract.
  - Order-sensitive parsing could change returned owner list if implementation is not stable.

- **Study notes**
  - Critical file for understanding expected behavior of `get_subid_owners`: whether it returns all owners, first match, or deterministic ordering in overlap scenarios.

