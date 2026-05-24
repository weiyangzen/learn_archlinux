# Research: sources/base-system/shadow/tests/subids/04_useradd_no_subuid/config/etc/gshadow

Source group: `group-006991-9a0bcb365fff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/04_useradd_no_subuid/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for the `shadow` test case `04_useradd_no_subuid`; provides a realistic pre-existing group database.
- **Important symbols/config**: Standard system groups with fixed GIDs (`root:0`, `users:100`, `nogroup:65534`), plus service groups (`www-data`, `Debian-exim`, `shadow`, etc.). No custom test-only group names.
- **Dependencies**: Must stay consistent with `/etc/gshadow` entries and primary GIDs referenced by `/etc/passwd`.
- **Integration role**: Input state consumed by `useradd`/group resolution during test execution.
- **Risks**: Any GID mismatch versus `passwd` or missing peer entry in `gshadow` can make failures ambiguous (identity DB inconsistency vs subid logic).
- **Study notes**: This fixture intentionally looks distro-like (Debian-ish), suggesting test realism over minimal synthetic data.

### `sources/base-system/shadow/tests/subids/04_useradd_no_subuid/config/etc/gshadow`
- **Purpose**: Shadowed group-password companion to the `group` fixture.
- **Important symbols/config**: Mostly `*` (locked group password), with `crontab` and `Debian-exim` using `x`; no administrators/members listed (`::`).
- **Dependencies**: 1:1 name alignment with `/etc/group` is expected by shadow tooling.
- **Integration role**: Ensures group security metadata exists so test runs in a normal “complete `/etc`” environment.
- **Risks**: Divergence from `group` can cause parser or account-management errors unrelated to subuid/subgid behavior.
- **Study notes**: No membership data means the test likely does not exercise supplementary-group mutation paths.

### `sources/base-system/shadow/tests/subids/04_useradd_no_subuid/config/etc/passwd`
- **Purpose**: Baseline user database fixture before invoking `useradd` in a no-subuid environment.
- **Important symbols/config**: Only system/service accounts; no regular human user entries. Uses expected UID/GID conventions (`root 0:0`, `nobody 65534:65534`, service users like `Debian-exim 102:102`).
- **Dependencies**: Primary GIDs must exist in `/etc/group`; usernames should have corresponding `/etc/shadow` entries.
- **Integration role**: Starting identity state for validating what `useradd` changes (or refuses to change) when subordinate ID files are absent/empty.
- **Risks**: If UIDs/GIDs overlap unexpectedly with created test user IDs, assertions may become fragile.
- **Study notes**: Presence of only low/system IDs implies test likely creates first non-system account during execution.

### `sources/base-system/shadow/tests/subids/04_useradd_no_subuid/config/etc/shadow`
- **Purpose**: Password-aging/authentication metadata paired with `passwd`.
- **Important symbols/config**: `root` has empty password field; most service accounts are locked (`*`), `Debian-exim` uses `!`. Aging fields are populated (`lastchg`, `min`, `max`, `warn`).
- **Dependencies**: Name parity with `/etc/passwd` is required.
- **Integration role**: Completes account DB realism so `useradd` and related tools run against a coherent auth dataset.
- **Risks**: Security semantics (`*` vs `!` vs empty) are not central to subid tests but can affect auth-related helper behavior if touched.
- **Study notes**: This fixture is focused on structural validity, not login behavior.

### `sources/base-system/shadow/tests/subids/04_useradd_no_subuid/config/etc/subgid`
- **Purpose**: Explicit subordinate GID mapping file fixture for the test.
- **Important symbols/config**: Empty file (no subordinate group ID ranges assigned).
- **Dependencies**: Interacts directly with `useradd` subid allocation logic and whatever defaults are configured for subordinate IDs.
- **Integration role**: Core condition under test: absence of preexisting subgid allocations.
- **Risks**: Ambiguity between “empty file exists” and “file missing” behavior if harness setup changes; test intent depends on this distinction.
- **Study notes**: Together with empty `subuid`, this is the defining trigger for `no_subuid`/`no_subid` behavior checks.

### `sources/base-system/shadow/tests/subids/04_useradd_no_subuid/config/etc/subuid`
- **Purpose**: Explicit subordinate UID mapping fixture.
- **Important symbols/config**: Empty file (no subordinate UID ranges assigned).
- **Dependencies**: Used by `useradd` when deciding whether to assign subordinate ranges for new accounts.
- **Integration role**: Primary artifact for verifying behavior when no subordinate UID allocations are present.
- **Risks**: If test expectations assume auto-allocation, upstream default changes in shadow config/policies could flip outcomes.
- **Study notes**: Key file for this test case name; likely assertion target is whether user creation proceeds without adding subuid entries or fails with specific diagnostics.

