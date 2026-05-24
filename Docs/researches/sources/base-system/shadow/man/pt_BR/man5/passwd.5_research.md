# Research: sources/base-system/shadow/man/pt_BR/man5/passwd.5

Source group: `group-004500-4ed8548092a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/base-system/shadow/man/pt_BR/man5/passwd.5](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/man/pt_BR/man5/passwd.5)

**Purpose**
Portuguese (`pt_BR`) man page for `passwd(5)`, documenting the `/etc/passwd` account database format and operational/security caveats.

**Important symbols/configuration**
- Record schema: `account:password:UID:GID:GECOS:directory:shell`
- Key fields described: login name, password placeholder/hash, numeric IDs, home directory, login shell.
- Security guidance: mentions `*` in password field and separation with `/etc/shadow`.
- Behavioral notes: empty shell defaults to `/bin/sh`; nonexistent shell blocks `login(1)`.

**Dependencies**
- Runtime files/commands referenced: `/etc/passwd`, `/etc/shadow`, `/etc/group`, `passwd(1)`, `login(1)`, `su(1)`, `group(5)`, `shadow(5)`.
- Document format dependency: `man`/`troff` macros (`.TH`, `.SH`, `.TP`, etc.).

**Integration role**
Localized documentation shipped with the `shadow` package; helps Portuguese-speaking admins interpret account-file semantics used by core auth/account tooling.

**Risks / caveats**
- Historical security statements are partly legacy (`rlogin`, `rsh`, cron/mail filter caveats) and may be misread in modern PAM/systemd contexts.
- Advice around `*` as an account-lock mechanism is nuanced and explicitly warns it may not fully block all access paths.
- Translation is old (2000) and contains typos; terminology may not align with current upstream wording.

**Study notes**
- Distinguish identity mapping (`/etc/passwd`) from secret storage (`/etc/shadow`).
- Treat shell and password-field changes as partial controls; validate with modern account-locking practices (`passwd -l`, `usermod -L`, PAM policy).
- Useful cross-read: `shadow(5)` for aging semantics and lock/expiry behavior details.

---

## FILE: [sources/base-system/shadow/man/pt_BR/man5/shadow.5](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/man/pt_BR/man5/shadow.5)

**Purpose**
Portuguese man page for `shadow(5)`, defining `/etc/shadow` encrypted-password and password-aging fields.

**Important symbols/configuration**
- Describes 9 logical fields: username, encrypted password, last change day, min days, max days, warn days, inactive days, account-expire day, reserved.
- Time base: days since 1970-01-01.
- States policy interactions: min/max day constraints and inactive/disable behavior.

**Dependencies**
- References `/etc/passwd` and `/etc/shadow`.
- Cross-references: `chage(1)`, `login(1)`, `passwd(1)`, `su(1)`, `shadow(3)`, `pwconv(8)`, `pwunconv(8)`, `sulogin(8)`.

**Integration role**
Companion localized spec for admins/tools managing password aging and account disablement in the `shadow` suite.

**Risks / caveats**
- Hash description (“13 to 24 chars” `crypt(3)` style) is legacy and does not reflect modern hash schemes (`$id$...`, variable length).
- If read literally, outdated constraints could mislead implementers or auditors.
- Translation age and concise wording may omit newer edge-case semantics present in current upstream manuals.

**Study notes**
- Use this file mainly for field intent/order, not modern hash-format limits.
- Verify operational behavior against current `shadow-utils` and PAM stack in target distro.
- Cross-check with `chage(1)` and current `shadow(5)` upstream for contemporary aging/expiry rules.

