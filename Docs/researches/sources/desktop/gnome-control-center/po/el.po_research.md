# Research: sources/desktop/gnome-control-center/po/el.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/el.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/el.po/chunk-879eeb7e6ef4-00001-of-00002_research.md` |
| 2 | 262144-515367 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/el.po/chunk-879eeb7e6ef4-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-879eeb7e6ef4-00001-of-00002`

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

### Chunk 2: `chunk-879eeb7e6ef4-00002-of-00002`

## CHUNK Notes — [sources/desktop/gnome-control-center/po/el.po](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/po/el.po)

### Purpose
- This chunk is a Greek (`el`) gettext catalog segment for GNOME Control Center UI text.
- It localizes labels, descriptions, dialogs, error messages, policy prompts, search keywords, and accessibility text across many panels.

### Important symbols/configuration observed
- Standard gettext units: `msgid`/`msgstr`.
- Context-disambiguated entries via `msgctxt` (for state words like “Off”, “Unknown”, etc.).
- Format-sensitive entries use `#, c-format` and placeholders (`%s`, `%d`, `%u`, `%ld`) including positional forms (`%1$u`).
- Pluralization is present via `msgid_plural` + `msgstr[0]/msgstr[1]`.
- Source mapping comments (`#:`) tie strings to specific UI files (`.blp`, `.c`, `.desktop.in`, `.policy.in`, `.gschema.xml`).
- Obsolete legacy translations are retained as `#~` entries at the end of the chunk.
- Translator notes enforce search-term semicolon rules in `.desktop.in` strings.

### Dependencies and coupling
- Coupled to gettext/msgfmt toolchain correctness (placeholders, plurals, context keys).
- Coupled to GNOME Settings panel modules referenced in comments: sharing, sound, about/system, datetime, region, remote desktop, secure shell, users, universal-access, wacom, wellbeing, wwan, shell.
- Coupled to policy/auth flows (`org.gnome.controlcenter.*.policy*`) and schema-facing UI text.

### Integration role
- This file provides runtime localization for GNOME Settings UI and discoverability metadata (search keywords in desktop files).
- It bridges backend/system behaviors (SIM unlock, fingerprint enrollment, domain join, remote login) to user-facing Greek messaging.
- It also preserves backward translation history via obsolete entries, useful for migration/regression review.

### Risks in this chunk
- Placeholder integrity risk: many formatted strings require exact placeholder parity and ordering.
- Terminology consistency risk across security/account terms (e.g., password wording varies between “κωδικός πρόσβασης” and “συνθηματικό”).
- Accelerator collision risk from mnemonic markers (`_`) in dense dialogs.
- Search metadata quality risk: mixed Greek+English keyword lists are intentional, but malformed tokens can reduce search quality.
- Visible QA anomalies exist (example typo forms like `συνθηματικόο`; some wording/orthography inconsistencies), indicating potential need for proofreading pass.
- Obsolete (`#~`) volume is high; can confuse maintainers if not clearly separated from active entries.

### Study notes
- For auditing, prioritize:
  1. `c-format`/plural validation with `msgfmt --check`.
  2. Mnemonic conflict checks per dialog.
  3. Terminology normalization glossary for password/auth/security terms.
  4. Review of `.desktop.in` search terms and semicolon formatting.
  5. Separate active vs obsolete translation review to avoid editing dead entries.
