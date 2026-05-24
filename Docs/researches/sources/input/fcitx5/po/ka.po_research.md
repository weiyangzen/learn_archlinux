# Research: sources/input/fcitx5/po/ka.po

Source group: `group-022554-31fd732acffc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/fcitx5/po/he.po`

- **Purpose**: Hebrew gettext catalog for `fcitx5`; localizes UI/config/help text spanning core IM, keyboard module, Wayland/X11 frontends, diagnostics scripts, and desktop metadata.
- **Important symbols/config**:
  - Header metadata: `Language: he`, `Plural-Forms: nplurals=3; ...`.
  - Mixed entry types: plain `msgid/msgstr`, `msgctxt "Key name"`, and format-tagged entries (`#, c++-format`, `#, sh-format`, `#, sh-printf-format`) that must preserve placeholders like `{0}` and `${1}`.
- **Dependencies**: GNU gettext toolchain (`po` -> `mo`), source extraction from many C++/shell/desktop/metainfo files, and Transifex translation workflow.
- **Integration role**: Supplies Hebrew strings for runtime UI, tray/menu text, notifications, input-method switching UX, and `fcitx5-diagnose` output guidance.
- **Risks**:
  - Very high untranslated ratio (`msgstr ""` across most entries) causes fallback to English and inconsistent UX.
  - Format-token safety risk if translators later alter `{0}`/`${1}` incorrectly.
  - RTL language coverage is effectively incomplete, so Hebrew users see mostly non-localized UI.
- **Study notes**: Use as a “low-coverage locale” baseline for i18n QA (fallback behavior, placeholder validation, plural handling).

---

### `sources/input/fcitx5/po/ja.po`

- **Purpose**: Japanese localization catalog with broad coverage across the same fcitx5 modules and scripts.
- **Important symbols/config**:
  - `Language: ja`, `Plural-Forms: nplurals=1; plural=0;`.
  - Extensive use of `msgctxt "Key name"` and formatted strings (`c++/sh` format flags), including long diagnostic guidance text.
- **Dependencies**: Same gettext/transifex pipeline; depends on source message stability because this file mirrors many subsystems.
- **Integration role**: Likely primary East-Asian locale for full end-user experience (settings UI, diagnostics, frontend/backend names, hotkey labels).
- **Risks**:
  - Some entries remain untranslated or partly anglicized, creating terminology inconsistency.
  - Long technical strings increase risk of placeholder or punctuation drift during updates.
  - Header `PO-Revision-Date` appears old vs. recent translator activity; metadata freshness may be inconsistent.
- **Study notes**: Good reference locale for near-complete coverage and style consistency checks; also useful to diff against low-coverage locales (`he`, `ka`) for missing-key detection.

---

### `sources/input/fcitx5/po/ka.po`

- **Purpose**: Georgian localization catalog for fcitx5, currently partial.
- **Important symbols/config**:
  - `Language: ka`, `Plural-Forms: nplurals=2; plural=(n!=1);`.
  - Contains translated UI/key-name subsets, but many empty `msgstr` remain, including important configuration/help messages.
  - Includes same format-sensitive entries (`{0}`, `${1}`) that require strict preservation.
- **Dependencies**: gettext compilation, extraction from C++/shell/desktop sources, and ongoing Transifex contribution updates.
- **Integration role**: Provides partial Georgian UI coverage while relying heavily on fallback English for untranslated paths.
- **Risks**:
  - Partial localization leads to mixed-language UI and lower usability.
  - Terminology quality risk in some key-name translations (semantic ambiguity can affect hotkey discoverability).
  - Future updates must carefully maintain formatter placeholders in currently untranslated long diagnostic strings.
- **Study notes**: Treat as an “in-progress locale”; prioritize high-visibility strings (settings, diagnostics, hotkey/help text) and run automated placeholder checks before release.

