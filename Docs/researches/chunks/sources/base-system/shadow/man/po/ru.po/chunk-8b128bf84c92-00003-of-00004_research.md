## CHUNK: `sources/base-system/shadow/man/po/ru.po` (bytes 524288–786432)

### Purpose
This chunk is part of the Russian gettext catalog for Shadow man pages. It localizes documentation text for account-management tools, mainly `useradd`, `userdel`, `usermod`, and `vipw`/`vigr`.

### Important symbols/configuration
- `msgid` / `msgstr`: source English strings and Russian translations.
- `#, fuzzy`: translation marked as needing review (possibly stale/inexact).
- Empty `msgstr ""`: untranslated entries still pending.
- `#:` references like `useradd.8.xml.out:...`: links each message to generated XML manpage sources.
- Inline placeholders like `<_:option-1/>`, `<_:filename-2/>`: XML/itstool placeholder tokens that must be preserved exactly.
- `#~ msgid` / `#~ msgstr`: obsolete (historical) translation entries retained by gettext.

### Dependencies
- Gettext PO workflow (`msgfmt`, merge/update cycle).
- `itstool`/DocBook XML pipeline (placeholder-tagged message extraction).
- Upstream Shadow manpage XML (`*.8.xml.out`) for `useradd/usermod/userdel/vipw`.
- Feature domains referenced by text: SELinux (`semanage`), subordinate IDs (`subuid/subgid`), PAM/local passwd/shadow files, NIS/LDAP behavior.

### Integration role
This file feeds localized manpage builds for Russian docs in Shadow. It is documentation-only but operationally important for admin guidance: option semantics, warnings, defaults, exit reasons, and file paths shown to users.

### Risks
- High volume of `fuzzy` and empty translations can produce inconsistent or partially untranslated RU manpages.
- Security-sensitive wording (password visibility on CLI, force-delete behavior, SELinux mapping, non-unique UID/GID semantics) may drift from source if fuzzy strings are not reviewed.
- Placeholder token mistakes (`<_:.../>`) can break formatting/rendering or misplace option/file references.
- Obsolete `#~` blocks are not active output, but increase maintenance noise and can confuse reviewers during updates.

### Study notes
- Prioritize review of fuzzy/untranslated entries around:
  - `--uid/-o`, `--move-home`, `--selinux-user/--selinux-range`
  - subordinate ID range operations (`--add-subuids`, `--del-subuids`, `--add-subgids`, `--del-subgids`)
  - `useradd/userdel` hook dirs (`/etc/shadow-maint/*-pre.d/*`, `*-post.d/*`)
- Validate that new option names and semantics in `msgid` match RU text (several strings show recent upstream rewrites).
- Run translation QA focused on placeholder integrity and fuzzy resolution before release.
