# Research: sources/base-system/shadow/tests/subids/62_newusers_user_already_has_subuids/data/newusers.list

Source group: `group-007225-c83dfe5f72f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/62_newusers_user_already_has_subuids/data/group`
- **Purpose:** Baseline `/etc/group` fixture for the test environment.
- **Important symbols/config:** Includes many system groups plus `foo:x:1000:`; group names/GIDs must align with `passwd` and `gshadow`.
- **Dependencies & integration role:** Consumed with `gshadow` and `passwd` when `newusers` evaluates whether `foo` already exists and how primary group mapping behaves.
- **Risks:** Any mismatch of `foo` GID or missing group entry can shift failure mode away from subid logic to basic account/group consistency errors.
- **Study notes:** `foo` is already present before `newusers` runs, signaling this is not a clean-user-creation scenario.

### `sources/base-system/shadow/tests/subids/62_newusers_user_already_has_subuids/data/gshadow`
- **Purpose:** Shadow-group companion fixture for `group`.
- **Important symbols/config:** `foo:x::` exists; most others are locked with `*`; no members/admins listed.
- **Dependencies & integration role:** Must stay name-aligned with `group`; used by account/group update paths that touch secure group metadata.
- **Risks:** Divergence from `group` can cause test failures unrelated to subuid/subgid handling.
- **Study notes:** Presence of `foo` here reinforces that `foo` is preexisting in all major account databases.

### `sources/base-system/shadow/tests/subids/62_newusers_user_already_has_subuids/data/newusers.list`
- **Purpose:** Input line for `newusers`.
- **Important symbols/config:** `foo:fooPass:::User Foo - Gecos Field::/bin/sh` targets user `foo` with password/home/shell fields.
- **Dependencies & integration role:** Parsed by `newusers`; compared against existing `passwd/shadow` entries to decide create vs update behavior.
- **Risks:** Empty fields rely on defaulting rules; subtle parser/default changes can alter expected result.
- **Study notes:** Username matches an existing account, consistent with a duplicate/update-path test.

### `sources/base-system/shadow/tests/subids/62_newusers_user_already_has_subuids/data/passwd`
- **Purpose:** Baseline `/etc/passwd` fixture.
- **Important symbols/config:** Existing `foo:x:1000:1000:User Foo - Gecos Field::/bin/sh`.
- **Dependencies & integration role:** Primary identity source used with `group` and `shadow`; proves `foo` already exists before processing `newusers.list`.
- **Risks:** If UID/GID or shell/gecos differ from `newusers.list`, behavior may test profile updates rather than subid conflict handling.
- **Study notes:** `foo` entry closely mirrors `newusers.list`, minimizing unrelated diffs.

### `sources/base-system/shadow/tests/subids/62_newusers_user_already_has_subuids/data/shadow`
- **Purpose:** Baseline `/etc/shadow` fixture with templated expected password metadata.
- **Important symbols/config:** `foo:@PASS_DES fooPass@:@TODAY@:0:99999:7:::` uses test macros (`@PASS_DES ...@`, `@TODAY@`) instead of fixed hash/date.
- **Dependencies & integration role:** Coupled to test harness substitution/normalization; validates password aging/hash semantics during `newusers` handling.
- **Risks:** Macro expansion behavior is harness-sensitive; if not expanded consistently, failures may mask subid-specific intent.
- **Study notes:** Unlike most locked system accounts, `foo` is explicitly expected to have a computed password entry.

### `sources/base-system/shadow/tests/subids/62_newusers_user_already_has_subuids/data/subgid`
- **Purpose:** Existing subordinate GID allocation fixture.
- **Important symbols/config:** `foo:100000:10000` indicates `foo` already owns a subordinate GID range.
- **Dependencies & integration role:** Core to this test’s subid scenario; `newusers` subid allocation logic should detect/prevent inappropriate reallocation for existing user state.
- **Risks:** Without matching `subuid` context (not in this work item), coverage may be partial; interpretation depends on broader test harness expectations.
- **Study notes:** This is the key precondition supporting the case name “user already has subuids/subids.”

