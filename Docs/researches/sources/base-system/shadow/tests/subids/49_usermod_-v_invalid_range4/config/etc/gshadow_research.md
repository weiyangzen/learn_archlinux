# Research: sources/base-system/shadow/tests/subids/49_usermod_-v_invalid_range4/config/etc/gshadow

Source group: `group-007171-7c4593fe32e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Static group database fixture for a `shadow` test case (`49_usermod_-v_invalid_range4`), providing baseline UNIX groups while targeting user `foo`.
- **Important symbols/config:** `foo` has primary group `foo:x:1000:` and appears in supplementary groups (`adm`, `lp`, `fax`, `floppy`, `users`). System groups are mostly Debian-like defaults.
- **Dependencies:** Must stay coherent with `passwd` (GID mapping) and `gshadow` (group security/admin/member metadata).
- **Integration role:** Establishes identity/group context before `usermod` test logic touches subordinate ID files.
- **Risks:** Group membership mismatches versus `gshadow` can introduce side effects in tests not strictly scoped to subids.
- **Study notes:** Check whether test assertions ever consult supplementary memberships; if not, most entries are likely background noise.

### `config/etc/gshadow`
- **Purpose:** Shadowed group metadata counterpart to `group`, used by group-aware tools during test execution.
- **Important symbols/config:** Many entries use `*` (locked/no usable group password). Some entries define admins/members (e.g., `adm:*::root,foo`, `fax:*:foo:foo`).
- **Dependencies:** Parsed in tandem with `group`; consistency is expected by some tooling, even if test focus is subids.
- **Integration role:** Completes account DB realism so `usermod` runs in a plausible system state.
- **Risks:** Noticeable drift from `group` membership/admin data may affect tools that reconcile both files.
- **Study notes:** If failures look unrelated to subuid ranges, verify whether parser/consistency checks on `gshadow` are being triggered first.

### `config/etc/passwd`
- **Purpose:** User account fixture; defines `foo` as the target local account (`uid=1000`, `gid=1000`).
- **Important symbols/config:** `foo:x:1000:1000::/home/foo:/bin/false`; many standard system users are present for realistic namespace occupancy.
- **Dependencies:** Must align with `shadow` (same usernames) and `group` (primary GID existence).
- **Integration role:** Provides the canonical account record that `usermod` modifies/validates.
- **Risks:** If `foo` is missing or UID/GID diverges from expectations, subid tests can fail for wrong reasons.
- **Study notes:** Confirm test harness explicitly targets `foo`; this fixture is clearly centered on that user.

### `config/etc/shadow`
- **Purpose:** Password-aging/auth backend for `passwd` entries.
- **Important symbols/config:** `foo:!:` indicates locked password; most system accounts use `*`; `root` has a hash.
- **Dependencies:** Username set must match `passwd`.
- **Integration role:** Ensures account-management commands run with complete shadow state in test environment.
- **Risks:** Incomplete username parity with `passwd` would cause account lookup/modification errors before subid logic.
- **Study notes:** Authentication state is likely irrelevant to `-v` range validation, but structural validity is prerequisite.

### `config/etc/subgid`
- **Purpose:** Subordinate GID allocation fixture.
- **Important symbols/config:** Single range for `foo`: `100000:10000`.
- **Dependencies:** Consumed by shadow subid handling (`usermod`/libsubid path), keyed by username in `passwd`.
- **Integration role:** Baseline subordinate group-ID state for mutation/validation tests.
- **Risks:** Minimal file lowers ambiguity, but interactions with `subuid` may still matter depending on command flags.
- **Study notes:** Compare with `subuid` to understand whether test checks asymmetry (single subgid vs multiple subuid ranges).

### `config/etc/subuid`
- **Purpose:** Subordinate UID allocation fixture; likely the primary object for `usermod -v` invalid-range testing.
- **Important symbols/config:** Two ranges for `foo`: `100000:10000` and `200000:10000`.
- **Dependencies:** Parsed by subid management logic; linked to existing `foo` account.
- **Integration role:** Pre-populated multi-range state to exercise validation when adding/removing/changing subuid ranges.
- **Risks:** Multiple entries can expose edge cases (duplicate owner handling, ordering assumptions, overlap/format checks).
- **Study notes:** The “invalid_range4” case likely depends on this dual-range baseline; inspect companion test script for exact invalid range input and expected exit/error text.

