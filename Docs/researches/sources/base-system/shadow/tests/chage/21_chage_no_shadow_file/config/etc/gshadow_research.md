# Research: sources/base-system/shadow/tests/chage/21_chage_no_shadow_file/config/etc/gshadow

Source group: `group-004609-5992aba8e377`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chage/21_chage_no_shadow_file/config/etc/group`
- **Purpose**: Static `/etc/group` fixture for the `chage` test scenario; defines system groups plus one custom group (`myuser`, GID `424242`).
- **Important symbols/config**: Standard `name:x:gid:members` format; `myuser:x:424242:` is the key non-system entry tying to test users’ primary GID in `passwd`.
- **Dependencies**: Parsed by libc/NSS-compatible group parsers and shadow-utils test harness expectations.
- **Integration role**: Provides group database consistency for the test root/config tree; supports account/group resolution while exercising password-aging behavior.
- **Risks**: If parser/test assumes specific group ordering or full Debian-like baseline, edits can cause unrelated failures; empty member lists mean membership is primarily via `passwd` GID mapping.
- **Study notes**: Check cross-file GID linkage (`424242`) rather than member lists for `myuser1..7`.

### `sources/base-system/shadow/tests/chage/21_chage_no_shadow_file/config/etc/gshadow`
- **Purpose**: Companion secure group file fixture (`/etc/gshadow`) matching `/etc/group`.
- **Important symbols/config**: Mostly `*` (locked/no group password), while some entries (`crontab`, `Debian-exim`, `myuser`) use `x`; format is `group:passwd:admins:members`.
- **Dependencies**: Used by group-management aware tooling/tests that validate group/shadow-group coherence.
- **Integration role**: Ensures test environment includes both visible and secure group databases, avoiding failures from missing `gshadow` when not under direct test.
- **Risks**: Divergence from `/etc/group` names would introduce integrity errors; `x` vs `*` semantics can affect tools that inspect group passwords.
- **Study notes**: Verify one-to-one group name coverage with `/etc/group` when debugging fixture integrity issues.

### `sources/base-system/shadow/tests/chage/21_chage_no_shadow_file/config/etc/passwd`
- **Purpose**: `/etc/passwd` fixture with system accounts and seven custom users (`myuser1`..`myuser7`) for aging-case coverage.
- **Important symbols/config**:  
`myuser1:x:424242:424242::/home:/bin/bash` through `myuser7:x:424248:424242::/home:/bin/bash`; all share primary group `424242` and interactive shell.
- **Dependencies**: Must align with `/etc/group` and `/etc/shadow` usernames/U/GIDs; parsed by `getpwnam`/`getpwuid` paths in tools/tests.
- **Integration role**: Supplies identity records that `chage` operates on; custom UIDs enable deterministic per-user assertions.
- **Risks**: No `myuser` account exists despite `myuser` group; likely intentional but easy to misread. Missing home differentiation (`/home` for all) may hide home-path-related bugs (outside this test’s scope).
- **Study notes**: Focus on mapping each `myuserN` to corresponding shadow aging tuple; usernames must exactly match shadow entries.

### `sources/base-system/shadow/tests/chage/21_chage_no_shadow_file/config/etc/shadow`
- **Purpose**: `/etc/shadow` fixture containing varied password-aging field combinations, especially across `myuser1..7`.
- **Important symbols/config**: Shadow format `login:hash:lastchg:min:max:warn:inactive:expire:reserved`.  
Key variants:
  - `myuser2` changes `min/max/warn` (`1/99996/5`) and `lastchg`.
  - `myuser3` sets `expire=0`.
  - `myuser4` sets `expire=1`.
  - `myuser5` sets `inactive=0`.
  - `myuser6`/`myuser7` set `inactive=1`.
- **Dependencies**: Direct input for `chage` behavior; relies on matching `passwd` usernames and shadow parsing rules.
- **Integration role**: Core aging-policy data source for assertions around expiration/inactivity handling.
- **Risks**: Test name says `no_shadow_file` but fixture includes `shadow`; likely harness removes or bypasses it during execution, so scenario setup outside this file is critical. Legacy `$1$` (MD5) hashes are weak by modern standards but acceptable as deterministic test data.
- **Study notes**: This file is the primary edge-case matrix; compare per-user field deltas when interpreting `chage` output differences.

