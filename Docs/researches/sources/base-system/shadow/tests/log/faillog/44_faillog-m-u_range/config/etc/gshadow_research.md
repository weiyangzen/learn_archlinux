# Research: sources/base-system/shadow/tests/log/faillog/44_faillog-m-u_range/config/etc/gshadow

Source group: `group-006465-10ed9250c18b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
**Purpose**
Defines the baseline `/etc/group` dataset for this test fixture, including system groups and a few custom memberships used to validate account/group side effects.

**Important symbols / configuration**
- Standard system groups (`root`, `daemon`, `adm`, `sudo`, etc.) with canonical low GIDs.
- Test-relevant regular groups/users:
  - `foo:x:1000:` group exists.
  - `users:x:100:foo`, `adm:x:4:root,foo`, `lp:x:7:foo,root`, `fax:x:21:foo`, `floppy:x:25:foo`.
- Mix of empty and populated member lists helps detect unintended group membership rewrites.

**Dependencies**
- Paired with `passwd` (primary GIDs), `gshadow` (secure group metadata), and shadow tools parsing flat files via `files` NSS backend.

**Integration role**
- Serves as input state for the `44_faillog-m-u_range` test scenario; likely used to verify that UID-range-related operations do not corrupt group data.

**Risks**
- Cross-file drift with `gshadow` can cause false positives/negatives if sync behavior is part of assertions.
- Presence of both system and custom groups increases sensitivity to ordering/normalization assumptions.

**Study notes**
- Compare membership deltas before/after the test run, especially for `foo` and groups around user UIDs 1000+.

---

## `config/etc/gshadow`
**Purpose**
Provides secure group metadata (`/etc/gshadow`) aligned to the same fixture population as `group`, including group passwords/admin/member fields.

**Important symbols / configuration**
- Mostly locked groups (`*`), with a few explicit `x` entries (`crontab`, `Debian-exim`).
- Test-significant entries:
  - `adm:*::root,foo`
  - `fax:*:foo:foo`
  - `cdrom:*:foo:foo`
  - `tty:*::foo` and others that may not exactly mirror `/etc/group`.

**Dependencies**
- Must stay semantically compatible with `/etc/group`; consumed by group-management tooling and validation logic in shadow test infrastructure.

**Integration role**
- Lets the test check whether account operations preserve or correctly reconcile secure-group metadata.

**Risks**
- Intentional or accidental mismatch with `/etc/group` (members/admins) can alter expected behavior depending on tool path (`grpconv`/direct edits).
- Password marker differences (`*` vs `x`) may affect auth-related edge-case handling in tests.

**Study notes**
- Track whether the test expects strict `group`/`gshadow` parity or tolerates divergence as fixture setup.

---

## `config/etc/passwd`
**Purpose**
Defines account records for system and test users used in the UID-range scenario.

**Important symbols / configuration**
- Test users clustered in target range:
  - `foo:x:1000:1000`
  - `bar:x:1001:1001`
  - `baz:x:1002:1002`
- System accounts with low UIDs and service shells.
- Mixed login shells (`/bin/sh`, `/bin/bash`, `/bin/false`) provide realistic account diversity.

**Dependencies**
- Linked to `/etc/shadow` (password state) and `/etc/group`/`gshadow` (primary/supplementary groups).

**Integration role**
- Core input for selecting users by UID range (`-u` semantics implied by test name) and validating side effects on login/failure-log behavior.

**Risks**
- If test logic assumes contiguous UID ranges, non-target system users can interfere unless filtering is explicit.
- Missing home directories in fixture context may affect tools that also touch filesystem state.

**Study notes**
- Focus on operations affecting `1000-1002`; verify whether all, some, or boundary-only users are expected to change.

---

## `config/etc/shadow`
**Purpose**
Supplies secure password/aging data corresponding to `passwd` users for the same test fixture.

**Important symbols / configuration**
- Mixed password states:
  - `root` has hashed password.
  - Many system accounts locked with `*`.
  - `bar` and `Debian-exim` locked with `!`.
  - `foo:a` and `baz:b` have simple placeholder passwords.
- Uniform aging fields (`12977/12991`, `0:99999:7`) simplify change detection.

**Dependencies**
- Must align 1:1 with `/etc/passwd` usernames; consumed by shadow-aware account tools under test.

**Integration role**
- Enables validation that UID-range operations do not unintentionally alter password lock/aging metadata.

**Risks**
- Placeholder plaintext-like values (`a`, `b`) are test-only; any real auth path assumptions would be invalid outside fixture context.
- Username mismatch with `passwd` would break tool behavior immediately and mask targeted faillog assertions.

**Study notes**
- Check post-test whether only intended fields changed; lock state (`*`/`!`/hash/value) is a key invariant.

