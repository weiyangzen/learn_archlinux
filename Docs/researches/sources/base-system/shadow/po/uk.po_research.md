# Research: sources/base-system/shadow/po/uk.po

Source group: `group-004535-440fa8884039`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/po/uk.po`

**Purpose**
- Ukrainian (`uk`) GNU gettext catalog for the `shadow` user/group/account-management suite.
- Provides localized CLI/help/error/authentication messages across many `shadow` tools (`login`, `passwd`, `useradd`, `usermod`, `group*`, `vipw`, `lastlog`, `faillog`, SELinux/subid helpers, etc.).

**Important symbols / configuration**
- Standard PO structure: `msgid` (source English) -> `msgstr` (Ukrainian).
- Header metadata is significant:
  - `POT-Creation-Date: 2025-12-30`
  - `PO-Revision-Date: 2022-05-16`
  - `Plural-Forms: nplurals=3; ...` (Ukrainian plural logic).
- Flags in entries:
  - `c-format`: translations must preserve printf placeholders (`%s`, `%ld`, `%jd`, `%ju`, etc.).
  - `fuzzy`: translation needs review/confirmation.
  - `#~`: obsolete historical strings retained for reference.
- Contains many option/help strings; exact punctuation/spacing/newlines are part of UX correctness.

**Dependencies**
- Consumed by gettext/libintl machinery in shadow build/runtime.
- Tied to source strings emitted by shadow C code paths (PAM, SELinux, chroot, subuid/subgid, filesystem ops), but this file itself is data-only.

**Integration role**
- Part of repo localization assets for base system package `shadow`.
- Affects end-user/admin-facing output in Ukrainian across account lifecycle and authentication flows.
- Must stay aligned with the current `.pot` template to avoid missing or stale translations.

**Risks**
- Version drift is visible (template 2025 vs translation revision 2022): likely untranslated or semantically stale entries.
- Multiple `fuzzy` entries and some empty `msgstr` indicate partial coverage.
- Placeholder mismatch risk in `c-format` messages can cause malformed output or runtime format issues.
- Security/operations sensitivity: mistranslation of auth/account-lock/expiration text can mislead administrators or users.

**Study notes**
- Prioritize audit of `fuzzy` + empty entries first.
- Validate all format specifiers and pluralized blocks (`msgid_plural`/`msgstr[0..2]`) against source.
- Focus on newer strings that indicate upstream evolution (`%jd/%ju`, `fd:<pidfd>`, `--stdin`, `--selinux-range`, mailbox sync/close messages).
- Keep terminology consistent for critical domains: authentication, lockouts, SELinux mapping, UID/GID/subid ranges, and account expiration.

