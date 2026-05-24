# Research: sources/base-system/shadow/tests/log/faillog/16_faillog_extra_arg/config/etc/gshadow

Source group: `group-006356-5188090cb444`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/faillog/16_faillog_extra_arg/config/etc/group`
- **Purpose:** Static group database fixture for the `faillog` test case (inferred from path: `shadow/tests/log/faillog/...`).
- **Important configuration:** Classic Debian-style system groups with fixed GIDs (`root:0`, `users:100`, `nogroup:65534`, service groups like `www-data:33`, `Debian-exim:102`).
- **Key symbols/format:** `name:passwd_placeholder:gid:members`; all entries use `x` in password field and mostly empty member lists.
- **Dependencies:** Must stay aligned with `passwd` primary GIDs and `gshadow` group names.
- **Integration role:** Provides deterministic group resolution during test execution so `faillog` behavior is not affected by host `/etc/group`.
- **Risks:** Drift/mismatch with `passwd`/`gshadow` can cause lookup failures or misleading test outcomes; distro-specific IDs may encode assumptions.

### `sources/base-system/shadow/tests/log/faillog/16_faillog_extra_arg/config/etc/gshadow`
- **Purpose:** Shadow-group companion fixture for the same test sandbox.
- **Important configuration:** Mirrors `group` names; password field mostly `*` (disabled), with `crontab` and `Debian-exim` using `x`.
- **Key symbols/format:** `name:passwd:admins:members`; empty admins/members across entries.
- **Dependencies:** Name parity with `/etc/group` is required; parsed by shadow tools that read secure group metadata.
- **Integration role:** Ensures tools that touch group-shadow state can run in isolated test config without host dependencies.
- **Risks:** Inconsistency with `group` (missing/extra names) can trigger parser or validation errors unrelated to the targeted `faillog` argument test.

### `sources/base-system/shadow/tests/log/faillog/16_faillog_extra_arg/config/etc/passwd`
- **Purpose:** Account database fixture providing deterministic users for test execution.
- **Important configuration:** Mostly system/service accounts; includes `root` and `nobody`; shell/home patterns are service-like (`/bin/sh`, `/bin/false`, `/nonexistent`).
- **Key symbols/format:** `name:passwd_placeholder:uid:gid:gecos:home:shell`; password field is `x` for shadow-backed auth.
- **Dependencies:** Must align with `shadow` for password/aging entries and with `group` for primary GIDs.
- **Integration role:** Supplies identity records used by `faillog`/related shadow utilities when resolving usernames/U/GIDs.
- **Risks:** UID/GID mismatches across files can cause false negatives/positives in tests; no regular non-system user may limit scenario coverage.

### `sources/base-system/shadow/tests/log/faillog/16_faillog_extra_arg/config/etc/shadow`
- **Purpose:** Secure password/aging fixture for accounts in `passwd`.
- **Important configuration:** `root` has a real hash (`$1$...` MD5-crypt style), most others `*` (locked/non-login), `Debian-exim` uses `!` (explicit lock).
- **Key symbols/format:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; common aging values (`0:99999:7`).
- **Dependencies:** Must maintain one-to-one name mapping with `passwd`; consumed by shadow suite and PAM-aware account tools.
- **Integration role:** Enables `faillog`-related commands to run against predictable auth metadata in test isolation.
- **Risks:** Legacy hash format is weak for real systems (acceptable in fixture context); semantic differences of `*` vs `!` may affect edge-case behavior if tests rely on lock-state interpretation.

### Study Notes
- These four files form a coherent mini `/etc` identity/auth dataset for test isolation.
- Cross-file invariants to verify when editing fixtures:  
  `passwd.name == shadow.name` and `group.name == gshadow.name`, plus `passwd.gid` exists in `group`.
- For this specific case (`16_faillog_extra_arg`), fixture stability matters more than real-world security hardening.

