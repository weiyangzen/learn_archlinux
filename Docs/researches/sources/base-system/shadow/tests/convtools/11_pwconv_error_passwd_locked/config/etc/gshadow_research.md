# Research: sources/base-system/shadow/tests/convtools/11_pwconv_error_passwd_locked/config/etc/gshadow

Source group: `group-005059-9a40e2289189`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/convtools/11_pwconv_error_passwd_locked/config/etc/group)
- **Purpose:** Baseline `/etc/group` fixture for `11_pwconv_error_passwd_locked`; used to confirm `pwconv` does **not** mutate group data when `/etc/passwd` is locked.
- **Important symbols/config:**
  - `users:x:100:foo` links user `foo` into supplementary group `users`.
  - `foo:$1$foogroupPassword:1000:` has a **group password hash in `/etc/group`** (unusual modern setup).
- **Dependencies:** Cross-checked against `/etc/gshadow`; here `foo` exists in `group` but has no `gshadow` entry in this fixture set.
- **Integration role:** After forced `pwconv` failure, test compares runtime `/etc/group` to this file byte-for-byte.
- **Risks:** Edge-case formatting (password-bearing group entry without matching `gshadow` row) can mask whether failures come from lock handling vs data consistency if reused elsewhere.
- **Study notes:** This file intentionally preserves legacy/irregular group-password state; it is part of fixture realism, not normal production guidance.

### [config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/convtools/11_pwconv_error_passwd_locked/config/etc/gshadow)
- **Purpose:** Baseline `/etc/gshadow` for the same lock-failure test.
- **Important symbols/config:**
  - Most entries use `*` (disabled/placeholder group password).
  - `crontab:x::` and `Debian-exim:x::` use `x` marker style.
  - No `foo` entry, despite `foo` group in `/etc/group`.
- **Dependencies:** Paired with `/etc/group`; mismatch is deliberate per local `config.txt` note (“group foo with a password, not in gshadow”).
- **Integration role:** Ensures `pwconv` failure path leaves `gshadow` untouched.
- **Risks:** Parser behavior around mixed `*`/`x` conventions may vary across tools; good for compatibility testing, but brittle if normalization logic changes.
- **Study notes:** Useful fixture for validating “no-write-on-error” guarantees in conversion tools.

### [config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/convtools/11_pwconv_error_passwd_locked/config/etc/passwd)
- **Purpose:** Input `/etc/passwd` snapshot used when running `pwconv` under a pre-created `/etc/passwd.lock`.
- **Important symbols/config:**
  - Standard system accounts; all password fields are `x` (shadow-backed).
  - `Debian-exim` uses `/bin/false` shell and blank GECOS.
  - No `foo` user account (only group-level `foo` appears in `/etc/group`).
- **Dependencies:** Intended counterpart to `/etc/shadow`; `pwconv` would normally sync/repair relations, but lock should block any action.
- **Integration role:** Primary target of the lock-file error path; test expects exit status `5` and exact stderr, then verifies this file is unchanged.
- **Risks:** If fixture drift occurs between passwd/shadow semantics, later tests may fail for wrong reason; here lock short-circuit should prevent that.
- **Study notes:** Central artifact for demonstrating that lock acquisition failure is handled before conversion writes.

### [config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/convtools/11_pwconv_error_passwd_locked/config/etc/shadow)
- **Purpose:** Baseline `/etc/shadow` expected to remain intact after `pwconv` lock failure.
- **Important symbols/config:**
  - `root` has an MD5-style hash (`$1$...`), others mostly `*` (non-login).
  - `Debian-exim:!:` indicates locked password.
  - Aging fields are populated with fixed day counts (e.g., `12977`, `12991`).
- **Dependencies:** Must stay consistent with `/etc/passwd` usernames for compare step; consumed by `pwconv` in normal conversion path.
- **Integration role:** Confirms no partial writes to shadow DB when passwd lock cannot be acquired.
- **Risks:** Legacy hash format and fixed aging numbers are time/tool sensitive if reused outside controlled tests.
- **Study notes:** Good fixture for regression checks around atomicity: failure should preserve preexisting password/aging state exactly.

