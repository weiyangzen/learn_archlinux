# Research: sources/base-system/shadow/tests/log/lastlog/12_lastlog-u_range_invalid1/config/etc/gshadow

Source group: `group-006554-dd6d42d1bee1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/lastlog/12_lastlog-u_range_invalid1/config/etc/group`

- **Purpose**: Group database fixture for a `shadow`/`lastlog` test case (`12_lastlog-u_range_invalid1`), representing `/etc/group` inside the test sandbox.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `adm`, `sudo`, etc.) plus test group `foo:x:1000:`.
  - Mixed member lists used for coverage (`adm` includes `root,foo`; `lp` includes `foo,root`; `users` includes `foo`).
  - High-value sentinel group `nogroup:x:65534:` present.
- **Dependencies**:
  - Must align with `/etc/passwd` primary GIDs and `/etc/gshadow` group names for consistent account/group resolution.
  - Consumed by libc/NSS lookups and shadow-utils test harness behavior.
- **Integration role**:
  - Provides group membership context while `lastlog` logic is exercised over UID selections/ranges.
- **Risks / oddities**:
  - No groups for GID `1001`/`1002` even though passwd contains users with those primary GIDs.
  - Membership differs from `gshadow` in some groups (intentional or drift).
- **Study notes**:
  - Verify whether the test asserts only UID-range parsing or also tolerates group DB inconsistencies.

## FILE: `sources/base-system/shadow/tests/log/lastlog/12_lastlog-u_range_invalid1/config/etc/gshadow`

- **Purpose**: Secure group-shadow counterpart fixture for the same test environment.
- **Important symbols/config**:
  - Format is `group:password:admins:members`.
  - Most entries use `*` (locked/disabled group password), while `crontab` and `Debian-exim` use `x`.
  - Test coverage includes explicit admin/member placements (`fax:*:foo:foo`, `cdrom:*:foo:foo`).
- **Dependencies**:
  - Name-level coupling with `/etc/group`; should represent same group universe.
  - Interpreted by shadow-aware tools (not always needed by plain NSS group lookup).
- **Integration role**:
  - Completes account database realism for tools that read both group and gshadow during test execution.
- **Risks / oddities**:
  - Some member/admin lists differ from `/etc/group` (e.g., `tty`, `users`, `cdrom`), which may be deliberate negative-fixture data.
- **Study notes**:
  - If failures appear unrelated to `-u` parsing, cross-check whether gshadow/group mismatches influence the specific tested binary path.

## FILE: `sources/base-system/shadow/tests/log/lastlog/12_lastlog-u_range_invalid1/config/etc/passwd`

- **Purpose**: User account fixture (`/etc/passwd`) supplying UID space for `lastlog -u` range validation.
- **Important symbols/config**:
  - System users + test users: `foo` (UID 1000), `bar` (1001), `baz` (1002), plus `nobody` (65534).
  - Entry order is non-monotonic (`bar` appears early), useful for ensuring tools do not rely on sorted passwd.
  - Shell variety includes `/bin/sh`, `/bin/bash`, `/bin/false`, `/bin/sync`.
- **Dependencies**:
  - Must correlate to `/etc/shadow` for same usernames.
  - Primary GIDs should ideally exist in `/etc/group` (not true for all test users here).
- **Integration role**:
  - Core UID source that `lastlog` iterates/filters against when interpreting `-u` range arguments.
- **Risks / oddities**:
  - Missing corresponding groups for GID 1001/1002 can create side effects in tools that validate full account integrity.
- **Study notes**:
  - For `u_range_invalid1`, pay attention to UID boundary behavior around regular-user range (1000+) and sentinel 65534.

## FILE: `sources/base-system/shadow/tests/log/lastlog/12_lastlog-u_range_invalid1/config/etc/shadow`

- **Purpose**: Password aging/auth metadata fixture paired with passwd entries.
- **Important symbols/config**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an actual hash; many service users are `*`; test users (`bar`, `foo`, `baz`) are `!` (locked).
  - Uniform aging fields (`12977/12991`, `0:99999:7`) simplify non-auth-related test noise.
- **Dependencies**:
  - One-to-one username alignment with `/etc/passwd` is required (appears consistent).
  - Read by shadow-utils code paths when account metadata is loaded.
- **Integration role**:
  - Ensures complete account records so `lastlog` tests run in realistic shadow-enabled mode.
- **Risks / oddities**:
  - Real-looking root hash in test fixtures can be a security hygiene concern if reused elsewhere, though typical in isolated test data.
- **Study notes**:
  - Since `lastlog` is login-record oriented, shadow fields are likely incidental; main value is keeping fixture completeness and parser compatibility.

