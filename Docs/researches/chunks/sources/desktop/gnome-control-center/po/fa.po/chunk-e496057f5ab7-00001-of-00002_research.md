### CHUNK: `sources/desktop/gnome-control-center/po/fa.po` (bytes `0-262144` of `00002`)
**Purpose**
- Persian (`fa`) gettext catalog for GNOME Control Center UI.
- Maps English source strings (`msgid`) to localized strings (`msgstr`) across many settings panels (Apps, Display, Network, Privacy, Power, Printers, etc.).

**Important symbols/configuration**
- PO header defines locale behavior and metadata:
  - `Language: fa`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
  - `POT-Creation-Date: 2026-02-10`
  - `PO-Revision-Date: 2026-02-17`
- Uses gettext features heavily:
  - `msgctxt` for disambiguation (same English word, different meaning)
  - `msgid_plural` + indexed `msgstr[0/1]`
  - `#, c-format` entries with positional/typed placeholders (`%s`, `%d`, `%1$s`, etc.)
- Source references (`#:`) point to `.blp`, `.ui`, `.c`, `.desktop.in`, `.xml.in` files, showing exact integration points.
- Desktop keyword entries preserve semicolon-separated search tokens (translator note warns not to localize delimiters).

**Dependencies**
- Runtime: GNOME Control Center i18n domain loading via gettext.
- Build/validation: PO tooling (`msgfmt`/gettext checks), plus GNOME UI/resource build consuming referenced strings.

**Integration role**
- Central localization layer for virtually all visible Settings labels, dialog text, warnings, permission descriptions, and search keywords in Persian.
- Affects both UI rendering and discoverability (search terms in `.desktop` metadata).

**Risks**
- Format-string mismatch risk in `c-format` messages (placeholder count/order/type must match source exactly).
- Mnemonic/accelerator risk with `_` markers (collisions or missing mnemonics can hurt keyboard UX).
- Markup-sensitive strings (`<a href=...>`, `<b>...</b>`, entities like `&amp;`) can break UI if altered incorrectly.
- Plural/number formatting consistency is critical; incorrect plural indexing or specifier changes can produce runtime i18n issues.
- Header anomaly to verify: `Project-Id-Version: amberol` appears inconsistent with GNOME Control Center context (may be harmless metadata drift but worth checking).

**Study notes**
- This chunk is a partial file view; it ends mid-string in the Remote Desktop section.
- For auditing/fixes, prioritize:
  - `msgfmt --check-format` style validation
  - mnemonic conflict review in frequently used panels
  - placeholder/markup parity review on `c-format` and linked-text entries.
