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
