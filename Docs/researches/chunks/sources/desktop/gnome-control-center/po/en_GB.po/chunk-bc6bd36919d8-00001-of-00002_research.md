## CHUNK: `sources/desktop/gnome-control-center/po/en_GB.po` (bytes 0–262144)

### Purpose
This chunk is the British English gettext catalog for GNOME Control Center UI text. It maps source `msgid` strings to `msgstr` for `en_GB`, including spelling/style localization (for example `color`→`colour`, `airplane`→`aeroplane`, `trash`→`wastebasket`) while keeping functional UI semantics unchanged.

### Important symbols and configuration
- Header metadata defines catalog identity and workflow:
  - `Project-Id-Version: gnome-control-center`
  - `POT-Creation-Date: 2026-03-04`
  - `PO-Revision-Date: 2026-03-08`
  - `Language: en_GB`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- `#:` source references connect each string to concrete UI/code files (`.blp`, `.ui`, `.c`, `.desktop.in`, policy files).
- `msgctxt` disambiguates identical words by UI meaning (`"Search"` verb, printer status, rotation labels, etc.).
- `msgid_plural`/`msgstr[0|1]` handle counts (`%u permission(s)`, `%d network(s) deleted`).
- Many entries include:
  - `c-format` placeholders (`%s`, `%d`, `%u`, `%1$s`) that must remain structurally compatible.
  - Mnemonic markers (`_`) for keyboard accelerators.
  - Inline markup/entities (`<b>`, `<i>`, `<a href>`, `&amp;`) that must stay syntactically valid.

### Dependencies and integration role
- Depends on GNU gettext/intltool localization pipeline.
- Integrated across nearly all control-center panels (Apps, Network, Privacy, Power, Users, Printers, Sound, System, etc.), meaning this file is a cross-cutting UX surface.
- Works with GTK/libadwaita UI definitions (`.blp`, `.ui`) and C code paths where status/error text is emitted.

### Risks
- Placeholder or format-token drift can cause runtime format errors or broken messages.
- Mnemonic collisions/omissions (`_`) can reduce keyboard accessibility.
- Markup breakage in translated strings can render malformed UI labels.
- Terminology consistency risk across panels (especially privacy/security and network states).
- Since this is a partial chunk, later-file constraints or duplicate-resolution behavior may not be visible here.

### Study notes
- Treat this as a behavioral contract for user-facing text, not “just copy”: each string may be tied to logic, accessibility, or security messaging.
- For review/audit, prioritize:
  - `c-format` correctness,
  - plural/context correctness,
  - markup/escape integrity,
  - consistency of en_GB terminology across related settings panels.

