# Research: sources/desktop/gnome-control-center/po/vi.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/vi.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/vi.po/chunk-4e45e45e0aad-00001-of-00002_research.md` |
| 2 | 262144-425510 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/vi.po/chunk-4e45e45e0aad-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4e45e45e0aad-00001-of-00002`

## `sources/desktop/gnome-control-center/po/vi.po` (CHUNK 1/2)  

### Purpose
Vietnamese gettext catalog for GNOME Control Center.  
This chunk contains metadata plus a large portion of UI strings across many panels (Apps, Display, Network, Privacy, Power, Printers, System, etc.).

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: gnome-control-center main`
  - `POT-Creation-Date: 2025-03-21`
  - `PO-Revision-Date: 2025-03-31`
  - `Language: vi`
  - `Plural-Forms: nplurals=1; plural=0;` (Vietnamese uses one plural form)
- Core gettext constructs used throughout:
  - `msgid` / `msgstr`
  - `msgctxt` for disambiguation (e.g., Wi-Fi security, calibration quality)
  - `msgid_plural` + `msgstr[0]` for pluralized source strings
  - Source references (`#:`) tie each string to `.c`, `.ui`, `.desktop.in`, `.xml.in`

### Dependencies
- GNU gettext toolchain (`msgfmt`, `xgettext`, PO merge/update flow).
- GNOME i18n runtime (GTK/libadwaita/GNOME Shell components loading compiled `.mo` files).
- Tight coupling to upstream source text and format placeholders in C/UI files (`%s`, `%d`, `%u`, `%.2lf`, markup like `<b>…</b>`, mnemonics `_`).

### Integration role
- Provides all Vietnamese UI text for Settings panels and dialogs.
- Includes user-facing labels, errors, status messages, and desktop search keywords.
- Affects accessibility and discoverability (mnemonics, search terms, technical warning clarity).

### Risks observed in this chunk
- **Placeholder-format mismatches can break runtime formatting**  
  Example: `Variable (up to %.2lf Hz)` translated as `...%d–%.2lf Hz` (extra `%d`).
- **Possible semantic inversion / drift**  
  Example: `Can change settings` appears translated as “Không thể thay đổi các cài đặt”.
- **Typos / linguistic quality issues**  
  Examples include likely misspellings like `Bàm phím`, `Ngẫn nhiên`, `Nằm gang`.
- **Search keyword delimiter quality**  
  `.desktop` keyword lists rely on strict semicolon tokenization; malformed token boundaries reduce Settings search recall.
- **Mnemonic conflicts**  
  Heavy use of `_` accelerators across many dialogs can cause duplicate or awkward shortcuts in Vietnamese UI.

### Study notes
- Validate with:
  - `msgfmt --check --check-format vi.po`
  - accelerator/mnemonic conflict checks
  - targeted QA for `%` format strings and HTML/markup preservation.
- Prioritize review of high-risk domains in this chunk:
  - Network/WireGuard strings (many technical placeholders)
  - Display refresh-rate strings
  - Permission/security messaging where mistranslation changes meaning.

### Chunk 2: `chunk-4e45e45e0aad-00002-of-00002`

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
