# Research: sources/base-system/shadow/man/ja/man5/login.access.5

Source group: `group-004489-ce123c301e42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/shadow/man/ja/man5/faillog.5](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/man/ja/man5/faillog.5)
- Purpose: Documents the per-account failed-login tracking file used by shadow tools.
- Important symbols/configuration: `struct faillog { fail_cnt; fail_max; fail_line[12]; fail_time; }`, fixed-length records indexed by UID, stored at `/var/log/faillog`.
- Dependencies: Read/updated by `faillog(8)` and login/authentication flow that records failed attempts.
- Integration role: Provides lockout-related state (count/limit/device/time) per user account.
- Risks: Binary fixed-record format is architecture-sensitive (`short`, `time_t`); direct/manual edits are unsafe. Large sparse UID spaces can imply large sparse files.
- Study notes: Understand this as a data-file contract for tooling, not a user-editable config format.

## [sources/base-system/shadow/man/ja/man5/limits.5](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/man/ja/man5/limits.5)
- Purpose: Defines per-user resource limits in `/etc/limits` (or `LIMITS_FILE` build-time override).
- Important symbols/configuration: Line format `user LIMITS_STRING`; tokens like `A/C/D/F/M/N/R/S/T/U/K/L/P`; `*` default entry; `-` disables limits for a user.
- Dependencies: Enforced by `login(1)` path; maps conceptually to `setrlimit(2)`, `setpriority(2)`, `umask(2)`.
- Integration role: Legacy login-time policy input for resource controls.
- Risks: No inline comments after username field; malformed strings are ignored/rejected; UID 0 accounts are not limited by this mechanism; limits are per-login session, not global/persistent.
- Study notes: Compare behavior with PAM limits in modern systems, since this mechanism is historical in many deployments.

## [sources/base-system/shadow/man/ja/man5/login.access.5](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/man/ja/man5/login.access.5)
- Purpose: Access-control table for login allow/deny decisions by `(user,host)` or `(user,tty)`.
- Important symbols/configuration: `permission:users:origins`; permission is `+`/`-`; supports `ALL`, `LOCAL`, domain/network patterns, `@netgroup`, and `EXCEPT`.
- Dependencies: Consumed by `login(1)` flow; can reference `/etc/group` for group-name matching fallback.
- Integration role: First-match ACL gate during login authorization.
- Risks: Rule order is security-critical (first match wins). Group matching only checks explicit group member lists, not primary GID semantics.
- Study notes: Model it as ordered firewall-like rules; default posture depends entirely on explicit policy lines.

## [sources/base-system/shadow/man/ja/man5/login.defs.5](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/man/ja/man5/login.defs.5)
- Purpose: Site-wide shadow suite defaults in `/etc/login.defs`.
- Important symbols/configuration: Key/value parser with types (string/bool/int/long); major keys include `PASS_*`, `UID_MIN/MAX`, `GID_MIN/MAX`, `UMASK`, `MAIL_DIR`, `USERDEL_CMD`, `CHFN_*`; includes program-to-parameter reference table.
- Dependencies: Used by shadow utilities (`useradd`, `groupadd`, `newusers`, `pwconv`, `userdel`, etc.).
- Integration role: Central default policy source for account provisioning and some account-management behavior.
- Risks: Page explicitly warns many runtime auth behaviors moved to PAM; admins may wrongly expect `login/passwd/su` to honor these values directly. `PASS_*` affects account creation defaults, not retroactive changes.
- Study notes: Separate “provisioning-time defaults” from “runtime auth enforcement”; verify PAM configs for effective policy.

## [sources/base-system/shadow/man/ja/man5/passwd.5](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/man/ja/man5/passwd.5)
- Purpose: Format and semantics of `/etc/passwd` account records.
- Important symbols/configuration: Fields are login name, password placeholder, UID, GID, gecos/comment, home, shell; notes optional legacy password-aging suffix and comment subkeys like `pri=`, `umask=`, `ulimit=`.
- Dependencies: Interacts with `login(1)`, `passwd(1)`, `su(1)`, and shadow conversion tools (`pwconv/pwunconv`).
- Integration role: Public account identity map; shell/home defaults consumed at login.
- Risks: Password field must be empty/placeholder when shadow is enabled; legacy crypt-length details here are historical and may not match modern hash formats.
- Study notes: Treat this page as legacy-compatible schema guidance; real secret material belongs in `/etc/shadow`.

## [sources/base-system/shadow/man/ja/man5/porttime.5](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/man/ja/man5/porttime.5)
- Purpose: Defines time-window restrictions for user logins per tty/port.
- Important symbols/configuration: `tty-list:user-list:time-list`; wildcards `*`; day tokens `Su Mo Tu We Th Fr Sa`, shortcuts `Wk`, `Al`, and ranges like `0900-1700`.
- Dependencies: Used by `login(1)` authorization logic.
- Integration role: Supplemental temporal access-control layer.
- Risks: Parsing and rule interpretation order can cause unintended deny/allow; overnight windows (`1700-0900`) require careful validation.
- Study notes: Build test cases for boundary times and overlapping entries to confirm expected behavior.

## [sources/base-system/shadow/man/ja/man5/shadow.5](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/man/ja/man5/shadow.5)
- Purpose: Format for protected password and aging data in `/etc/shadow`.
- Important symbols/configuration: Fields include encrypted password plus aging/expiry/inactive/account-expire/reserved columns, with day counts since 1970-01-01.
- Dependencies: Used by `login`, `passwd`, `su`, `chage`, and conversion tools; overrides password/aging info from `/etc/passwd`.
- Integration role: Primary credential-aging source in shadow-enabled systems.
- Risks: Must not be world-readable; historical password-length description may not reflect modern hash schemes; inconsistent min/max aging can lock users out.
- Study notes: Focus on field ordering and sentinel semantics; verify enforcement path through PAM/shadow stack in target distro.

## [sources/base-system/shadow/man/ja/man5/suauth.5](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/man/ja/man5/suauth.5)
- Purpose: Fine-grained policy file for controlling `su` behavior (`/etc/suauth`).
- Important symbols/configuration: Rule format `to-id:from-id:ACTION`; selectors include `ALL`, `ALL EXCEPT`, `GROUP`; actions `DENY`, `NOPASS`, `OWNPASS`; first-match wins.
- Dependencies: Evaluated by `su(1)`; group membership comes from `/etc/group`; parse errors logged via `syslogd` auth facility.
- Integration role: Optional policy override layer for `su` authentication/authorization behavior.
- Risks: Parser is strict about whitespace/tokenization; ordering mistakes can create privilege bypass or lockout; group matching requires explicit group member listing.
- Study notes: Treat as security-sensitive ACL language; linting and staged rollout are important before production use.

