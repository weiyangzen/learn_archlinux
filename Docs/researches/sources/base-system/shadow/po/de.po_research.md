# Research: sources/base-system/shadow/po/de.po

Source group: `group-004516-d684743bf85d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/po/de.po`

- **Purpose**
  - German gettext catalog for the `shadow` suite (login/account/group/password management tools).
  - Maps English `msgid` runtime/UI/error/help text to German `msgstr` for CLI programs such as `login`, `passwd`, `su`, `useradd/usermod/userdel`, `groupadd/groupmod/groupdel`, `chage`, `faillog`, `lastlog`, and related helpers.

- **Important symbols/configuration surfaced by strings**
  - Locale metadata header: `Project-Id-Version`, `POT-Creation-Date: 2025-12-30`, `PO-Revision-Date: 2020-09-22`, `Plural-Forms: nplurals=2`.
  - Security/account policy keys appear heavily in messages: `UID_MIN/MAX`, `GID_MIN/MAX`, `SYS_UID/GID_*`, `SUB_UID/GID_*`, `ENCRYPT_METHOD`, SHA/BCRYPT/YESCRYPT rounds, `LASTLOG_UID_MAX`.
  - Auth/security subsystems visible in text: PAM (`pam_start`, `pam_chauthtok`), SELinux (`libsemanage`, SELinux mapping/range), chroot/prefix handling (`--root`, `--prefix`), subordinate IDs, BTRFS home subvolume support.

- **Dependencies (inferred from message domains)**
  - GNU gettext PO toolchain for extraction/merge/compile.
  - `shadow` binaries and their option parsers/help generators.
  - Runtime integrations implied by messages: PAM, libcrypt, SELinux/libsemanage, audit, filesystem/userdb files (`/etc/passwd`, `/etc/shadow`, `/etc/group`, `/etc/gshadow`, lastlog/faillog).

- **Integration role**
  - This file is part of i18n packaging; at build/release time it is compiled (typically to `.mo`) and loaded when locale is German.
  - Centralizes user-facing diagnostics and help output, including high-impact security and account-management feedback.

- **Risks / quality concerns visible in file**
  - Many `#, fuzzy` entries and several empty `msgstr ""` indicate incomplete or stale translations.
  - Header date mismatch (`POT` much newer than `PO-Revision`) suggests backlog after upstream string changes.
  - Placeholder-heavy strings (`%s`, `%lu`, `%jd`, multiline/plurals) are high risk for formatting/grammar errors if not kept in sync.
  - Some translated texts look semantically off in context (e.g., reused older wording for newer msgids), which can mislead admins during critical operations.

- **Study notes**
  - Prioritize review of fuzzy/empty entries and changed format-specifier messages first.
  - Validate plural forms and `%` placeholder parity with `msgid`.
  - Spot-check security-sensitive flows (`passwd`, `su`, SELinux, subordinate IDs, lockout/expiry messages) for precision and consistency.
  - If maintaining this repo, run standard PO QA (`msgfmt --check`, fuzzy cleanup, merge with current POT) before release.

