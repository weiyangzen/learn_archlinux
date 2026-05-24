## CHUNK Notes — `sources/desktop/gnome-control-center/po/el.po` (0–262144)

**Purpose**
- Greek (`el`) localization catalog for GNOME Control Center, mapping English `msgid` UI/system strings to Greek `msgstr`.
- Covers many panels in this chunk (Apps, Appearance, Bluetooth, Color, Display, Keyboard, Network, Notifications, Online Accounts, Power, Printers, Privacy, Search, Sharing).

**Important symbols/configuration**
- PO header metadata drives translation behavior:
  - `Project-Id-Version: el`
  - `POT-Creation-Date: 2026-02-10`
  - `PO-Revision-Date: 2025-09-12`
  - `Language: el`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `Content-Type: UTF-8`
- Uses gettext constructs that must stay structurally correct:
  - `msgctxt` (context disambiguation)
  - `msgid_plural` + indexed `msgstr[0/1]`
  - `#, c-format` placeholders (`%s`, `%d`, `%u`, `%1$s`)
  - UI mnemonic markers (`_`) and inline markup (`<b>`, `<a href=...>`, entities like `&amp;`).
- Source references (`#:`) point to `.c`, `.blp`, `.ui`, `.desktop.in`, `.xml.in` locations.

**Dependencies**
- GNU gettext toolchain (`po` -> compiled `mo`), GNOME i18n workflow, and source extraction from GNOME Control Center code/UI definitions.
- Runtime dependency on callers in GNOME Control Center modules that request translated strings via gettext.

**Integration role**
- Central language resource for Greek UI text across control-center panels.
- Couples directly to source string IDs and contexts; any upstream string change in code/UI templates affects this file’s coverage/completeness.

**Risks**
- Placeholder/markup mismatch can cause runtime formatting issues or broken UI text.
- Mnemonic collisions (`_`) can reduce keyboard accessibility.
- Stale catalog risk: `POT` date is newer than `PO` revision date, suggesting possible untranslated drift.
- Search keyword entries in `.desktop` strings must preserve semicolon rules and often keep English terms too.
- Partial chunk ends mid-entry (sharing/media section), so this view is incomplete.

**Study notes**
- High-value audit targets:
  - `c-format` parity (placeholder count/order/type).
  - Plural correctness for Greek.
  - Mnemonic uniqueness in each dialog/page.
  - Markup/entity safety.
- Notable possible issue in this chunk: `"%u type"` singular translation appears as English (`"%u type"`) while plural is Greek; likely untranslated singular.
