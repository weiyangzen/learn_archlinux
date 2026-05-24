# Research: sources/base-system/shadow/tests/subids/61_newusers_user_already_has_subgids/data/newusers.list

Source group: `group-007221-3eb3428f7952`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/61_newusers_user_already_has_subgids/data/group`
- **Purpose:** Baseline `/etc/group` fixture for the test case; defines system groups and a pre-existing `foo` group.
- **Important symbols/config:** `foo:x:1000:` aligns with `foo` user’s primary GID in `passwd`; standard low-ID system groups plus `nogroup:65534`.
- **Dependencies:** Must stay consistent with `passwd` (user primary GIDs) and `gshadow` (same group names).
- **Integration role:** Lets `newusers` run against an already-populated group database and validates behavior when target user/group already exist.
- **Risks:** Any mismatch between `group` and `passwd`/`gshadow` can cause failures unrelated to subid logic, masking true test intent.
- **Study notes:** Presence of `foo` here is key: this is not a “new account creation from empty state” scenario.

### FILE: `sources/base-system/shadow/tests/subids/61_newusers_user_already_has_subgids/data/gshadow`
- **Purpose:** Companion `/etc/gshadow` fixture matching `group`.
- **Important symbols/config:** Entries are mostly locked (`*`), with some `x`; `foo:x::` exists, confirming group-side shadow record for `foo`.
- **Dependencies:** Must have a 1:1 name set with `group`; parsed by shadow tools during account/group operations.
- **Integration role:** Ensures `newusers` path is exercised with realistic secure-group metadata present, not only plain `group`.
- **Risks:** Divergence from `group` membership or missing lines can trigger parser or consistency errors before subid checks.
- **Study notes:** This file mainly supports database consistency; no explicit admin/member lists are set.

### FILE: `sources/base-system/shadow/tests/subids/61_newusers_user_already_has_subgids/data/newusers.list`
- **Purpose:** Input payload for `newusers`.
- **Important symbols/config:** Single record `foo:fooPass:::User Foo - Gecos Field::/bin/sh`; targets username `foo` that already exists in fixtures.
- **Dependencies:** Consumed by `newusers`; expected semantics depend on existing `passwd`/`shadow`/subid state.
- **Integration role:** Drives the specific edge case under test (re-processing existing user with subid-related preconditions).
- **Risks:** Ambiguity of empty UID/GID/home fields means behavior depends on defaults and existing entries.
- **Study notes:** Because only one line is present, assertions likely isolate this exact user-state transition.

### FILE: `sources/base-system/shadow/tests/subids/61_newusers_user_already_has_subgids/data/passwd`
- **Purpose:** Baseline `/etc/passwd` fixture containing standard accounts plus existing `foo`.
- **Important symbols/config:** `foo:x:1000:1000:User Foo - Gecos Field::/bin/sh` matches `group` GID 1000 and `newusers.list` gecos/shell.
- **Dependencies:** Must stay coherent with `group`/`shadow`; read by `newusers` for existence and identity checks.
- **Integration role:** Establishes that `foo` is pre-existing, so test exercises update/conflict logic rather than first-time add path.
- **Risks:** If `foo` fields drift from `newusers.list`, failures may reflect account-update rules instead of subid behavior.
- **Study notes:** Empty home field for `foo` is deliberate fixture data and may affect default-home handling code paths.

### FILE: `sources/base-system/shadow/tests/subids/61_newusers_user_already_has_subgids/data/shadow`
- **Purpose:** Baseline `/etc/shadow` fixture with password-aging data and `foo` credentials.
- **Important symbols/config:** `foo:@PASS_DES fooPass@:@TODAY@:0:99999:7:::` uses test macros/placeholders (`@PASS_DES ...@`, `@TODAY@`) likely expanded by harness.
- **Dependencies:** Parsed by shadow suite; must align with `passwd` usernames.
- **Integration role:** Allows test to validate whether `newusers` preserves/updates shadow state when user already exists.
- **Risks:** Macro expansion dependency is critical; if harness substitution fails, test breaks for non-functional reasons.
- **Study notes:** Placeholder-based fixture indicates deterministic expected-hash/date handling in the test framework.

### FILE: `sources/base-system/shadow/tests/subids/61_newusers_user_already_has_subgids/data/subuid`
- **Purpose:** Subordinate UID allocation fixture for `foo`.
- **Important symbols/config:** `foo:100000:10000` grants a contiguous subuid range.
- **Dependencies:** Used by subid management logic tied to `newusers`/shadow subid code paths.
- **Integration role:** Demonstrates `foo` already has subordinate UID data before processing `newusers.list`.
- **Risks:** This work item does not include `subgid`; for a test named “user already has subgids,” that context is likely elsewhere in suite setup, so conclusions should be limited.
- **Study notes:** Key signal is pre-existing subid state for `foo`; test likely verifies no duplicate/incorrect reallocation behavior.

