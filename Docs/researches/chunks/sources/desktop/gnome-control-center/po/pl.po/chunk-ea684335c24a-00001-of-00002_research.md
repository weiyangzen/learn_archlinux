## `sources/desktop/gnome-control-center/po/pl.po` (chunk `00001/00002`)

### Purpose
Polish gettext catalog for **GNOME Control Center** (`gnome-control-center`), mapping English UI strings (`msgid`) to Polish (`msgstr`) across many Settings panels (Apps, Display, Network, Power, Privacy, Printers, Users, etc.).

### Important symbols / configuration
- **PO header metadata**:
  - `Project-Id-Version: gnome-control-center`
  - `POT-Creation-Date: 2026-02-10`
  - `PO-Revision-Date: 2026-03-28`
  - `Language: pl`
  - `Plural-Forms: nplurals=3; ...` (Polish 3-form plural rule).
- **Format-sensitive entries**:
  - `#, c-format` strings with `%s`, `%d`, `%u`, `%.2lf`, positional args (`%1$s`).
  - `msgid_plural`/`msgstr[0..2]` blocks.
- **Context and disambiguation**:
  - `msgctxt` used for domain-specific meaning (e.g., battery names, security labels, keybinding/search terms).
- **UI mnemonic markers**:
  - Leading `_` in labels (e.g., `_Cancel`, `_Apply`) for keyboard accelerators.
- **Source references**:
  - `#:` lines bind strings to `.blp`, `.ui`, `.c`, `.desktop.in`, `.xml.in` files.

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgfmt`, `msgmerge`) and runtime i18n loading.
- GNOME translation workflow (l10n team metadata, translators, bug URL).
- Tight coupling to upstream source string stability in referenced C/UI files.

### Integration role
This file is the Polish localization layer consumed at runtime by GNOME Settings. It provides translated labels, dialogs, errors, statuses, search keywords, and accessibility text for most core settings surfaces.

### Risks
- **Placeholder mismatch risk** (`%` specifiers, positional args) can break rendering or crash format calls.
- **Plural-form correctness risk** in Polish if counts or grammatical cases are mistranslated.
- **Mnemonic collisions** (`_`) can create conflicting shortcuts in the same dialog.
- **Semantic drift** where security/network/privacy wording must stay precise.
- **Catalog staleness** if source strings changed after `POT-Creation-Date`.
- This chunk ends mid-entry (`panels/system/users/cc-...`), so remainder-dependent consistency cannot be verified here.

### Study notes
- Prioritize QA on `c-format` + pluralized entries first.
- Check consistency of recurring system terms (e.g., “Wyłączone”, “Automatycznie”, “Zabezpieczenia”, “Położenie”).
- Validate translated `.desktop` keyword lists for search discoverability and semicolon formatting.
- In chunk 2, verify continuation integrity (no broken msg blocks at boundary).
