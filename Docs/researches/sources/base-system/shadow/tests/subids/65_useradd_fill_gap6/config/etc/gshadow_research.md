# Research: sources/base-system/shadow/tests/subids/65_useradd_fill_gap6/config/etc/gshadow

Source group: `group-007235-7ae7418dd94b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/65_useradd_fill_gap6/config/etc/group`
- **Purpose:** Static `/etc/group` fixture for a shadow `useradd` subid test case (`fill_gap6`), providing baseline GID namespace and group membership state.
- **Important symbols/config:** Classic Debian-like system groups (`root`..`users`), `nogroup` at GID `65534`, plus `crontab`=`101` and `Debian-exim`=`102`; all member lists empty.
- **Dependencies:** Must stay structurally aligned with matching entries in `gshadow`; indirectly referenced by `passwd` primary GIDs.
- **Integration role:** Defines occupied GID space so test logic can run `useradd`/subid allocation against a realistic but deterministic account DB.
- **Risks:** Drift vs `gshadow` or `passwd` can make failures ambiguous (group DB integrity vs subid allocator behavior).
- **Study notes:** Presence/ordering suggests fixture realism over minimalism; useful for testing allocator behavior when many low IDs are preoccupied.

### FILE: `sources/base-system/shadow/tests/subids/65_useradd_fill_gap6/config/etc/gshadow`
- **Purpose:** Secure-group companion fixture for `/etc/group`.
- **Important symbols/config:** One line per group; most passwords `*` (locked), while `crontab` and `Debian-exim` use `x`; admin/member fields empty.
- **Dependencies:** Should correspond 1:1 with `/etc/group` names for parser/consistency checks in shadow tools.
- **Integration role:** Ensures tests execute with both group databases present, matching real system behavior for shadow utilities.
- **Risks:** Password marker differences (`*` vs `x`) may be semantically relevant in some code paths; accidental edits can change test intent.
- **Study notes:** This file appears to validate that subid-focused tests still operate correctly with full group-shadow metadata.

### FILE: `sources/base-system/shadow/tests/subids/65_useradd_fill_gap6/config/etc/passwd`
- **Purpose:** Baseline `/etc/passwd` fixture describing existing users before `useradd` operations.
- **Important symbols/config:** System accounts with fixed UID/GID mappings; `nobody` at `65534`; `Debian-exim` at UID/GID `102`; non-login shells for service accounts (`/bin/false`, `/bin/sh` variants).
- **Dependencies:** Primary GIDs map into `/etc/group`; shadow password aging/state stored in `/etc/shadow`.
- **Integration role:** Supplies occupied UID/GID/account namespace and account-class mix (interactive/service/system) for deterministic test setup.
- **Risks:** If UID/GID occupancy changes, allocator behavior and expected gaps may shift, breaking `fill_gap6` expectations.
- **Study notes:** No regular human user entries besides `root`; this keeps focus on allocator logic rather than home-directory/profile side effects.

### FILE: `sources/base-system/shadow/tests/subids/65_useradd_fill_gap6/config/etc/shadow`
- **Purpose:** Password/aging companion fixture for `/etc/passwd`.
- **Important symbols/config:** `root` has empty password field; most system users `*` (locked), `Debian-exim` uses `!`; common aging tuple `12977/0/99999/7`.
- **Dependencies:** Must match usernames in `/etc/passwd`.
- **Integration role:** Enables shadow tools to run in a realistic environment where password aging fields exist, even though subid allocation is the primary test target.
- **Risks:** Authentication-state markers (`*`, `!`, empty) can affect behavior in unrelated code paths, potentially confounding failures if tests broaden scope.
- **Study notes:** Uniform aging values indicate fixture simplification; key variable is account presence, not password policy complexity.

### FILE: `sources/base-system/shadow/tests/subids/65_useradd_fill_gap6/config/etc/subgid`
- **Purpose:** Seed subordinate GID allocation state for subid gap-filling test.
- **Important symbols/config:** Single mapping `root:100000:599990001` (very large contiguous range starting at 100000).
- **Dependencies:** Consumed by shadow subid allocation logic (likely via `useradd`/libsubid path).
- **Integration role:** Establishes a preoccupied subgid block so allocator must reason about remaining/free gaps.
- **Risks:** Extremely large count can expose integer/overflow/edge-path issues; also makes expected-gap reasoning sensitive to parser limits.
- **Study notes:** The oversized range is likely intentional stress data for `fill_gap6`, not a typical production configuration.

### FILE: `sources/base-system/shadow/tests/subids/65_useradd_fill_gap6/config/etc/subuid`
- **Purpose:** Seed subordinate UID allocation state for same scenario.
- **Important symbols/config:** Single mapping `root:90000:5000` (occupies 90000–94999).
- **Dependencies:** Parsed by subuid allocator in shadow tooling.
- **Integration role:** Provides a smaller occupied region than `subgid`, likely to force distinct gap-selection behavior between UID/GID subid paths.
- **Risks:** If test expectations assume exact interval math, off-by-one handling in code/fixtures becomes critical.
- **Study notes:** Asymmetric `subuid` vs `subgid` ranges strongly suggests this case is about allocator gap preference/order rather than simple first-fit on identical datasets.

