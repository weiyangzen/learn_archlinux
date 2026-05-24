# Research: sources/base-system/shadow/tests/grouptools/groupadd/08_groupadd_locked_group/config/etc/gshadow

Source group: `group-006039-f4ff2393328d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for `groupadd` test case `08_groupadd_locked_group`; defines pre-existing group namespace and GID allocations before test actions.
- **Important symbols/config**: Standard `name:passwd:GID:members` format. Password field is uniformly `x` (indirection to `/etc/gshadow`). Includes system groups (`root`, `daemon`, etc.), `users:100`, `nogroup:65534`, plus `crontab:101` and `Debian-exim:102`.
- **Dependencies**: Paired with `config/etc/gshadow` for group password/lock semantics; consistency expected with `passwd` primary GIDs.
- **Integration role**: Input state for shadow-suite grouptools tests; `groupadd` behavior is evaluated against this existing group database (name/GID collision and metadata handling).
- **Risks**: Any mismatch with `gshadow` or `passwd` can cause failures unrelated to the locked-group scenario. Hardcoded distro-like IDs may be brittle if test assumptions change.
- **Study notes**: Track especially `crontab`/`Debian-exim` because they appear as special cases across files and likely drive the “locked group” edge path.

### `config/etc/gshadow`
- **Purpose**: Secure group database fixture paired with `/etc/group`, used to exercise group lock/password handling in this test case.
- **Important symbols/config**: `name:passwd:admins:members`. Most passwd fields are `*` (locked/disabled style marker). `crontab` and `Debian-exim` use `x` instead of `*`, making them outliers.
- **Dependencies**: Must align 1:1 with group names in `/etc/group`; consumed by shadow libraries/utilities during `groupadd` updates.
- **Integration role**: Encodes pre-test lock/password state that `groupadd` must preserve or update safely when modifying group records.
- **Risks**: Nonstandard-looking `x` entries in gshadow are likely intentional for edge behavior; accidental normalization could invalidate test coverage. Missing counterparts in `/etc/group` would corrupt semantics.
- **Study notes**: Verify in surrounding test script which group is targeted and whether expectation is “do not unlock/overwrite existing locked metadata.”

### `config/etc/passwd`
- **Purpose**: User account fixture supplying UID/GID relationships needed while grouptool tests manipulate group databases.
- **Important symbols/config**: Standard `name:x:UID:GID:gecos:home:shell`. Contains system users mapped to existing groups; includes `nobody` (65534) and `Debian-exim` (UID/GID 102, shell `/bin/false`).
- **Dependencies**: Cross-checks against `/etc/group` GIDs (e.g., `games`→60, `man`→12, `Debian-exim`→102). Used with `/etc/shadow` for account auth state.
- **Integration role**: Provides realistic account/group landscape so `groupadd` runs in a coherent NSS-style environment during tests.
- **Risks**: UID/GID inconsistency with group fixture can create false negatives. Service-account entries may trigger code paths around system-group ranges.
- **Study notes**: This file appears mostly supportive, not the direct lock-focus, but is necessary to keep fixture integrity for reproducible test behavior.

### `config/etc/shadow`
- **Purpose**: Password-aging/auth fixture complementing `passwd`, establishing consistent account lock states during grouptool tests.
- **Important symbols/config**: `name:passwd:lastchg:min:max:warn:inactive:expire:reserved`. Most service users use `*`; `Debian-exim` uses `!` (locked). `root` has an MD5-crypt hash (`$1$...`), indicating legacy-style fixture data.
- **Dependencies**: Must match usernames in `passwd`; indirectly supports test environment realism though `groupadd` primarily targets group/gshadow files.
- **Integration role**: Ensures account DB set is complete so tools/libraries expecting full passwd+shadow context operate without fixture gaps.
- **Risks**: Security-sensitive sample hash exists in repo fixture (test-only but still sensitive pattern). Divergence from `passwd` entries can break test setup before grouptool logic is reached.
- **Study notes**: Treat as ancillary state; main locked-group semantics likely reside in group/gshadow interplay, not user password aging fields.

