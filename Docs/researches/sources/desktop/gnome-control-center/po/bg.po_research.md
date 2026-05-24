# Research: sources/desktop/gnome-control-center/po/bg.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/bg.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/bg.po/chunk-8a9616f3dd58-00001-of-00002_research.md` |
| 2 | 262144-389588 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/bg.po/chunk-8a9616f3dd58-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-8a9616f3dd58-00001-of-00002`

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

### Chunk 2: `chunk-8a9616f3dd58-00002-of-00002`

### `sources/desktop/gnome-control-center/po/bg.po` (CHUNK `...00002-of-00002`)

**Purpose**
- Bulgarian (`bg`) localization catalog for GNOME Control Center UI text.
- This chunk covers strings for many panels: Sound, System (About/DateTime/Region/Remote Desktop/SSH/Users), Universal Access, Wacom, Wellbeing, WWAN, and shell/app metadata.

**Important symbols/configuration**
- Standard gettext entries: `msgid`, `msgstr`, plus `msgctxt` for disambiguation (for example volume/windowing/fingerprint states).
- Uses `#, c-format` and plural pairs (`msgid_plural` + indexed `msgstr[n]`) for runtime-formatted strings.
- Source mapping via `#:` comments ties each string to concrete `.c`, `.blp`, `.desktop.in`, `.policy.in`, `.gschema.xml` files.
- Translator constraints embedded in comments:
  - Search-keyword lists must keep semicolon delimiters and trailing `;`.
  - Placeholder and markup preservation (`%s`, `%u`, `%d`, `%B`, `%R`, `<b>…</b>`, accelerator `_` markers).

**Dependencies**
- GNU gettext pipeline (PO compilation to MO at build/install).
- GNOME Control Center panel code and UI blueprints (`.c`, `.blp`) that call translation lookups.
- Desktop metadata/polkit/schema consumers (`.desktop`, `.policy`, `.gschema`) that load translated text at runtime.

**Integration role**
- Provides localized UX text, action labels, errors, hints, and search aliases across core settings panels.
- Also localizes CLI/help and shell-level strings (`cc-application`, shortcuts dialog, appdata), so it impacts both GUI and command usage surfaces.

**Risks observed in this chunk**
- Placeholder/format drift risk: incorrect `%` tokens or reordered format assumptions can break runtime formatting.
- Markup/accelerator risk: malformed HTML-like tags or conflicting `_` mnemonics can cause UI glitches/accessibility issues.
- Search discoverability risk: keyword lists are long and mixed-language; missing separators or noisy terms reduce panel search quality.
- Potential translation quality issue spotted: `"_Locate Pointer"` appears translated as “Откриване на принтер” (“locate printer”), likely semantic mismatch.

**Study notes**
- This is a partial view (second byte range), so header-level PO metadata (e.g., plural-form definition) is not visible here.
- For behavior tracing, prioritize referenced source files around high-risk strings:
  - formatted/date-time strings in `panels/system/datetime/*.c`
  - auth/error flows in `panels/system/users/*.c` and `panels/wwan/*.c`
  - search terms in `gnome-*-panel.desktop.in` files.
