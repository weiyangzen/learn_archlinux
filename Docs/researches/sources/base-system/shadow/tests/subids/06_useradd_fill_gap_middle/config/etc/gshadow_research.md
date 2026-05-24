# Research: sources/base-system/shadow/tests/subids/06_useradd_fill_gap_middle/config/etc/gshadow

Source group: `group-006999-9a21966be9c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/06_useradd_fill_gap_middle/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a shadow test environment.
- **Important configuration:** Standard Debian-style system groups with fixed GIDs (`root:0`, `users:100`, `nogroup:65534`, service groups like `www-data:33`, `Debian-exim:102`).
- **Dependencies:** Must stay consistent with `/etc/gshadow` (same group names) and with `/etc/passwd` primary GIDs.
- **Integration role:** Provides deterministic group namespace so subid allocation behavior is tested without group-resolution noise.
- **Risks:** Name/GID mismatch vs `gshadow` or `passwd` can cause unrelated lookup/validation failures and mask subid-specific behavior.
- **Study notes:** No user-specific custom groups here; fixture intentionally looks like a minimal real system image.

### FILE: `sources/base-system/shadow/tests/subids/06_useradd_fill_gap_middle/config/etc/gshadow`
- **Purpose:** Shadow group counterpart to `/etc/group`.
- **Important configuration:** Mostly locked entries (`*`), with `crontab` and `Debian-exim` using `x`; no explicit admins/members listed.
- **Dependencies:** Entry names/order should align with `/etc/group`.
- **Integration role:** Ensures group shadow DB exists and is parseable during `useradd` test runs.
- **Risks:** Divergence from `/etc/group` may trigger group DB consistency errors unrelated to subuid/subgid logic.
- **Study notes:** Password/admin/member fields are effectively inert here; this is a structural fixture, not a permissions test.

### FILE: `sources/base-system/shadow/tests/subids/06_useradd_fill_gap_middle/config/etc/passwd`
- **Purpose:** Baseline account database for the test sandbox.
- **Important configuration:** System/service users only; includes `root`, typical daemon accounts, `nobody`, and `Debian-exim`. Shells are mostly non-interactive (`/bin/sh`, `/bin/false`).
- **Dependencies:** Must align with `/etc/shadow` (same usernames) and `/etc/group` (primary GID references).
- **Integration role:** Establishes existing UID/GID landscape so `useradd` behavior is focused on subordinate ID allocation.
- **Risks:** Username mismatch with `shadow` or missing primary groups can produce setup failures before subid logic is exercised.
- **Study notes:** No pre-existing regular user accounts shown, reducing ambiguity about who receives new subid ranges.

### FILE: `sources/base-system/shadow/tests/subids/06_useradd_fill_gap_middle/config/etc/shadow`
- **Purpose:** Password-aging/auth shadow data corresponding to `/etc/passwd`.
- **Important configuration:** Most entries locked (`*`), `Debian-exim` disabled (`!`), `root` has empty hash field; standard aging fields present.
- **Dependencies:** Must remain synchronized with `/etc/passwd` usernames.
- **Integration role:** Completes account DB integrity so account-management tools run in a realistic mode.
- **Risks:** Missing/shuffled entries can cause user management commands to fail for reasons unrelated to subid gap filling.
- **Study notes:** Authentication state is not the target; consistency is the key property for this fixture.

### FILE: `sources/base-system/shadow/tests/subids/06_useradd_fill_gap_middle/config/etc/subgid`
- **Purpose:** Subordinate GID allocation fixture for the test case.
- **Important configuration:**  
  - `root:100000:100000` (range `100000-199999`)  
  - `root:210000:10000` (range `210000-219999`)  
  - **Gap in middle:** `200000-209999` (size `10000`)
- **Dependencies:** Behavior should mirror `/etc/subuid` for comparable subordinate ID policy.
- **Integration role:** Core test input for “fill gap middle” behavior; likely expects allocator to reuse the interior free block.
- **Risks:** Off-by-one/range math bugs, unsorted-processing assumptions, or append-only allocation logic could skip the middle gap.
- **Study notes:** This file is the strongest direct signal of the scenario encoded by test name `06_useradd_fill_gap_middle`.

### FILE: `sources/base-system/shadow/tests/subids/06_useradd_fill_gap_middle/config/etc/subuid`
- **Purpose:** Subordinate UID allocation fixture, parallel to `subgid`.
- **Important configuration:** Same two root-owned ranges and same middle gap (`200000-209999`).
- **Dependencies:** Should remain semantically aligned with `/etc/subgid`; consumed by tools handling subordinate UID assignment.
- **Integration role:** Together with `subgid`, validates whether `useradd` chooses free interior subid space rather than only trailing space.
- **Risks:** If allocator behavior differs between UID/GID paths, tests may pass for one file and fail for the other; overlap checks are critical.
- **Study notes:** The paired structure suggests the test is checking consistent gap-filling policy across both subordinate UID and GID allocators.

