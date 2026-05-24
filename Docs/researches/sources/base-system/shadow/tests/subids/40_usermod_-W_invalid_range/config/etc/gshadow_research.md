# Research: sources/base-system/shadow/tests/subids/40_usermod_-W_invalid_range/config/etc/gshadow

Source group: `group-007135-11e949ecb642`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/40_usermod_-W_invalid_range/config/etc/group`
- **Purpose**: Baseline group database fixture for a Shadow test case around `usermod -W` invalid subordinate-ID range handling.
- **Important symbols/configuration**: Standard `/etc/group` format `name:passwd:gid:members`; includes many system groups plus test user/group `foo` (`gid=1000`) and multiple memberships (`adm`, `lp`, `fax`, `floppy`, `users`).
- **Dependencies**: Must align with `gshadow` for group membership/admin semantics; ties to `passwd` primary GIDs (`foo` uses `gid=1000`).
- **Integration role**: Provides realistic system-like group landscape so `usermod` behavior is exercised with nontrivial memberships.
- **Risks**: Intentional or accidental divergence from `gshadow` can affect expected outcomes; broad fixture may hide which group relation is actually relevant to the `-W` failure path.
- **Study notes**: Focus on whether test assertions care about group membership side effects versus only subid range validation.

### `sources/base-system/shadow/tests/subids/40_usermod_-W_invalid_range/config/etc/gshadow`
- **Purpose**: Secure group shadow fixture paired with `group` for the same test environment.
- **Important symbols/configuration**: `/etc/gshadow` format `name:passwd:admins:members`; mostly locked (`*`), with selective admin/member entries; includes `foo` in several groups.
- **Dependencies**: Coupled to `/etc/group` entries by group name; tools may read/write both files together.
- **Integration role**: Ensures `usermod` runs in an environment where shadow-group synchronization paths are present.
- **Risks**: Some memberships differ from `group` (e.g., `tty` has `foo` here but not in `group`; `users` differs), which can be deliberate test stress but may also create brittle behavior across implementations.
- **Study notes**: If test failures are surprising, verify whether mismatch handling in `usermod` is part of fixture intent.

### `sources/base-system/shadow/tests/subids/40_usermod_-W_invalid_range/config/etc/passwd`
- **Purpose**: User account fixture for the test namespace.
- **Important symbols/configuration**: `/etc/passwd` format `user:pw:uid:gid:gecos:home:shell`; includes typical system users and test user `foo` (`uid=1000`, `gid=1000`, shell `/bin/false`).
- **Dependencies**: Primary GIDs map to `group`; password state maps to `shadow`; subordinate-ID ownership in `subuid/subgid` targets `foo`.
- **Integration role**: Provides canonical account target for `usermod -W` operation.
- **Risks**: Minimal-user fixture for subid tests could still be affected by tools expecting login-capable shell/home behavior (here intentionally disabled).
- **Study notes**: `foo` is the key principal across all files; track any UID/GID/name assumptions in test logic.

### `sources/base-system/shadow/tests/subids/40_usermod_-W_invalid_range/config/etc/shadow`
- **Purpose**: Password aging/authentication fixture associated with `passwd`.
- **Important symbols/configuration**: `/etc/shadow` fields include hashed/locked passwords and aging values; `foo` and `Debian-exim` are locked (`!`), most system accounts disabled (`*`).
- **Dependencies**: One-to-one username alignment with `passwd`.
- **Integration role**: Keeps account database complete so account-modification tooling behaves as in real systems.
- **Risks**: Aging/hash fields are mostly irrelevant to subid logic, but malformed alignment with `passwd` would break usermod flows before `-W` validation is reached.
- **Study notes**: For this test, `shadow` likely serves as structural prerequisite, not primary assertion surface.

### `sources/base-system/shadow/tests/subids/40_usermod_-W_invalid_range/config/etc/subgid`
- **Purpose**: Subordinate group-ID allocation fixture for `foo`.
- **Important symbols/configuration**: Single mapping `foo:100000:10000` (`owner:start:count`).
- **Dependencies**: Owner must exist in `passwd`; interpreted alongside `subuid` by shadow subid code paths.
- **Integration role**: Establishes a valid baseline subgid range while `-W` invalid-range behavior is tested (likely against subuid semantics).
- **Risks**: If test mutates both subuid/subgid unexpectedly, asymmetry (one line here vs two in `subuid`) may matter.
- **Study notes**: Keep track of whether `-W` is expected to touch only subuid, only subgid, or both.

### `sources/base-system/shadow/tests/subids/40_usermod_-W_invalid_range/config/etc/subuid`
- **Purpose**: Core subordinate user-ID fixture for invalid-range test scenario.
- **Important symbols/configuration**: Two ranges for same owner: `foo:100000:10000` and `foo:200000:10000`.
- **Dependencies**: Parsed by shadow/libsubid logic; linked to existing `foo` account in `passwd`.
- **Integration role**: Multi-range starting state is likely intentional to validate rejection/handling when `usermod -W` receives an invalid range specification.
- **Risks**: Multiple entries for one user can expose parser/order edge cases; test fragility if implementation normalizes/merges ranges differently.
- **Study notes**: This is the highest-signal file for the case name (`invalid_range`); inspect expected post-command `subuid` state in test assertions to infer exact failure criteria.

