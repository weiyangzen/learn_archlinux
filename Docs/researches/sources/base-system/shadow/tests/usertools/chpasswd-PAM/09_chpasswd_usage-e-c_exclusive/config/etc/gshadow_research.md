# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/09_chpasswd_usage-e-c_exclusive/config/etc/gshadow

Source group: `group-007587-8db097a4d18e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
**Purpose**
- Static group database fixture for a `chpasswd` PAM test case (`09_chpasswd_usage-e-c_exclusive`), giving deterministic GID/name resolution.

**Important symbols / configuration**
- Standard system groups (`root`, `daemon`, `sudo`, `shadow`, `users`, `nogroup`) with fixed GIDs.
- Test-relevant service groups present (`crontab:x:101:`, `Debian-exim:x:102:`).
- No supplemental members listed in any group (all member lists empty).

**Dependencies**
- Must align with `passwd` primary GIDs (e.g., `foo` uses GID `1000`, but group `1000` is not present here).
- Paired with `gshadow` for protected group metadata.

**Integration role**
- Supports account/group lookup behavior while `chpasswd` test logic exercises option handling (`-e` vs `-c` exclusivity), ensuring group DB exists but is mostly neutral.

**Risks**
- `foo`’s missing primary group definition can expose edge behavior in tools that require strict UID/GID consistency.
- If parser assumptions differ across environments, absent members/extra groups may hide or trigger portability issues.

**Study notes**
- Check whether the test intentionally tolerates missing `group` entry for GID `1000` or relies on fallback behavior.

---

### `config/etc/gshadow`
**Purpose**
- Secure group-shadow fixture paired with `group`, used to keep group password/admin/member metadata deterministic.

**Important symbols / configuration**
- Most entries use `*` (non-usable group password), indicating locked/disabled group passwords.
- `crontab` and `Debian-exim` use `x` in password field, differing from the `*` pattern.

**Dependencies**
- Name parity with `group` is expected; entry set matches group names listed there.
- Consumers are NSS/shadow-group tooling in the test environment.

**Integration role**
- Provides complete `/etc/gshadow` presence so group-related auth checks do not fail for missing file state while testing `chpasswd` CLI semantics.

**Risks**
- Mixed `*` vs `x` may produce implementation-specific behavior if a parser treats them differently.
- Any drift from `group` names can cause lookup inconsistencies.

**Study notes**
- Verify in surrounding tests whether `x` is used to model distro-realistic special cases or historical fixture carryover.

---

### `config/etc/passwd`
**Purpose**
- User account fixture defining login shells, homes, UID/GID mapping, and service users for the `chpasswd` test sandbox.

**Important symbols / configuration**
- `root` account present with `/bin/bash`.
- Typical system/service users included (`daemon`, `www-data`, `Debian-exim`, etc.).
- Test-specific regular user: `foo:x:1000:1000::/nonexistent:/bin/sh`.
- `Debian-exim` has `/bin/false` shell (non-login service account).

**Dependencies**
- UID/GID mappings should correspond to `group` (`Debian-exim` GID 102 does; `foo` GID 1000 does not).
- Password state for users is expected in `/etc/shadow`.

**Integration role**
- Defines target principals that `chpasswd` can attempt to update; likely used to validate behavior when account entries exist in `passwd`.

**Risks**
- `foo` exists in `passwd` but not in `shadow`, which can trigger “no shadow entry” paths.
- Missing group 1000 can affect tools that validate primary group existence before password operations.

**Study notes**
- Confirm whether this fixture is intentionally constructed to provoke error handling for incomplete account provisioning.

---

### `config/etc/shadow`
**Purpose**
- Password-aging and hash fixture backing `passwd` accounts for controlled `chpasswd` behavior under PAM.

**Important symbols / configuration**
- `root` has a real hash (`$1$...`, MD5-crypt style), others mostly `*` (locked/no password).
- `Debian-exim` uses `!` (locked account marker).
- Aging fields mostly uniform (`min=0`, `max=99999`, `warn=7`).

**Dependencies**
- Should map to usernames in `passwd`; notable omission: no `foo` entry.
- Consumed by PAM/shadow routines invoked by `chpasswd`.

**Integration role**
- Enables testing of password update paths where some accounts are locked/disabled and where one `passwd` user lacks shadow data.

**Risks**
- Missing `foo` shadow line is a likely intentional failure trigger; behavior may differ by PAM/shadow version.
- Legacy MD5 hash format for `root` can be rejected in hardened configurations, affecting reproducibility.

**Study notes**
- For this test case name (`-e` and `-c` exclusive), likely primary assertion is CLI option validation; account DB inconsistencies may still influence secondary error output/order.

