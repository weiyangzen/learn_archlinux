# Research: sources/base-system/shadow/tests/grouptools/gpasswd/41_gpasswd_remove_user_from_group-no_gshadow_file/config/etc/gshadow

Source group: `group-005899-67a25d69bdae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
**Purpose**
- Baseline group database for a `gpasswd` test case focused on removing `foo` from a group when `gshadow` is absent at runtime (per test name).

**Important symbols / configuration**
- `users:password:100:foo` is the key fixture:
  - Group name `users`, GID `100`.
  - Non-`x` group password field (`password`) is intentionally explicit.
  - Member list includes `foo`, the expected removal target.
- `foo:x:1000:` creates a separate primary group for user `foo`.
- Many standard system groups are present to simulate realistic `/etc/group` content.

**Dependencies**
- Must align with `/etc/passwd` user `foo` and system accounts.
- Behavior is coupled to `gpasswd` parsing/writing logic for `/etc/group`.

**Integration role**
- Primary source of truth for supplementary memberships when `gshadow` is unavailable.
- Lets test verify fallback behavior and safe in-place update semantics.

**Risks**
- Ambiguity if test harness does not actually remove/rename `gshadow`; this file alone cannot prove fallback path executed.
- Using literal `password` in group password field may trigger edge behavior distinct from common `x` setups.

**Study notes**
- Confirm post-action expectation: `users` entry should lose `foo` from member list while preserving other fields/order formatting.


### `config/etc/gshadow`
**Purpose**
- Parallel secure group database fixture; likely present as baseline input even though scenario name indicates a no-`gshadow` condition during execution.

**Important symbols / configuration**
- `foo:*::` exists; no explicit members/admins.
- `users` has no corresponding entry, while many other groups do.
- `crontab:x::` and `Debian-exim:x::` use `x` instead of `*`, giving format variation coverage.

**Dependencies**
- Normally paired with `/etc/group`; mismatch handling depends on `gpasswd`/libshadow behavior.
- Test harness likely manipulates presence/absence of this file before command invocation.

**Integration role**
- Enables testing of code paths that must tolerate missing/incomplete secure-group metadata versus `/etc/group`.

**Risks**
- If this file is unexpectedly used, missing `users` entry may change removal logic or error handling.
- Distinct password markers (`*` vs `x`) can affect authorization checks in some flows.

**Study notes**
- Verify harness step that enforces “no gshadow file” at runtime; fixture content suggests pre-removal state, not necessarily active state.


### `config/etc/passwd`
**Purpose**
- Account database fixture providing user/group identity resolution for `gpasswd` operations.

**Important symbols / configuration**
- `foo:x:1000:1000:::/bin/false` defines test user:
  - UID/GID 1000, disabled shell.
  - Primary group is `foo` (GID 1000), not `users` (GID 100), so `users` membership is supplementary only.
- Standard system users included to mimic realistic environment.

**Dependencies**
- Must stay consistent with `/etc/group` entries (`foo` group and `users` supplementary membership).
- Used by NSS/libc lookup during tooling execution.

**Integration role**
- Ensures target user exists, allowing membership edit logic to proceed deterministically.

**Risks**
- If UID/GID consistency drifts from group files, test may fail for identity-resolution reasons unrelated to target behavior.

**Study notes**
- Key assertion link: user existence + supplementary membership in `/etc/group` is what `gpasswd -d` should modify.


### `config/etc/shadow`
**Purpose**
- Password aging/authentication fixture for accounts; mostly incidental to group membership editing but required for realistic account state.

**Important symbols / configuration**
- `foo:!:12977:0:99999:7:::` and `Debian-exim:!:` indicate locked passwords.
- Most system accounts use `*`, root has a hash, aging fields are populated uniformly.

**Dependencies**
- Tied to `/etc/passwd` usernames; ensures complete account database set for shadow-aware tools/environment.

**Integration role**
- Supports consistent test sandbox account metadata; reduces unrelated failures from missing `/etc/shadow`.

**Risks**
- Minimal direct risk to group-removal logic, but malformed/unsynced entries could break tool startup or checks before group mutation.

**Study notes**
- For this specific `gpasswd` scenario, treat `/etc/shadow` as environmental scaffolding rather than primary behavior driver.

