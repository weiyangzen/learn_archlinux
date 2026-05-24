## `sources/desktop/gnome-control-center/po/uk.po` (CHUNK `chunk-b0b167af0368-00001-of-00002`)

### Purpose
Ukrainian (`uk`) gettext catalog for GNOME Control Center. It maps UI/source strings (`msgid`) to localized text (`msgstr`) across many settings panels (Apps, Network, Privacy, Power, Printers, Sound, etc.).

### Important symbols and configuration
- Header metadata defines catalog identity and lifecycle:
  - `Project-Id-Version: gnome-control-center`
  - `POT-Creation-Date` / `PO-Revision-Date` (both 2026-04-02 in this chunk)
  - `Language: uk`
  - `X-Generator: Lokalize`
- Pluralization is critical:
  - `Plural-Forms: nplurals=4; ...`
  - Uses `msgid_plural` with `msgstr[0..3]`, matching Ukrainian grammar.
- Context-sensitive keys appear via `msgctxt` (e.g., keyboard keys, profile quality, status labels).
- Source references (`#:`) point to `.c`, `.blp`, `.ui`, `.desktop.in`, `.xml.in` files, showing exact origin in code/UI templates.
- Mnemonics and markup are preserved in translations:
  - Access keys with `_` (e.g., `_Cancel`)
  - Inline markup like `<b>`, `<a href=...>`.

### Dependencies
- GNU gettext/libintl runtime loading of locale catalogs.
- GNOME build extraction pipeline (strings from C, Blueprint `.blp`, Gtk UI `.ui`, desktop metadata).
- Translator tooling/workflow (evidenced by Lokalize metadata).

### Integration role
Acts as the locale data layer for GNOME Settings when `LANG/LC_MESSAGES=uk*`. It localizes:
- Panel labels and descriptions.
- Dialog titles/buttons.
- Status/reason strings from runtime subsystems (NetworkManager/CUPS/Thunderbolt/security checks/etc.).
- Search keywords in `.desktop` entries (important for localized Settings search/discovery).

### Risks and quality concerns
- Placeholder integrity risk: `%s`, `%d`, `%u`, `%1$s` must remain type/order compatible.
- Markup integrity risk: malformed/altered `<b>`, `<a>` tags can break UI rendering.
- Mnemonic collisions risk: `_` accelerators may conflict within the same dialog.
- Terminology consistency risk across many modules (e.g., “Hotspot”, “Secure Boot”, “Profile”).
- Partial untranslated English strings exist (e.g., some removable-media labels); may be intentional but worth review.
- This is only chunk 1 of 2 and ends mid-entry, so final-file consistency cannot be fully assessed from this view alone.

### Study notes
- For audits, prioritize:
  - All pluralized entries.
  - High-impact dialogs (destructive actions, security/privacy/network).
  - Entries with format specifiers and HTML-like markup.
- Cross-check with referenced source paths when validating wording in context, especially for `msgctxt`-dependent terms.
