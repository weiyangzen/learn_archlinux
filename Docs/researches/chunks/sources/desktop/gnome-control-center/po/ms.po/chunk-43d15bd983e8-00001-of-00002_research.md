## `sources/desktop/gnome-control-center/po/ms.po` (chunk 1/2)

**Purpose**
- Malay (`ms`) localization catalog for GNOME Control Center (Settings).
- Maps English UI strings (`msgid`) to Malay translations (`msgstr`) across many panels (Applications, Network, Power, Users, etc.).

**Important symbols/configuration**
- PO header metadata is present and important:
  - `Project-Id-Version: gnome-control-center HEAD`
  - `POT-Creation-Date: 2020-01-16`
  - `PO-Revision-Date: 2020-01-26`
  - `Language: ms`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
- Core PO constructs used heavily:
  - Source references: `#:` (points to `panels/...` and `shell/...` files/lines)
  - Context-specific translations: `msgctxt`
  - Plurals: `msgid_plural` with `msgstr[0]` / `msgstr[1]`
  - Obsolete historical entries: `#~ ...`
  - Format-checked strings: `#, c-format`
- UI-sensitive content appears often:
  - Mnemonics with `_` (keyboard accelerators)
  - Markup-bearing strings (`<a href=...>`, `<b>...</b>`)
  - Format placeholders (`%s`, `%d`, `%u`, `%R`, `%:::z`)

**Dependencies and touchpoints**
- Depends on GNU gettext tooling and GNOME i18n pipeline.
- Touches strings from C, UI XML, desktop entries, policy files, schemas:
  - `panels/*`, `shell/*`, `subprojects/gvc/*`
- Runtime consumers are GNOME Settings panels and dialogs.

**Integration role**
- Provides end-user Malay text for virtually all GNOME Settings surfaces.
- Acts as the localization layer between upstream source strings and rendered UI labels/messages.

**Risks**
- Placeholder mismatch risk (`%s/%d` order or count errors can break runtime formatting).
- Markup/accelerator corruption risk (`<a>`, `<b>`, `_`) can break UI behavior.
- Translation consistency risk across repeated technical terms (e.g., “Privacy”, “Network”, “Hotspot”).
- Staleness risk: revision dates indicate older sync point; upstream strings may have diverged.
- This is only chunk 1/2; file completeness and final consistency checks require chunk 2.

**Study notes**
- Validate with gettext checks (`msgfmt --check`) and accelerator/markup review.
- Compare repeated terminology for consistency across panels.
- Review obsolete (`#~`) entries separately; they are historical and typically not active at runtime.
- When editing, preserve PO syntax, context, and placeholders exactly.
