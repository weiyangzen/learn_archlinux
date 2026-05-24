# Research: sources/base-system/shadow/po/sv.po

Source group: `group-004533-47b6e438d12e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/po/sv.po`

- **Purpose**: Swedish (`sv`) gettext catalog for `shadow` user/group/account-management tools (e.g., `login`, `passwd`, `useradd`, `usermod`, `group*`, `chage`, `vipw`).
- **Key metadata/config**:
  - `POT-Creation-Date: 2025-12-30`
  - `PO-Revision-Date: 2011-11-25` (very old vs template date)
  - `Plural-Forms: nplurals=2; plural=n != 1;`
- **Important symbols/patterns**:
  - `msgid`/`msgstr` pairs, many marked `#, c-format` (runtime `%s/%d/%lu/%jd` interpolation must match).
  - `msgid_plural` blocks with `msgstr[0]`/`msgstr[1]`.
  - Many `#, fuzzy` entries and multiple empty `msgstr ""` (untranslated).
  - Obsolete strings retained as `#~ msgid` history.
- **Dependencies**:
  - GNU gettext toolchain (`msgfmt`, `msgmerge`, `xgettext`) and runtime `libintl` lookup.
  - Indirectly tied to many shadow features surfaced in messages (PAM, SELinux, subuid/subgid, BTRFS, chroot/prefix options).
- **Integration role**:
  - UI/CLI text layer only; no business logic.
  - Loaded when locale is Swedish; fallback to source language for missing strings.
- **Risks**:
  - Staleness and coverage gaps due old revision date.
  - Fuzzy/untranslated security-critical prompts can create operator confusion.
  - Potential format-string mismatch risks in translated `c-format` entries.
- **Study notes**:
  - Prioritize audit of `fuzzy` and empty translations.
  - Validate with `msgfmt --check-format`.
  - Focus review on newer option/help text (SELinux, subordinate IDs, BTRFS, new flags), where drift is most likely.

## `sources/base-system/shadow/po/tl.po`

- **Purpose**: Tagalog (`tl`) gettext catalog for the same `shadow` command suite.
- **Key metadata/config**:
  - `Project-Id-Version: shadow 4.0.18`
  - `POT-Creation-Date: 2025-12-30`
  - `PO-Revision-Date: 2007-11-26` (very old)
  - `Plural-Forms: nplurals=2; plural=n>1;`
- **Important symbols/patterns**:
  - Heavy presence of `#, fuzzy`, empty `msgstr`, and partial/legacy translations.
  - `c-format` and pluralized messages are present and need strict placeholder/index consistency.
  - Large block of obsolete `#~` entries indicates long-lived drift.
- **Dependencies**:
  - Same gettext compilation/runtime path as other locales.
  - Message domain spans PAM/SELinux/login/account-management features via string references.
- **Integration role**:
  - Localization layer for Tagalog output; affects help text, warnings, and interactive prompts.
  - Missing strings likely display in English, producing mixed-language UX.
- **Risks**:
  - Highest staleness risk among provided files (2007 revision against 2025 template).
  - Incomplete translations in auth/account flows may reduce clarity in sensitive operations.
  - Format/placeholder errors are possible in fuzzy or copied entries.
- **Study notes**:
  - Treat as modernization candidate: run merge/update cycle first, then targeted translation pass.
  - Validate with `msgfmt --check-format` and fuzzy-report tooling.
  - Linguistic QA needed for plural handling and consistency across command help sections.

