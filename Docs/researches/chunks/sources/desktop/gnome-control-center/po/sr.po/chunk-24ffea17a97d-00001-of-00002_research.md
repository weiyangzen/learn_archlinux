## CHUNK Notes — `sources/desktop/gnome-control-center/po/sr.po` (bytes `0-262144`, part 1/2)

**Purpose**
- Serbian (`sr`) gettext catalog for GNOME Control Center UI text.
- Maps English `msgid` strings to Serbian `msgstr` for panels/dialogs across Settings.

**Important Symbols / Configuration**
- PO header metadata is present and current to 2026:
  - `POT-Creation-Date: 2026-03-13`
  - `PO-Revision-Date: 2026-03-16`
  - `Language: sr`
  - `Plural-Forms: nplurals=4; ...`
- Uses critical gettext constructs:
  - `msgctxt` for disambiguation (e.g., security, rotation, profile quality).
  - `msgid_plural` + `msgstr[0..3]` matching Serbian 4-form plural logic.
  - `#, c-format` entries with `%s/%d/%u` placeholders.
- UI-specific conventions:
  - Mnemonics via `_` in labels (`_Cancel`, `_Add`, etc.).
  - Inline markup in translatable strings (`<a>`, `<b>`), and escaped entities (`&amp;`).
  - Search keyword lists that must keep semicolon separators.

**Dependencies**
- Consumed by gettext/libintl tooling during build/install of `gnome-control-center`.
- Bound to source references in `.c`, `.blp`, `.ui`, `.desktop.in`, `.xml.in` files.
- Runtime dependency is GNOME Settings UI loading compiled MO translations for locale `sr`.

**Integration Role**
- Central localization layer for many modules in this chunk: Apps, Appearance, Bluetooth, Color, Display, Keyboard, Network/Wi‑Fi/VPN/WireGuard, Notifications, Online Accounts, Power, Printers, Privacy/Security, Search, Sharing, Sound, System/About.
- Ensures user-facing consistency for status text, warnings, permission labels, and action verbs in all these panels.

**Risks / Fragile Areas**
- Placeholder/format mismatch risk in `c-format` strings can cause runtime formatting errors.
- Mnemonic collisions (`_`) can reduce keyboard accessibility if duplicates occur in same dialog.
- Plural-form mistakes are high-impact in Serbian due to 4 plural categories.
- Markup strings (`<a>`, `<b>`) must preserve tags exactly or UI rendering breaks.
- Keyword strings in `.desktop` entries must keep delimiter format; malformed lists hurt search discoverability.
- This is only chunk 1/2 and ends mid-entry, so file-level completeness cannot be validated yet.

**Study Notes (for next pass / chunk 2)**
- Validate full-file consistency of `%` placeholders, plural indexes, and `msgctxt` coverage.
- Check for untranslated/fallback English leftovers and terminology drift across panels.
- Run `msgfmt --check` on final full PO to catch format/plural/markup issues.
- After chunk 2, review cross-panel consistency for security/privacy wording and technical terms.
