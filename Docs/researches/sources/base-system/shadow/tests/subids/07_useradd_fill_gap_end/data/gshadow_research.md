# Research: sources/base-system/shadow/tests/subids/07_useradd_fill_gap_end/data/gshadow

Source group: `group-007005-764d49719f36`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/07_useradd_fill_gap_end/data/group`
- **Purpose:** Baseline `/etc/group` fixture for a `useradd` subid test scenario.
- **Important symbols/config:** Standard system groups plus `foo:x:1000:`; group IDs are mostly canonical Debian-style values; `nogroup` at `65534`.
- **Dependencies:** Must align with `gshadow` (same group names) and `passwd` (primary GIDs used by users, especially `foo`).
- **Integration role:** Provides group namespace that `useradd` and account DB update logic read/write during test execution.
- **Risks:** Any mismatch with `gshadow`/`passwd` or accidental GID renumbering can cause false failures unrelated to subid allocation logic.
- **Study notes:** `foo` already exists as group 1000, so this fixture is testing behavior with preexisting non-system identity data.

### FILE: `sources/base-system/shadow/tests/subids/07_useradd_fill_gap_end/data/gshadow`
- **Purpose:** Companion `/etc/gshadow` fixture to keep secure group metadata in sync with `group`.
- **Important symbols/config:** Most entries use `*` (non-usable group password); `crontab` and `Debian-exim` use `x`; `foo:!::` indicates locked group password.
- **Dependencies:** One-to-one name correspondence with `group` is required.
- **Integration role:** Ensures group database consistency checks pass before subuid/subgid-specific assertions run.
- **Risks:** Divergence from `group` (missing/extra groups) can fail earlier than the target logic and mask subid behavior.
- **Study notes:** Locked `foo` entry suggests the fixture emphasizes account existence over interactive group-password use.

### FILE: `sources/base-system/shadow/tests/subids/07_useradd_fill_gap_end/data/passwd`
- **Purpose:** Baseline `/etc/passwd` fixture containing system users and preexisting user `foo`.
- **Important symbols/config:** `foo:x:1000:1000::/tmp/foo:/bin/foobar` is intentionally nonstandard (`/bin/foobar` shell); `Debian-exim` uses `/bin/false`; `nobody` at `65534`.
- **Dependencies:** `foo` UID/GID must match `group`; corresponding password-aging state lives in `shadow`.
- **Integration role:** Provides user namespace for `useradd` test path that manipulates subordinate ID maps.
- **Risks:** Nonexistent shell paths can break tests if execution/path validation is enabled; UID/GID drift would invalidate fixture assumptions.
- **Study notes:** Presence of `foo` indicates test likely exercises adding another account relative to existing regular-user ranges.

### FILE: `sources/base-system/shadow/tests/subids/07_useradd_fill_gap_end/data/shadow`
- **Purpose:** Baseline `/etc/shadow` fixture with password lock/aging metadata.
- **Important symbols/config:** `foo:!:@TODAY@:0:99999:7:12:13849:` uses `@TODAY@` placeholder (test-time substitution), locked password `!`, warn `7`, inactive `12`, expire `13849`.
- **Dependencies:** Usernames must match `passwd`; `@TODAY@` depends on harness preprocessing.
- **Integration role:** Supports deterministic age/expiry checks while focusing the test on subid assignment behavior.
- **Risks:** If `@TODAY@` is not substituted, parser/expectation failures occur; inconsistent aging fields may trigger unrelated account-validity failures.
- **Study notes:** Dynamic date token is a key clue this fixture is designed for reproducible time-sensitive assertions.

### FILE: `sources/base-system/shadow/tests/subids/07_useradd_fill_gap_end/data/subgid`
- **Purpose:** Baseline `/etc/subgid` subordinate GID allocation map.
- **Important symbols/config:**  
  - `root:100000:599990001`  
  - `foo:600090001:10000`
- **Dependencies:** Semantics mirror `subuid`; entries tie back to users present in `passwd`.
- **Integration role:** Primary input for testing `useradd` gap/end allocation behavior for subordinate group IDs.
- **Risks:** Off-by-one interpretation of `count` vs end-address can mislead expected “gap/end” calculations.
- **Study notes:** Data is arranged to probe allocator boundary behavior near the transition from a very large range to a smaller following range.

### FILE: `sources/base-system/shadow/tests/subids/07_useradd_fill_gap_end/data/subuid`
- **Purpose:** Baseline `/etc/subuid` subordinate UID allocation map.
- **Important symbols/config:**  
  - `root:100000:599990001`  
  - `foo:600090001:10000`
- **Dependencies:** Should stay logically aligned with `subgid` for symmetric subid behavior.
- **Integration role:** Core fixture for `useradd` subordinate UID range selection in this test case.
- **Risks:** Boundary math and allocator policy differences (first-fit/end-fit) can produce subtle expected-output mismatches.
- **Study notes:** The near-boundary layout is intentional for validating range placement logic, not generic account provisioning.

