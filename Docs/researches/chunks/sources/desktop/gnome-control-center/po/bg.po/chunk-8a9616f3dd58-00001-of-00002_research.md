### `sources/desktop/gnome-control-center/po/bg.po` (Chunk 1 of 2)

**Purpose**
- Bulgarian (`bg`) localization catalog for GNOME Control Center UI.
- Maps English `msgid` strings to Bulgarian `msgstr` across many panels (Apps, Background, Bluetooth, Color, Display, Keyboard, Network, Power, Printers, Privacy, Sharing, Sound, etc.).

**Important symbols / configuration**
- PO header metadata defines translation scope and behavior:
  - `Project-Id-Version: gnome-control-center main`
  - `POT-Creation-Date: 2026-02-10`
  - `PO-Revision-Date: 2026-02-13`
  - `Language: bg`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Uses standard gettext constructs:
  - `msgctxt` for disambiguation (e.g., display rotation, profile quality).
  - `msgid_plural` + `msgstr[0]/[1]` for plural handling.
  - `#, c-format` entries with `%s/%d/%u/...` placeholders.
- UI-specific markers preserved in translations:
  - Mnemonics (`_Cancel`, `_Add`, etc.).
  - Markup/escaped entities (`&amp;`, `<a href=...>`, `<b>...</b>`).

**Dependencies**
- GNU gettext toolchain (`msgfmt`, PO parsing rules).
- GNOME Control Center source references (`.blp`, `.ui`, `.c`) indicated by `#:` links.
- Runtime depends on locale loading via gettext domain for `gnome-control-center`.

**Integration role**
- This file is a locale resource layer, not business logic.
- Directly affects rendered UI text, discoverability (search keywords), and accessibility/usability in Bulgarian.
- Works alongside other locale files under `po/` and the template POT.

**Risks observed in this chunk**
- **Semantic drift risk**: some translations appear to shift meaning (example visible: `Remove All Shortcuts?` translated as “Use original shortcuts?”), which may change user intent in destructive dialogs.
- **Mnemonic collision risk**: many `_` accelerators across dense dialogs can conflict.
- **Format-string risk**: any mismatch in `%` placeholders or plural forms would cause runtime/UI issues.
- **Terminology consistency risk**: mixed wording for same concepts (e.g., app/program, hotspot wording, security terms) can reduce clarity.

**Study notes**
- For edits/review, prioritize checks for:
  - Placeholder parity (`%s/%d`, order, count).
  - Plural correctness (`msgid_plural` coverage for Bulgarian 2-form rule).
  - Mnemonic uniqueness within each dialog/page.
  - Markup integrity (`<a>`, `<b>`, entities) and punctuation consistency.
- This is a partial view (chunk 1/2); final conclusions on consistency should wait until the remaining chunk is reviewed.
