# Research: sources/base-system/shadow/tests/subids/63_useradd_fill_gap4/config/etc/gshadow

Source group: `group-007227-f58cf5e801e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/63_useradd_fill_gap4/config/etc/group`
**Purpose**
- Static `/etc/group` fixture for a shadow test environment, providing baseline system groups and GIDs.

**Important symbols/configuration**
- Canonical group entries: `name:x:GID:members`.
- Includes low/system GIDs (`root:0`, `daemon:1`, etc.) and higher service groups (`crontab:101`, `Debian-exim:102`).

**Dependencies**
- Must align with `/etc/gshadow` by group name and general group set.
- Referenced by `useradd`/`group` resolution logic in tests (likely via local file NSS).

**Integration role**
- Supplies stable group namespace so subid-related behavior is tested without group-DB noise.

**Risks**
- Any mismatch with `gshadow` can cause test failures unrelated to subid logic.
- Sparse/non-contiguous GIDs are intentional but can hide accidental parser assumptions.

**Study notes**
- Check whether tests require exact ordering or only presence.
- Verify no implicit dependency on missing GID slots.

---

### FILE: `sources/base-system/shadow/tests/subids/63_useradd_fill_gap4/config/etc/gshadow`
**Purpose**
- Companion secure group database fixture matching `/etc/group`.

**Important symbols/configuration**
- Format: `group:passwd:admins:members`.
- Most entries use `*` (locked/no usable group password), while `crontab` and `Debian-exim` use `x`.

**Dependencies**
- Paired with `/etc/group`; tools may validate consistency across both files.

**Integration role**
- Ensures group security metadata exists during `useradd` test execution.

**Risks**
- Divergence from `/etc/group` names can cause lookup/validation errors.
- Mixed `*` vs `x` markers may matter if code paths interpret password-field semantics.

**Study notes**
- Confirm parser behavior for `*` and `x` is not conflated in tests.

---

### FILE: `sources/base-system/shadow/tests/subids/63_useradd_fill_gap4/config/etc/passwd`
**Purpose**
- Baseline `/etc/passwd` fixture with system users for isolated test runs.

**Important symbols/configuration**
- Standard fields: `user:x:UID:GID:GECOS:home:shell`.
- Contains core system/service users and `nobody` (`65534`), plus `Debian-exim` (`UID/GID 102`).

**Dependencies**
- Should align with `/etc/shadow` by username.
- GIDs should map to groups in `/etc/group`.

**Integration role**
- Provides deterministic account namespace before invoking `useradd` in subid tests.

**Risks**
- User/group mismatches could fail account creation tests for the wrong reason.
- Service shells (`/bin/false`, `/bin/sh`) are likely irrelevant here but can affect auth-related paths.

**Study notes**
- Verify the test does not depend on any non-listed user being present.

---

### FILE: `sources/base-system/shadow/tests/subids/63_useradd_fill_gap4/config/etc/shadow`
**Purpose**
- Password-aging/security fixture corresponding to `/etc/passwd`.

**Important symbols/configuration**
- Format: `user:hash:lastchg:min:max:warn:inactive:expire:flag`.
- Mostly locked (`*`), `Debian-exim` uses `!`; `root` has empty hash in this fixture.

**Dependencies**
- Must remain synchronized with `/etc/passwd` usernames.

**Integration role**
- Completes account DB set needed by shadow utilities during test setup.

**Risks**
- Empty `root` hash is test-fixture-sensitive and can be dangerous outside isolation.
- Username mismatch with `passwd` can trigger unrelated failures.

**Study notes**
- Focus on subid allocator behavior, not authentication semantics, unless failures indicate shadow parsing issues.

---

### FILE: `sources/base-system/shadow/tests/subids/63_useradd_fill_gap4/config/etc/subgid`
**Purpose**
- Seed subordinate GID allocation state for test execution.

**Important symbols/configuration**
- Single range: `root:100000:599990001` (owner `root`, start, count).

**Dependencies**
- Consumed by shadow subid allocation logic (`useradd` + subid helpers).
- Likely bounded by global subid policy (e.g., limits defined elsewhere, not shown here).

**Integration role**
- Establishes a near-saturated/large existing subgid map to exercise allocation edge behavior.

**Risks**
- Very large range can expose integer/overflow or boundary bugs.
- If test expects both subuid/subgid symmetry, asymmetry here may be intentional and should not be “fixed”.

**Study notes**
- Confirm allocator handles huge counts and end-of-range math correctly.

---

### FILE: `sources/base-system/shadow/tests/subids/63_useradd_fill_gap4/config/etc/subuid`
**Purpose**
- Primary subordinate UID fixture for the `useradd_fill_gap4` scenario.

**Important symbols/configuration**
- Two ranges for `root`:
  - `root:100000:599990001`
  - `root:600100001:10000` (commented as “after max”).
- Supports multiple ranges per same owner.

**Dependencies**
- Parsed by subuid allocation code; behavior likely influenced by configured min/max/count policy outside this file.

**Integration role**
- Crafts a boundary case with a large occupied region and another range beyond a max threshold, to validate gap-selection logic during `useradd`.

**Risks**
- Off-by-one errors around `start + count - 1` boundaries are likely target failure modes.
- Parser/allocator might incorrectly include “after max” range when searching valid allocation space.

**Study notes**
- Key thing to verify in code: candidate-gap computation respects configured max bounds and still finds valid in-range gaps.
- Also verify multiple entries for one owner are merged/iterated correctly, not overwritten.

