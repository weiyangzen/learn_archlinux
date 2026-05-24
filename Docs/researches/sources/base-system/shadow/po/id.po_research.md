# Research: sources/base-system/shadow/po/id.po

Source group: `group-004522-f0a2fafa0cc4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/po/id.po`

- **Purpose**: Indonesian (`Language: id`) GNU gettext catalog for `shadow` user/group/account-management tools (e.g., `login`, `passwd`, `useradd`, `usermod`, `group*`, `su`).
- **Important symbols/configuration**:
  - PO header fields: `Project-Id-Version: shadow 4.0.15`, `POT-Creation-Date: 2025-12-30`, older `PO-Revision-Date: 2007-11-25`.
  - `Plural-Forms: nplurals=1; plural=0;` (Bahasa Indonesia uses one plural form).
  - Many `#, c-format` entries with `%s/%d/%ld/%ju` placeholders.
  - Many `#, fuzzy` markers and multiple empty `msgstr ""` entries.
  - Contains active strings and many obsolete historical strings (`#~`).
- **Dependencies**:
  - GNU gettext PO workflow (`msgid/msgstr`, fuzzy handling, plural rules).
  - Upstream `shadow` message templates (`.pot`) and C format-string compatibility.
- **Integration role**:
  - Provides localized CLI output/help/error messages when `shadow` tools run under Indonesian locale.
  - Impacts user-facing safety-critical messaging (authentication, account expiry, lock/unlock, SELinux, UID/GID/subid operations).
- **Risks**:
  - Untranslated/empty strings can fall back to English, causing mixed-language UX.
  - `fuzzy` entries may be semantically stale after upstream wording changes.
  - Format placeholder drift is high risk (`c-format` mismatches can break output or crash in strict checks).
  - Very old translation revision date vs new POT date suggests maintenance lag.
- **Study notes**:
  - Prioritize reviewing blank and fuzzy strings in security/admin paths first (`passwd`, `su`, `login`, `useradd/usermod`, SELinux, subuid/subgid).
  - Validate with gettext checks (`msgfmt --check-format`) and placeholder parity audits.
  - Review pluralized failure/login messages even with single-form Indonesian rule to ensure intended phrasing.

## FILE: `sources/base-system/shadow/po/it.po`

- **Purpose**: Italian (`Language: it`) gettext catalog for the same `shadow` command suite; includes translator convention notes for key terminology.
- **Important symbols/configuration**:
  - Header shows `Project-Id-Version: shadow 4.1.1`, `POT-Creation-Date: 2025-12-30`, `PO-Revision-Date: 2008-03-27`.
  - `Plural-Forms: nplurals=2; plural=(n != 1);` for Italian singular/plural behavior.
  - Extensive `c-format` coverage, plus many `fuzzy` entries and some empty translations.
  - Includes translation policy comments at top (terminology consistency guidance).
  - Also includes deprecated historical entries (`#~`).
- **Dependencies**:
  - Same gettext toolchain and `shadow` POT synchronization requirements.
  - Correct handling of printf-style placeholders and plural forms (`msgid_plural` + `msgstr[0/1]`).
- **Integration role**:
  - Supplies Italian runtime/help/error text for account and authentication management tools.
  - Particularly important for operational/admin actions where wording precision matters.
- **Risks**:
  - Fuzzy/empty entries can cause partial English fallback and inconsistent admin UX.
  - Outdated translation age relative to POT indicates potential semantic drift.
  - Placeholder mismatch risk remains in edited/legacy fuzzy lines.
  - Old obsolete blocks may hide prior wording decisions but are not active translations.
- **Study notes**:
  - Italian file appears generally more complete than `id.po`, but still needs focused cleanup of fuzzy and untranslated modern strings.
  - High-value review targets: new options/help text, SELinux/subid/subgid/btrfs-related messages, and lock/account-state warnings.
  - Run format and plural validation during refresh to avoid runtime localization regressions.

