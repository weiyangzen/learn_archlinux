# Research: sources/base-system/shadow/tests/log/faillog/58_faillog-l_no_failcount/config/etc/gshadow

Source group: `group-006517-45c045ef05c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
**Purpose**
- Group database fixture for a Shadow test case (`58_faillog-l_no_failcount`), defining GID map and supplementary memberships.

**Important symbols / configuration**
- System groups (`root`, `daemon`, `bin`, etc.) plus test-facing entries: `foo:x:1000:`, `users:x:100:foo`.
- Memberships used for cross-check behavior: e.g., `adm` includes `foo`, `lp` includes `foo,root`, `fax`/`floppy` include `foo`.
- Uses classic `/etc/group` format: `name:passwd:GID:members`.

**Dependencies**
- Must align with `/etc/passwd` primary GIDs and `/etc/gshadow` group metadata.
- Consumed via NSS/file backend by Shadow utilities in test execution.

**Integration role**
- Provides deterministic group context for login/faillog-related command behavior under test.

**Risks**
- Intentional inconsistencies with `gshadow` memberships can be fragile if tools start validating strict parity.
- Hardcoded IDs/names may break if test harness assumes distro-specific defaults differently.

**Study notes**
- Track `foo`, `bar`, `baz` across all four files; they are the likely synthetic principals for assertions.

---

### `config/etc/gshadow`
**Purpose**
- Secure group metadata fixture corresponding to `/etc/group`, including admins/members and lock markers.

**Important symbols / configuration**
- Mostly locked entries (`*`), with some explicit admin/member fields:
  - `tty:*::foo` (member only in gshadow),
  - `fax:*:foo:foo`, `cdrom:*:foo:foo` (admin+member),
  - `floppy:*::foo`.
- `crontab:x::`, `Debian-exim:x::` use `x` marker (indirection/placeholder pattern).
- Format: `group:passwd:admins:members`.

**Dependencies**
- Semantic counterpart to `/etc/group`; tools may merge/compare both.
- Parsed by group-management/auth components in Shadow.

**Integration role**
- Supplies privileged group data for test runtime without real system state.

**Risks**
- Divergence from `/etc/group` membership can trigger edge behavior depending on command path.
- Lock/password markers (`*`, `x`) may be interpreted differently across libc/tool versions.

**Study notes**
- Compare per-group membership parity vs `/etc/group`; mismatches are likely deliberate test stimuli.

---

### `config/etc/passwd`
**Purpose**
- User account fixture for the test, defining UID/GID, homes, and shells.

**Important symbols / configuration**
- Synthetic normal users: `foo` (1000), `bar` (1001), `baz` (1002).
- Service/system accounts included for realism (`daemon`, `www-data`, `Debian-exim`, etc.).
- Shell diversity: `/bin/sh`, `/bin/bash`, `/bin/false`; useful for command-path edge coverage.
- Primary group mapping via field 4 (GID), e.g., `foo`→1000.

**Dependencies**
- Must align with `/etc/shadow` for password/lock status.
- GID references depend on `/etc/group`.

**Integration role**
- Defines identities against which faillog/login-related listing logic can enumerate or filter.

**Risks**
- Missing home dirs/shell executables in isolated harness can affect commands that touch filesystem/shell validity.
- If UID ordering assumptions change, list output assertions may fail.

**Study notes**
- `bar` and `Debian-exim` appear locked in shadow; likely included to validate non-authenticating accounts in listings.

---

### `config/etc/shadow`
**Purpose**
- Password-aging and account-lock fixture paired with `/etc/passwd`.

**Important symbols / configuration**
- Lock/disabled markers:
  - `!` for `bar`, `Debian-exim` (locked),
  - `*` for many system accounts (non-login/service style).
- Test-visible plaintext-like placeholders:
  - `foo:a`, `baz:b` (simple values for deterministic auth-state handling in tests).
- `root` has hashed password (`$1$...` MD5-crypt style).
- Uniform aging fields mostly `12977:0:99999:7`.

**Dependencies**
- One-to-one username alignment with `/etc/passwd`.
- Interpreted by Shadow auth/account tools under test.

**Integration role**
- Controls which accounts are considered password-valid, locked, or system-only during faillog-related operations.

**Risks**
- Use of weak/legacy hash style and simple placeholders is test-only; unsafe outside fixture context.
- Any parser strictness changes around lock markers or aging defaults could alter expected behavior.

**Study notes**
- For this specific case name (`no_failcount`), locked/system users plus simple `foo`/`baz` credentials likely isolate behavior unrelated to accumulated failure counters.

