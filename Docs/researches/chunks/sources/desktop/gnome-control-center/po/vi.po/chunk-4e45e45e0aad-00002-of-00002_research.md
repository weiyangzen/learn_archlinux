### `sources/desktop/gnome-control-center/po/vi.po` (chunk `00002-of-00002`)

- **Purpose**
  - Vietnamese (`vi`) gettext catalog entries for GNOME Control Center UI.
  - This chunk covers many panels: Users, Universal Access, Wacom, Wellbeing, WWAN, shell/app metadata, and some `gvc` audio strings.

- **Important symbols / configuration patterns**
  - `msgid` / `msgstr`: source English to Vietnamese mapping.
  - `msgctxt`: disambiguation contexts (for example `"Password mode"`, `"shortcut window"`, `"cursor size"`).
  - `#, c-format`: format-string sensitive entries (`%s`, `%d`, `%u`, `%ld`, positional `%1$u`).
  - `msgid_plural` + `msgstr[0]`: pluralized translations.
  - Access key markers (`_`) in translated strings for GTK mnemonics.
  - Obsolete legacy translations are present with `#~` and are not active at runtime.

- **Dependencies**
  - GNU gettext toolchain and runtime locale loading.
  - String extraction from C/UI/schema/desktop files in GNOME Control Center.
  - Correct parity with upstream source placeholders and plural forms.

- **Integration role**
  - Provides localized labels, errors, dialogs, accessibility descriptions, search keywords, and app metadata text shown in GNOME Settings when locale is Vietnamese.
  - Impacts UX discoverability (search keywords in `.desktop` terms) and clarity of warnings/security prompts.

- **Risks observed in this chunk**
  - **Format placeholder safety risk**: any mismatch in `%` placeholders can cause runtime formatting issues.
  - **Mnemonic collision/usability risk**: translated `_` accelerators may conflict or become awkward.
  - **Quality/consistency risk**: some strings show potential typo/inconsistency (example: `"Chưa biếts"` for `"No Data"`), mixed style/capitalization, and varied terminology.
  - **Semantic drift risk**: very large deprecated `#~` block can confuse maintenance if reused accidentally.

- **Study notes**
  - Treat this as a high-impact localization file: changes affect many panels across system settings.
  - Prioritize QA with gettext checks (`msgfmt --check --check-format`) and panel-level UI smoke tests in Vietnamese locale.
  - When reviewing, focus first on `c-format`, pluralized strings, and security/authentication prompts (Users/WWAN).
