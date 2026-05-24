# Research: sources/base-system/shadow/man/cs/man5/gshadow.5

Source group: `group-004467-77e361c14fb7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/man/cs/man5/faillog.5](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/man/cs/man5/faillog.5)
- Purpose: Documents `/var/log/faillog`, a fixed-record binary log keyed by numeric UID for failed login tracking and lockout thresholds.
- Important symbols/config: `struct faillog { short fail_cnt; short fail_max; char fail_line[12]; time_t fail_time; }`; tracks count since last success, max allowed failures, last TTY/line, last failure time.
- Dependencies: Consumed by account/login tooling in `shadow`; references `faillog(8)`.
- Integration role: Operational state store for per-account failure policy enforcement and reporting.
- Risks: UID-indexed fixed records can create sparse/large files on high UID ranges; binary format portability concerns (`time_t` size/ABI); incorrect handling may cause false lockouts or missed lockouts.
- Study notes: Compare with `faillog(8)` behavior and PAM auth-failure modules to see who updates `fail_cnt` and when reset occurs.

### [sources/base-system/shadow/man/cs/man5/gshadow.5](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/man/cs/man5/gshadow.5)
- Purpose: Defines `/etc/gshadow` as sensitive group shadow data (group password/admin/member control).
- Important symbols/config: Colon-separated fields: group name, encrypted password, comma-separated group admins, comma-separated group members; password here overrides `/etc/group`.
- Dependencies: `crypt(3)` for hash format, `pam(7)` affects effective login behavior, related files `/etc/group` and `/etc/gshadow`, tools like `newgrp`/`gpasswd`.
- Integration role: Security-focused companion to `/etc/group`, separating sensitive credentials from world-readable group metadata.
- Risks: If readable by normal users, group-password secrecy is lost; malformed password marker usage (`!`, `*`) can unintentionally block or alter access; divergence between `/etc/group` and `/etc/gshadow` can create confusing auth behavior.
- Study notes: Verify actual parser/validator rules in `gpasswd`/`newgrp` and synchronization workflows between `group` and `gshadow`.

### [sources/base-system/shadow/man/cs/man5/passwd.5](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/man/cs/man5/passwd.5)
- Purpose: Describes `/etc/passwd` user account database format and semantics.
- Important symbols/config: Record format `login_name:passwd:UID:GID:user_name:directory:shell`; shell defaults to `/bin/sh` if empty; password field may contain lock markers instead of usable hash.
- Dependencies: Related to `passwd(1)`, `login(1)`, `group(5)`; requires matching `GID` entry in `/etc/group`.
- Integration role: Primary account identity map used system-wide (UID/GID/home/shell), with auth details often delegated to `/etc/shadow`.
- Risks: Structural errors (field count, invalid UID/GID, bad shell/home) can break login/session startup; stale guidance here assumes encrypted passwords in `/etc/passwd`, which is insecure on modern systems unless shadowing is used.
- Study notes: Cross-check with current `shadow`-based setup (`x` placeholder in passwd field) and NSS source ordering (`/etc/nsswitch.conf`).

### [sources/base-system/shadow/man/cs/man5/shadow.5](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/man/cs/man5/shadow.5)
- Purpose: Defines `/etc/shadow` secure password hash and password-aging policy fields.
- Important symbols/config: 9 logical fields: login, hash, last-change (days since 1970-01-01), min days, max days, warn days, inactive days after expiry, account-expire date, reserved.
- Dependencies: `crypt(3)`, account tools (`chage`, `passwd`, `login`, `su`, `pwconv`, `pwunconv`), and `/etc/passwd` precedence rules.
- Integration role: Authoritative credential/aging policy backend; overrides password-related data in `/etc/passwd`.
- Risks: Permission misconfiguration exposes password hashes; inconsistent min/max aging values can make password changes impossible; account-expiry/inactive misconfiguration can silently lock users out.
- Study notes: This text reflects older hash-length expectations; verify current hash schemes and field parsing in modern `shadow` sources before relying on length constraints.

