## `sources/desktop/gnome-control-center/po/pa.po` (chunk `00001/00003`)

### Purpose
Punjabi (`pa`) gettext catalog for GNOME Control Center UI text. This chunk covers a large cross-panel surface (Apps, Appearance, Bluetooth, Color, Display, Keyboard, Mouse, Network, Notifications, Online Accounts, Power, Printers, Privacy, Search, Sharing, etc.).

### Important symbols/configuration
- PO header metadata:
  - `Language: pa`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `POT-Creation-Date: 2025-03-13`
  - `PO-Revision-Date: 2025-03-14`
- Core gettext structures in heavy use:
  - `msgid` / `msgstr`
  - `msgid_plural` + `msgstr[0]`, `msgstr[1]`
  - `msgctxt` for disambiguation
  - `#, c-format` for runtime format strings
- Source mapping lines `#:` bind each message to C/UI/XML/desktop files.
- Translator comments include strict rules (notably search keywords needing semicolon-separated lists ending with `;`).

### Dependencies
- GNU gettext pipeline (`xgettext`/`msgfmt`/runtime lookup).
- GNOME Control Center modules consuming these keys from:
  - `.c` sources (runtime dialogs/messages)
  - `.ui` (GtkBuilder labels/buttons)
  - `.desktop.in` and `.xml.in` (panel metadata, shortcuts, search terms).
- Correct rendering depends on GTK mnemonic parsing (`_`) and Pango/markup handling.

### Integration role
This file is the Punjabi localization layer for Settings. It does not implement logic; it localizes strings emitted by many independent panels, so breakage here propagates broadly across system settings UX.

### Risks observed in this chunk
- Format-string safety risk: `%s/%d/%u/%1$s` must match exactly between `msgid` and `msgstr`.
- Markup integrity risk: tags like `<b>…</b>`, `<a href="…">…</a>`, and entities (`&amp;`) must remain valid.
- Mnemonic/accelerator risk: `_` placement changes keyboard shortcuts and can conflict.
- Plural correctness risk: Punjabi plural forms must align with `msgid_plural` usage.
- Search keyword quality risk: keyword lists in `.desktop` strings must preserve semicolon syntax.
- Chunk boundary risk: this partial view ends mid-entry (`"_F…"`), so completeness/parseability of trailing entries cannot be assessed from this chunk alone.

### Study notes
- Prioritize lint checks: `msgfmt --check --check-format` and PO QA for placeholders/markup.
- When reviewing future chunks, track consistency of key terminology (permissions, security, network) across panels.
- Treat translator comments as functional constraints, not just documentation.
