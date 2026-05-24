## CHUNK Notes — `sources/desktop/gnome-control-center/po/th.po` (bytes 0–262144)

### Purpose
- Thai localization catalog (`gettext` PO) for GNOME Control Center UI.
- Maps English `msgid` strings to Thai `msgstr` across many panels (Apps, Background, Bluetooth, Color, Display, Keyboard, Network, Power, Printers, Privacy, etc.).

### Important symbols/configuration
- PO header metadata is present and current:
  - `POT-Creation-Date: 2026-04-13`
  - `PO-Revision-Date: 2026-04-16`
  - `Language: th`
  - `Plural-Forms: nplurals=1; plural=0;` (Thai uses single plural form in this catalog).
- Uses key gettext constructs:
  - `#, c-format` for format placeholders (`%s`, `%d`, `%u`, `%1$s`/`%2$s`).
  - `msgid_plural`/`msgstr[0]` plural entries.
  - `msgctxt` for context-disambiguated keys.
  - Mnemonics with `_` (accelerator markers).
  - UI markup in strings (`<a ...>`, `<b>`, HTML entities like `&amp;`).
- Source references point to `.c`, `.blp`, `.ui`, `.desktop.in`, `.xml.in` files, showing tight coupling to UI and runtime messages.

### Dependencies
- Depends on gettext toolchain and GNOME i18n extraction/merge flow (`xgettext`/`msgmerge`/runtime `libintl` behavior).
- Depends on source key stability in referenced GNOME Control Center modules.
- Depends on UI frameworks that interpret markup and mnemonics correctly (GTK/libadwaita dialogs/pages).

### Integration role
- Runtime text layer for Thai locale in GNOME Settings.
- Affects:
  - Panel names/search keywords in desktop entries.
  - Dialog actions, warnings, security/privacy text, device/network state labels.
  - Validation/error copy and permission descriptions.
- Critical for UX clarity and consistency in system settings.

### Risks observed in this chunk
- Multiple `#, fuzzy` entries indicate potentially outdated or low-confidence translations.
- Some untranslated/empty Thai outputs still appear (e.g., visible English entries in places).
- Terminology consistency risk across large domain surface (network/security/privacy/power terms).
- High breakage risk if placeholders/markup/mnemonics are altered incorrectly:
  - format specifier mismatches,
  - broken `<a>/<b>` tags,
  - duplicated or conflicting `_` accelerators in same dialog.
- Chunk ends mid-message, so completeness/consistency must be validated with later chunks.

### Study notes
- Prioritize QA passes for:
  - all `fuzzy` entries,
  - `c-format` strings,
  - plural/contexted entries,
  - accelerator conflicts per dialog.
- In later chunks, verify whether unfinished strings here are completed and whether terminology remains consistent across remaining panels.

