# Research: sources/base-system/shadow/tests/log/faillog/49_faillog-m-a-u_open_range/config/etc/gshadow

Source group: `group-006485-6d4f8f46636b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group` (`.../49_faillog-m-a-u_open_range/config/etc/group`)
- **Purpose**: Fixture group database for a `faillog` test case; provides system groups plus test users/groups.
- **Important configuration/symbols**:
  - Standard `/etc/group` schema: `name:passwd:GID:members`.
  - Test-relevant principals: `foo` user/group (`uid/gid 1000`), `bar`/`baz` users exist elsewhere but **no matching groups for GID 1001/1002** here.
  - Membership examples used for parser/logic coverage: multi-member groups (`adm`, `lp`), empty membership groups, high GID `nogroup:65534`.
- **Dependencies**: Consumed by libc/NSS and shadow tools during account/group resolution.
- **Integration role**: Baseline identity map used with `passwd/shadow/gshadow` in this test fixture directory.
- **Risks / edge conditions**:
  - Inconsistencies with `gshadow` membership can trigger divergent behavior depending on lookup path.
  - Missing primary groups for some passwd entries (`bar`, `baz`) may intentionally stress error-handling paths.
- **Study notes**: Compare line-by-line with `gshadow` to identify intended mismatch scenarios.

### `config/etc/gshadow` (`.../49_faillog-m-a-u_open_range/config/etc/gshadow`)
- **Purpose**: Secure-group companion fixture for `/etc/group`.
- **Important configuration/symbols**:
  - `/etc/gshadow` schema: `name:passwd:admins:members`.
  - Mostly locked passwords (`*`), but `crontab` and `Debian-exim` use `x`.
  - Notable membership/admin deltas vs `group`: e.g., `tty` has member `foo` here but not in `group`; `users` differs as well.
- **Dependencies**: Read by shadow utilities for privileged group operations and consistency checks.
- **Integration role**: Enables tests to exercise behavior when group and gshadow are not perfectly synchronized.
- **Risks / edge conditions**:
  - Cross-file drift (`group` vs `gshadow`) can expose parser or reconciliation bugs.
  - Non-`*` password markers (`x`) may hit less-common code paths.
- **Study notes**: Focus on tools’ precedence/merge behavior when `group` and `gshadow` disagree.

### `config/etc/passwd` (`.../49_faillog-m-a-u_open_range/config/etc/passwd`)
- **Purpose**: User account fixture for faillog-related test execution.
- **Important configuration/symbols**:
  - Standard schema: `name:x:UID:GID:gecos:home:shell`.
  - Mix of system accounts and test accounts: `foo(1000)`, `bar(1001)`, `baz(1002)`.
  - Shell diversity: `/bin/sh`, `/bin/bash`, `/bin/false`, `/bin/sync`.
  - Primary group mismatch candidates: `bar`/`baz` GIDs absent from `group`.
- **Dependencies**: Core input for UID/account enumeration by `faillog` and libc/NSS lookup functions.
- **Integration role**: Drives which users are included when tests target `-a` or UID-range behavior.
- **Risks / edge conditions**:
  - Accounts with missing corresponding groups may trigger fallback/error paths.
  - Service/system accounts and high UID `nobody` broaden coverage for boundary handling.
- **Study notes**: For open-range tests, inspect how tools treat users present in passwd but partially unresolved in group metadata.

### `config/etc/shadow` (`.../49_faillog-m-a-u_open_range/config/etc/shadow`)
- **Purpose**: Authentication/aging fixture aligned to `passwd` users.
- **Important configuration/symbols**:
  - Schema: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - States covered:
    - Locked/no-login via `*` (many system users).
    - Explicitly locked via `!` (`bar`, `Debian-exim`).
    - Usable hashes present for `root`, `foo`, `baz` (test simplicity likely).
  - Uniform aging fields (`0:99999:7`) simplify expected outcomes.
- **Dependencies**: Parsed by shadow-account tools; coupled with `passwd` usernames.
- **Integration role**: Lets tests validate behavior across locked/unlocked accounts while manipulating or inspecting login-failure metadata.
- **Risks / edge conditions**:
  - Weak/simple test hashes are fine for fixtures but must never be reused outside test data.
  - Account-state diversity may produce branch-sensitive outcomes if tool logic differs for `*` vs `!` vs hash.
- **Study notes**: Correlate account lock state with inclusion/exclusion rules in the specific `faillog -m -a -u` scenario.

