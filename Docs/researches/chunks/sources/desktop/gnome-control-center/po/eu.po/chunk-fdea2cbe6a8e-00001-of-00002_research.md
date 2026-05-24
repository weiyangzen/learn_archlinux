### `sources/desktop/gnome-control-center/po/eu.po` (chunk `00001/00002`)

**Purpose**
- Basque (`eu`) gettext catalog for `gnome-control-center`.
- Provides localized UI text across many Settings panels (Apps, Network, Privacy, Power, Printers, Users, etc.).

**Important symbols / configuration**
- Standard gettext structure: `msgid`, `msgstr`, `msgctxt`, `msgid_plural`/`msgstr[n]`, and source refs via `#:`.
- Header metadata is meaningful for tooling and release sync:
  - `Project-Id-Version: gnome-control-center master`
  - `POT-Creation-Date: 2026-03-28`
  - `PO-Revision-Date: 2026-03-30`
  - `Language: eu`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Many entries are flagged `c-format`, so placeholder order/count must match.
- Mnemonics use `_` prefixes (e.g., `_Cancel`, `_Add`) and must remain unique/usable per dialog.
- Markup-bearing strings appear (e.g., `<a href=...>`, `<b>...</b>`) and require tag-safe translation.

**Dependencies**
- GNU gettext runtime and build-time extraction/merge flow (`.po` from `.pot`).
- Tightly coupled to upstream source strings in `.blp`, `.ui`, `.c`, and `.desktop.in` files referenced in `#: ...`.
- Relies on GNOME localization conventions (mnemonics, plural rules, context disambiguation via `msgctxt`).

**Integration role**
- Acts as a cross-cutting localization layer for the whole control-center UX.
- Translated status/error/security/privacy wording directly affects user trust and correctness of system operations.
- Desktop metadata/search keyword localization in `.desktop.in` strings impacts discoverability in GNOME Settings search.

**Risks observed in this chunk**
- Placeholder and plural mismatches can break runtime formatting or show wrong counts.
- Mnemonic collisions (`_`) can reduce keyboard accessibility.
- Markup/escaping mistakes can break rendering.
- Terminology consistency risk across many modules (same concept appears in multiple panels).
- At least one entry appears suspicious/mixed-language and likely needs review (the long ICC profile instruction string around `cc-color-panel.ui:313`).

**Study notes**
- Prioritize QA on: `c-format` entries, plural forms, markup strings, and security/privacy-critical dialogs.
- Run automated checks (`msgfmt --check` / gettext lint equivalents) plus UI smoke tests for dialogs with accelerators.
- Compare repeated terms (e.g., “Disabled”, “Automatic”, “Network”, “Security”) for consistency before finalizing translations.
