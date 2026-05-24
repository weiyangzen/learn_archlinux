# Research: sources/base-system/shadow/tests/subids/62_newusers_user_already_has_subuids/config/etc/gshadow

Source group: `group-007223-6d4c019d8b27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/62_newusers_user_already_has_subuids/config/etc/group`
- **Purpose:** Group database fixture for a `shadow` subids test case.
- **Important symbols/configuration:** Standard system groups plus `foo:x:1000:`; keeps `foo`’s primary GID defined.
- **Dependencies:** Must stay consistent with `passwd` (`foo` uses GID 1000) and `gshadow` entries.
- **Integration role:** Provides baseline `/etc/group` state when `newusers` is exercised in the “user already has subuids” scenario.
- **Risks:** UID/GID mismatch across files would cause unrelated failures and mask subuid-specific behavior.
- **Study notes:** Presence of many distro-like defaults suggests this is a realistic fixture, not a minimal synthetic one.

### FILE: `sources/base-system/shadow/tests/subids/62_newusers_user_already_has_subuids/config/etc/gshadow`
- **Purpose:** Shadowed group metadata companion to `group`.
- **Important symbols/configuration:** Matching group names; mostly `*` (no usable group password), with `foo:x::`.
- **Dependencies:** Name alignment with `/etc/group` is required by shadow tools.
- **Integration role:** Ensures group-shadow parsing is satisfied so test focus remains on subid handling.
- **Risks:** Missing `foo` or mismatched ordering/names can trigger group-account maintenance errors before subuid logic runs.
- **Study notes:** `x` placeholders indicate delegated/disabled group password semantics typical in test fixtures.

### FILE: `sources/base-system/shadow/tests/subids/62_newusers_user_already_has_subuids/config/etc/passwd`
- **Purpose:** User account fixture for the test environment.
- **Important symbols/configuration:** `foo:x:1000:1000:::/bin/false` defines target user; system accounts included; shells mostly non-login/service shells.
- **Dependencies:** `foo` must match `group` (GID 1000), `shadow` (password state), and `subuid` (preexisting subordinate IDs).
- **Integration role:** Establishes that user `foo` already exists before invoking `newusers`.
- **Risks:** If `foo` were absent or UID/GID changed, test intent (“already has subuids”) would shift to create-path behavior.
- **Study notes:** Empty GECOS/home fields for `foo` appear intentional to keep account minimal while still valid.

### FILE: `sources/base-system/shadow/tests/subids/62_newusers_user_already_has_subuids/config/etc/shadow`
- **Purpose:** Password-aging/authentication fixture for accounts in `passwd`.
- **Important symbols/configuration:** `foo:!:` and `Debian-exim:!:` locked; many service accounts `*`; root has empty password field in fixture context.
- **Dependencies:** Must mirror usernames from `passwd`.
- **Integration role:** Completes account database consistency so test execution reaches subid code paths.
- **Risks:** Username drift from `passwd` can cause account update/parsing failures unrelated to subuids.
- **Study notes:** Aging fields are uniform (`0:99999:7`) to reduce variable factors in the test.

### FILE: `sources/base-system/shadow/tests/subids/62_newusers_user_already_has_subuids/config/etc/subgid`
- **Purpose:** Subordinate GID fixture.
- **Important symbols/configuration:** File is empty.
- **Dependencies:** Parsed alongside `subuid` by subid-aware tools.
- **Integration role:** Isolates scenario to subordinate **UID** handling (no preexisting subgid ranges).
- **Risks:** If test logic unexpectedly assumes subgid presence, behavior may differ from full dual-subid setups.
- **Study notes:** Empty file is a strong signal the case is intentionally scoped to `subuid` conflict/existence behavior.

### FILE: `sources/base-system/shadow/tests/subids/62_newusers_user_already_has_subuids/config/etc/subuid`
- **Purpose:** Core fixture for subordinate UID allocations.
- **Important symbols/configuration:** `root:150000:10000` and `foo:200000:2000`; `foo` already owns a range.
- **Dependencies:** Depends on `passwd` user existence (`foo`, `root`) and drives `newusers` subuid branch decisions.
- **Integration role:** Encodes the precondition named by the test: target user already has subuids.
- **Risks:** Altering/removing `foo` range would invalidate scenario and potentially test a different code path (allocation vs. detection/no-op/error).
- **Study notes:** Range sizes differ (root 10000, foo 2000), useful for checking whether code preserves existing ranges instead of normalizing/reallocating.

