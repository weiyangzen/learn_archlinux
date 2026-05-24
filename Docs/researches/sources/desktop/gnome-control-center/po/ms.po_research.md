# Research: sources/desktop/gnome-control-center/po/ms.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/ms.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/ms.po/chunk-43d15bd983e8-00001-of-00002_research.md` |
| 2 | 262144-310087 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/ms.po/chunk-43d15bd983e8-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-43d15bd983e8-00001-of-00002`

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

### Chunk 2: `chunk-43d15bd983e8-00002-of-00002`

## `sources/desktop/gnome-control-center/po/ms.po` (chunk `...00002-of-00002`)

**Purpose**
- Malay (`ms`) gettext catalog content for GNOME Control Center UI strings.
- This chunk is dominated by **obsolete/deprecated entries** (`#~`) and some `#, fuzzy` markers, indicating historical translations kept for reference/merge history.

**Important symbols / configuration**
- `msgid` / `msgstr`: source string to Malay translation mapping.
- `#~`: obsolete entry (normally not used in generated runtime `.mo` catalogs).
- `#, fuzzy`: translation marked uncertain/outdated by gettext tooling.
- Plurals: `msgid_plural` with `msgstr[0]`, `msgstr[1]`.
- Placeholder-sensitive strings: `%s`, `%d`, `%u`, plus markup (`<b>`, `<span>`) and mnemonic underscores (`_File`, `_Edit`) that must remain structurally valid.

**Dependencies**
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and GNOME i18n build flow.
- Runtime consumers are GNOME Control Center modules/capplets (keyboard, mouse, themes, accessibility, proxy, screensaver, etc.) that look up exact `msgid`s.

**Integration role**
- Provides localized UI/error/help text across many legacy control-center domains.
- In this specific chunk, entries appear mostly archival; active runtime localization likely depends more on non-`#~` entries elsewhere in the file.

**Risks**
- Obsolete/fuzzy strings can hide untranslated or regressed text when upstream `msgid`s change.
- Placeholder/markup/mnemonic mismatches can cause runtime formatting bugs or broken shortcuts.
- Visible translation quality issues/typos in some strings suggest potential UX inconsistency if similar text remains active in non-obsolete sections.

**Study notes**
- Verify active (non-`#~`) entries in the other chunk(s) before drawing coverage conclusions.
- Run `msgfmt --check` and placeholder checks to catch structural errors.
- Compare against current upstream POT to decide what obsolete/fuzzy entries can be cleaned or refreshed.
