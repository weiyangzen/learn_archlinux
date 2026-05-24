# Research: sources/base-system/shadow/tests/cktools/pwck/24_pwck_locked_shadow/config/etc/gshadow

Source group: `group-005002-50156577a945`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/24_pwck_locked_shadow/config/etc/group`

**Purpose**
Fixture `group` database for `pwck` test case `24_pwck_locked_shadow`; provides baseline UNIX groups and memberships to be cross-checked against `gshadow` and `passwd`.

**Important symbols / configuration**
- Format: `group_name:passwd_field:GID:user_list`.
- Uses mostly distro-like system groups plus custom account `foo` (`GID 1000` group `foo`).
- Membership signals involving `foo` are spread across groups (`adm`, `lp`, `fax`, `floppy`, `users`), useful for consistency checks.
- `nogroup` uses high GID `65534`, matching typical nobody-style conventions.

**Dependencies**
- Cross-file dependency with `etc/gshadow` on group existence and member/admin lists.
- Indirect dependency with `etc/passwd` for referenced user names (`root`, `foo`, etc.).

**Integration role**
- Acts as one side of group integrity validation in `pwck` test harness; mismatches vs `gshadow` can trigger diagnostics.

**Risks / edge cases encoded**
- Potential intentional divergence from `gshadow` membership/admin fields (e.g., some groups with/without `foo`) may be the core assertion surface.
- If fixture is edited without matching `gshadow`, test behavior can change from “locked-shadow” to generic group mismatch failures.

**Study notes**
- Compare line-by-line with paired `gshadow` entries to identify intentional inconsistency vectors used by this case.

---

### FILE: `sources/base-system/shadow/tests/cktools/pwck/24_pwck_locked_shadow/config/etc/gshadow`

**Purpose**
Companion `gshadow` fixture used by `pwck` to validate secure group metadata and consistency with `group`.

**Important symbols / configuration**
- Format: `group_name:passwd_field:admins:members`.
- Most entries use `*` in password field (non-loginable/disabled group password).
- Two entries use `x` in password field: `crontab` and `Debian-exim`.
- Contains targeted membership/admin placements for `foo` (`tty`, `fax`, `cdrom`, `floppy`) that do not uniformly mirror `group`.

**Dependencies**
- Must align with `etc/group` for group names and membership semantics.
- User names in admins/members should exist in `etc/passwd` (notably `foo`, `root`).

**Integration role**
- Primary data source for `pwck` checks on group shadowing and lock semantics under this scenario.

**Risks / edge cases encoded**
- Mixed password markers (`*`, `x`) plus possible membership mismatches are likely deliberate to test diagnostic branching.
- Divergence from `group` can create multiple warning types, obscuring a single intended “locked” behavior if not carefully controlled.

**Study notes**
- Track which differences are structural (name missing) vs semantic (admins/members differ), since `pwck` may report them separately.

---

### FILE: `sources/base-system/shadow/tests/cktools/pwck/24_pwck_locked_shadow/config/etc/passwd`

**Purpose**
Fixture `passwd` database for account presence/UID/GID mapping used by `pwck` in conjunction with `shadow`, `group`, and `gshadow`.

**Important symbols / configuration**
- Format: `user:passwd_field:UID:GID:GECOS:home:shell`.
- Standard system users plus `foo` (`UID/GID 1000`, shell `/bin/false`) and `Debian-exim` (`UID/GID 102`, shell `/bin/false`).
- `nobody` uses `UID/GID 65534`, matching common system conventions.

**Dependencies**
- One-to-one account-name dependency with `etc/shadow`.
- GID linkage to `etc/group` entries (e.g., `foo` -> group `1000`).

**Integration role**
- Supplies canonical account list for `pwck` user/shadow consistency checks while group-related checks reference same usernames.

**Risks / edge cases encoded**
- Non-interactive shells (`/bin/false`) and minimal GECOS fields may ensure password-lock checks are not conflated with shell-policy checks.
- Any missing counterpart in `shadow` would shift failures away from intended locked-shadow behavior.

**Study notes**
- Focus on account names that also appear in `shadow` with lock markers (`Debian-exim`, `foo`) for this test’s likely target condition.

---

### FILE: `sources/base-system/shadow/tests/cktools/pwck/24_pwck_locked_shadow/config/etc/shadow`

**Purpose**
Core `shadow` fixture for the `locked_shadow` scenario; defines password hash/lock state and aging data for all passwd users.

**Important symbols / configuration**
- Format: `user:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
- `root` has an actual hash (`$1$...`), while many system users use `*` (unusable password).
- `Debian-exim` and `foo` use `!` (explicit locked password marker), likely central to this test case.
- Aging fields are uniform-ish (`12977/12991`, `0:99999:7`) to reduce unrelated variance.

**Dependencies**
- Must mirror account names in `etc/passwd` exactly.
- `pwck` logic depends on interpreting `*` vs `!` lock semantics.

**Integration role**
- Primary trigger surface for “locked shadow” behavior under test; combined with passwd/group fixtures to ensure parser and policy checks run in realistic context.

**Risks / edge cases encoded**
- Different lock markers (`*` vs `!`) may exercise distinct code paths; accidental normalization could weaken test coverage.
- Root’s real hash among mostly locked/system entries ensures mixed-state handling is tested.

**Study notes**
- Verify expected test oracle distinguishes “disabled” (`*`) from “locked” (`!`) accounts, since that distinction appears intentionally modeled here.

