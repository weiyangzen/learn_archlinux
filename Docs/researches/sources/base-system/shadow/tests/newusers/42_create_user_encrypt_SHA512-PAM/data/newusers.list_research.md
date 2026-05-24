# Research: sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512-PAM/data/newusers.list

Source group: `group-006759-3542ac8ec374`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512-PAM/data/group`
- **Purpose:** Seed `/etc/group` state for a `newusers` test case that validates user creation with PAM-driven SHA-512 password handling.
- **Important symbols/configuration:** Standard system groups plus `foo:x:1000:`; `foo` GID aligns with expected user private group behavior.
- **Dependencies:** Must stay consistent with `passwd` (`foo` primary GID 1000) and `gshadow` (`foo` group entry present).
- **Integration role:** Baseline/expected group database used by test harness before or after `newusers` execution.
- **Risks:** Inconsistencies across `group`/`gshadow`/`passwd` (missing `foo`, mismatched GID) can cause false failures unrelated to SHA-512 logic.
- **Study notes:** Presence of many distro-like default groups indicates fixture realism; test likely checks correctness under non-minimal account databases.

### `sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512-PAM/data/gshadow`
- **Purpose:** Companion secure group database fixture corresponding to `group`.
- **Important symbols/configuration:** Most entries locked with `*`; `crontab` and `Debian-exim` use `x`; `foo:*::` exists.
- **Dependencies:** Must mirror group names from `group`; parser/validation in shadow tools typically expects synchronized membership.
- **Integration role:** Ensures `newusers` path is exercised with both public and secure group files present.
- **Risks:** Divergence from `group` can trigger group DB sync errors and mask password-encryption assertions.
- **Study notes:** `foo` has no admins/members listed, matching a newly created primary group pattern.

### `sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512-PAM/data/newusers.list`
- **Purpose:** Input record consumed by `newusers` to create/update account `foo`.
- **Important symbols/configuration:** `foo:fooPass:::User Foo - Gecos Field::/bin/sh` sets username, cleartext password input, GECOS, shell; UID/GID/home fields intentionally empty to use defaults/policy.
- **Dependencies:** Behavior depends on `newusers` field semantics and PAM/password policy used by this test scenario.
- **Integration role:** Primary trigger data that should produce/verify `foo` entries in `passwd`, `shadow`, and group-related files.
- **Risks:** Empty fields make outcome policy-sensitive (UID/GID/home defaults). If test environment defaults differ, expected fixtures may drift.
- **Study notes:** This file is the only direct password source (`fooPass`), so encryption verification downstream should trace back here.

### `sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512-PAM/data/passwd`
- **Purpose:** Expected `/etc/passwd` fixture after processing `newusers.list`.
- **Important symbols/configuration:** `foo:x:1000:1000:User Foo - Gecos Field::/bin/sh`; `x` indicates hashed password stored in `shadow`; empty home field preserved.
- **Dependencies:** Must align with `group` (`foo` GID 1000) and `shadow` (`foo` password hash + aging fields).
- **Integration role:** Verifies account metadata creation independent of hash content.
- **Risks:** Empty home directory is unusual; if tool auto-fills home in some environments, this could cause portability/test-fragility issues.
- **Study notes:** Confirms test focus is not home creation, but passwd/shadow split and identity mapping.

### `sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512-PAM/data/shadow`
- **Purpose:** Expected secure password database with templated assertions for SHA-512 output.
- **Important symbols/configuration:** `foo:@PASS_SHA512 fooPass@:@TODAY@:0:99999:7:::` uses placeholders for computed hash and current day index; other system accounts mostly `*`/`!` locked.
- **Dependencies:** Requires test harness token substitution/regex matching for `@PASS_SHA512 ...@` and `@TODAY@`; depends on PAM crypt configuration.
- **Integration role:** Core oracle for “encrypt via SHA-512 under PAM” behavior.
- **Risks:** Time-dependent `@TODAY@` and algorithm/policy-dependent hash generation can fail if PAM stack or crypt defaults differ from fixture assumptions.
- **Study notes:** This is the key validation file: it checks both algorithm choice (SHA-512) and shadow aging initialization fields (`0:99999:7`).

