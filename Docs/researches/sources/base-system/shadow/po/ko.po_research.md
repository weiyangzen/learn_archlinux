# Research: sources/base-system/shadow/po/ko.po

Source group: `group-004526-e67b46d75833`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/po/ko.po`

**Purpose**
- Korean gettext catalog for `shadow` user/group/account-management tools (`login`, `passwd`, `useradd`, `usermod`, `group*`, `su`, `vipw`, etc.).
- Maps English `msgid` runtime/help/error strings to Korean `msgstr`.

**Important symbols/configuration**
- PO header shows:
  - `POT-Creation-Date: 2025-12-30`
  - `PO-Revision-Date: 2009-04-19` (very old vs template date)
  - `Language: ko`
  - `Plural-Forms: nplurals=1; plural=0;`
- Uses gettext flags:
  - `#, c-format` for printf-style placeholder validation.
  - `#, fuzzy` for uncertain/outdated translations.
  - `#~` obsolete historical entries.
- Includes many newer ids (`%jd`, subordinate uid/gid ranges, SELinux/BTRFS/tcb paths, chroot/prefix options), with multiple empty `msgstr ""` entries.

**Dependencies**
- GNU gettext PO workflow (`msgfmt`, `xgettext`, merge/update tooling).
- Runtime consumers are shadow binaries emitting localized strings.
- Format compatibility depends on libc printf semantics and exact placeholder parity.

**Integration role**
- Part of repo-wide localization layer under `po/`; compiled into `.mo` and loaded by locale.
- Directly affects CLI UX, admin safety messages, and option/help discoverability for Korean users.

**Risks**
- High drift risk: old revision date + many `fuzzy`/untranslated strings means mixed-language output.
- Placeholder mismatch risk in `c-format` strings can break formatting or produce wrong diagnostics.
- Security/ops clarity risk if critical auth/account-lock/SELinux warnings remain untranslated or mistranslated.

**Study notes**
- Prioritize clearing `fuzzy` and empty entries for security-sensitive paths (auth, lockouts, account expiry, privilege drops).
- Audit `%lu/%jd/%s` placeholder fidelity after upstream type-width changes.
- Re-run PO QA (`msgfmt --check-format`, fuzzy/untranslated reports) before release.

---

### `sources/base-system/shadow/po/nb.po`

**Purpose**
- Norwegian Bokmål gettext catalog for the same shadow toolchain messages.
- Provides localized command usage, warnings, and account-management prompts.

**Important symbols/configuration**
- PO header shows:
  - `POT-Creation-Date: 2025-12-30`
  - `PO-Revision-Date: 2018-03-05`
  - `Language: nb`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Same gettext metadata patterns:
  - `c-format` markers for formatted strings.
  - Many `fuzzy` entries.
  - Many `#~` obsolete entries retained for history.
- Compared with `ko.po`, this file appears more fully translated overall, but still has untranslated/fuzzy new strings.

**Dependencies**
- GNU gettext toolchain and shadow runtime localization loading.
- Correct placeholder handling across translated `printf` strings.

**Integration role**
- Locale pack for `nb` users; impacts operational readability of account/password/group administration flows.
- Complements other language catalogs in `po/` for multi-locale distribution.

**Risks**
- Template/version drift (2018 revision vs 2025 POT) may leave new options/messages incomplete.
- `fuzzy` and empty strings can cause inconsistent mixed English/Norwegian CLI output.
- Formatting risks where upstream specifiers changed (`%d`→`%jd`, new args in messages).

**Study notes**
- Focus review on fuzzy blocks tied to newly added features (subuid/subgid, SELinux, BTRFS, setgroups, prefix/chroot behaviors).
- Validate all `c-format` translations for argument count/order/type.
- Keep obsolete `#~` entries from obscuring active-status QA by tracking untranslated active entries separately.

