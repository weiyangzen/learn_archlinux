# Research: sources/base-system/shadow/tests/usertools/useradd/39_useradd_default_INACTIVE_invalid1/config/etc/gshadow

Source group: `group-007850-fd514a0e7b80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/39_useradd_default_INACTIVE_invalid1/config/etc/group`
- **Purpose**: Static `/etc/group` fixture for a `useradd` test scenario (`default_INACTIVE_invalid1`), providing known group namespace and GID map.
- **Important symbols/config**: Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`) with fixed GIDs; no member lists populated.
- **Dependencies**: Must align with `/etc/passwd` primary GIDs and `/etc/gshadow` group names.
- **Integration role**: Baseline authority for group existence/ID resolution during account creation in the test sandbox.
- **Risks**: If GIDs/names drift from paired fixtures, failures may look like `useradd` logic bugs but are fixture-consistency defects.
- **Study notes**: Debian-like legacy set; presence of `users:x:100:` and `nogroup:x:65534:` is relevant for default/fallback behaviors.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/39_useradd_default_INACTIVE_invalid1/config/etc/gshadow`
- **Purpose**: Companion `/etc/gshadow` fixture for secure group metadata in the same test environment.
- **Important symbols/config**: Most entries use `*` (locked/disabled group password); `crontab` and `Debian-exim` use `x`.
- **Dependencies**: One-to-one group-name correspondence with `/etc/group` expected.
- **Integration role**: Lets tooling that expects shadowed group records operate consistently while testing `useradd` behavior.
- **Risks**: Any missing/extra group vs `/etc/group` can trigger validation/parsing issues unrelated to the INACTIVE test focus.
- **Study notes**: Empty admin/member fields throughout keeps fixture minimal and isolates behavior away from group membership complexity.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/39_useradd_default_INACTIVE_invalid1/config/etc/passwd`
- **Purpose**: Canonical account database fixture used as pre-state before running `useradd` in this case.
- **Important symbols/config**: Core system users, service accounts, and `nobody`; shells mostly `/bin/sh`, `Debian-exim` uses `/bin/false`; UIDs/GIDs include `0`, low system IDs, and `65534`.
- **Dependencies**: Primary GID values must exist in `/etc/group`; usernames should have matching `/etc/shadow` entries.
- **Integration role**: Defines occupied username/UID space and default account patterns that `useradd` must respect.
- **Risks**: UID/GID collisions or missing shadow entries can mask the intended test target (invalid default INACTIVE handling).
- **Study notes**: No regular human user entries present; fixture is tuned to system-account baseline, reducing unrelated variability.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/39_useradd_default_INACTIVE_invalid1/config/etc/shadow`
- **Purpose**: Password-aging/authentication fixture paired with `/etc/passwd` for the same test pre-state.
- **Important symbols/config**: `root` has a hashed password; most accounts use `*` (non-login); `Debian-exim` uses `!` (locked). Aging fields commonly `:12977:0:99999:7:::` (or `12991` for root).
- **Dependencies**: Username parity with `/etc/passwd` is required; semantics depend on shadow-aware account tools.
- **Integration role**: Ensures `useradd` test runs with realistic shadow aging/lock states while focusing on default INACTIVE parsing behavior.
- **Risks**: Real hash material in fixtures can be sensitive in other contexts; mismatched user lists between passwd/shadow create misleading failures.
- **Study notes**: Aging values are static test data (days since epoch), useful for deterministic comparisons but not meaningful as real-time policy.

