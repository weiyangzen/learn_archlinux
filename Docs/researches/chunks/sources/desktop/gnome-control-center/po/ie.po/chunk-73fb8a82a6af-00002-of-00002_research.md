## CHUNK Notes — `sources/desktop/gnome-control-center/po/ie.po` (chunk `00002/00002`)

### Purpose
This chunk is a GNU gettext PO localization segment for GNOME Control Center, covering mostly WWAN/mobile-network UI text, shell/application metadata, shortcuts, GSettings schema descriptions, and some audio-device plural labels.

### Important symbols / configuration
- `msgid` / `msgstr`: source string and localized string pairs.
- Flags:
  - `#, fuzzy`: translation is uncertain/outdated and should be reviewed.
  - `#, c-format`: contains format placeholders (`%d`, `%u`, `%1$u`) that must be preserved exactly.
- Context/pluralization:
  - `msgctxt "Network mode"` disambiguates identical source text (`Unknown`).
  - `msgid_plural` with `msgstr[0]`, `msgstr[1]` for plural rules.
- Translator constraints appear in comments (e.g., search keywords with required semicolon separators).

### Dependencies
- Gettext/i18n pipeline (`xgettext`, `msgfmt`, runtime gettext lookup).
- String consumers across GNOME Control Center components referenced in comments:
  - WWAN C/UI files: `cc-wwan-device.c`, `cc-wwan-device-page.c`, `*.ui`, dialogs.
  - Shell app files: `cc-application.c`, `cc-window.ui`, `org.gnome.Settings.gschema.xml`.
  - Audio subproject: `subprojects/gvc/gvc-mixer-control.c`.

### Integration role
- Provides end-user localized labels/messages for:
  - Mobile network mode selection (2G/3G/4G/5G combinations).
  - SIM unlock/PIN/PUK flows and error feedback.
  - GNOME Settings shell UI, menu/help, app metadata, and schema descriptions.
  - Audio input/output device count labels.

### Risks
- High untranslated/fuzzy density in this chunk (`msgstr ""` and many `fuzzy` entries) can cause fallback to English or incorrect UX.
- Several fuzzy translations look semantically wrong for telecom terms (e.g., generic “Preferet”, `%3g ms` reused for network-mode labels).
- Placeholder safety risk in `c-format` strings if translators alter specifiers/order.
- Plural handling risk for retry/error messages if locale plural forms or entries are incomplete.
- Search keyword strings and delimiter rules are easy to break, affecting discoverability.

### Study notes
- Prioritize QA on WWAN/SIM security-path strings (PIN/PUK prompts, remaining-attempt warnings, lock settings).
- Validate all `c-format` entries with `msgfmt --check-format`.
- Review and clear `fuzzy` flags in telecom/network mode and shell-facing strings before release.
- Confirm plural-form header compatibility with all `msgid_plural` entries in this file (not visible in this chunk).
