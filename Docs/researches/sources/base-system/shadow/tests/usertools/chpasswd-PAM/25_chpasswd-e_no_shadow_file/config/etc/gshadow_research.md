# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/25_chpasswd-e_no_shadow_file/config/etc/gshadow

Source group: `group-007643-def91f762788`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
**Purpose**  
Static group database fixture for the `chpasswd-PAM` test case `25_chpasswd-e_no_shadow_file`.

**Important symbols/configuration**  
- Standard `/etc/group` format: `name:passwd:GID:members`.
- Mostly system groups (`root`, `daemon`, `shadow`, `sudo`, etc.) with Debian-like GID layout.
- `x` in password field indicates group passwords are expected in `/etc/gshadow`.

**Dependencies**  
- Paired with `gshadow` for secure group-password metadata.
- Must stay consistent with `passwd` primary GIDs (e.g., `root` GID 0, `www-data` GID 33, `Debian-exim` GID 102).

**Integration role**  
- Provides realistic NSS/auth context so `chpasswd` test runs in a full account/group environment, not a minimal synthetic one.

**Risks**  
- Mismatched group names/GIDs vs `passwd` can cause test behavior to diverge from intent.
- Debian-specific IDs may reduce portability expectations if reused outside this fixture context.

**Study notes**  
- Treat as baseline identity topology; test logic likely targets password update behavior, not group management.

---

### `config/etc/gshadow`
**Purpose**  
Secure group shadow file fixture corresponding to `group`.

**Important symbols/configuration**  
- Format: `name:passwd:admins:members`.
- Most entries use `*` (locked/disabled group password).
- `crontab` and `Debian-exim` use `x`, signaling indirection/placeholder rather than an actual set hash.

**Dependencies**  
- Must align 1:1 with groups in `group`.
- Used by PAM/shadow-aware group tooling during account operations.

**Integration role**  
- Ensures PAM/shadow stack sees a complete group-shadow setup while testing `chpasswd`.

**Risks**  
- Inconsistency with `group` (missing/extra entries) can trigger unrelated failures.
- `x` vs `*` semantics may matter for edge-case parsers in some environments.

**Study notes**  
- This file is likely not the primary mutation target of the test; it stabilizes auth environment fidelity.

---

### `config/etc/passwd`
**Purpose**  
User account database fixture used by the test sandbox.

**Important symbols/configuration**  
- Format: `name:passwd:UID:GID:GECOS:home:shell`.
- Uses `x` for all password fields, implying hashes live in `shadow`.
- System/service users dominate; includes `root`, `nobody`, `Debian-exim`.
- `Debian-exim` has `/bin/false` shell (non-login service account).

**Dependencies**  
- UID/GID mappings depend on `group`.
- Password/auth state depends on `shadow`.

**Integration role**  
- Provides account set against which `chpasswd -e` can resolve usernames and apply password updates.

**Risks**  
- Any username mismatch with `shadow` breaks expected update paths.
- Missing target user in test input would produce “user not found” outcomes unrelated to shadow-file condition.

**Study notes**  
- File indicates classic split-auth model (`passwd` identifiers + `shadow` secrets), central to what this test is likely stressing.

---

### `config/etc/shadow`
**Purpose**  
Shadow password database fixture for password-aging and hash storage behavior in the test.

**Important symbols/configuration**  
- Format: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- `root` has an MD5-style hash (`$1$...`), others mostly `*` (locked/no password), `Debian-exim` uses `!` (disabled).
- Aging defaults are consistent (`0:99999:7`) across entries.

**Dependencies**  
- Must align with usernames in `passwd`.
- Directly relevant to `chpasswd -e` behavior (expects pre-encrypted hashes).

**Integration role**  
- Primary auth-secret source in PAM/shadow flow; likely the file whose presence/absence state is manipulated in this test scenario (`no_shadow_file` in case name).

**Risks**  
- If this fixture is unexpectedly present/absent at runtime, assertions may flip (success vs expected failure).
- Legacy MD5 hash for `root` is test-fixture realism, but should never be treated as production guidance.

**Study notes**  
- Case name suggests shadow-file edge handling is under test; verify harness steps to see whether this file is deleted/hidden before execution.

