# Research: sources/desktop/gnome-control-center/po/oc.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/oc.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/oc.po/chunk-9770177df4f2-00001-of-00002_research.md` |
| 2 | 262144-443364 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/oc.po/chunk-9770177df4f2-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-9770177df4f2-00001-of-00002`

## `sources/desktop/gnome-control-center/po/oc.po` (chunk `00001/00002`)
**Purpose**
- Occitan (`oc`) localization catalog for GNOME Control Center UI strings.
- Maps English source strings (`msgid`) to Occitan translations (`msgstr`) across many panels (Apps, Network, Privacy, Power, Printers, etc.).

**Important symbols/configuration**
- PO header metadata defines project/revision/tooling:
  - `Project-Id-Version: gnome-control-center HEAD`
  - `POT-Creation-Date: 2026-02-10`
  - `PO-Revision-Date: 2026-02-10`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
  - `X-DamnedLies-Scope: partial` (likely not full catalog coverage)
- Core PO constructs present:
  - `msgid` / `msgstr`
  - `msgid_plural` + indexed `msgstr[0/1]`
  - `msgctxt` for disambiguation
  - source refs (`#:`) back to `.blp`, `.ui`, `.c`, `.xml.in`, `.desktop.in`.
- UI-sensitive syntax preserved in many entries:
  - mnemonics via leading `_`
  - format placeholders (`%s`, `%d`, `%u`, `%1$s`)
  - XML/markup (`<b>`, `<a href=...>`).

**Dependencies**
- GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and GNOME i18n pipeline.
- Bound to source strings extracted from GNOME Control Center code/UI definitions.
- Consumed at runtime through compiled MO catalogs for the `gnome-control-center` gettext domain.

**Integration role**
- Provides user-facing text for Settings panels and dialogs.
- Affects discoverability and UX quality (labels, warnings, toggles, search keywords in `.desktop` entries).
- Critical for safe actions (delete/reset/forget/app permission prompts) because wording drives user decisions.

**Risks observed in this chunk**
- **Semantic mistranslations that can invert meaning**, e.g. wording around failures/listing apps appears incorrect in places.
- **Domain mismatch** in at least one permission description (screenshot text translated like camera capture).
- **Terminology inconsistency** (e.g., key names like Super/Ctrl, mixed lexicon across similar strings).
- **Potential l10n hygiene issues**:
  - occasional typo/grammar artifacts,
  - one visible French fragment in an Occitan string,
  - mnemonic (`_`) collisions likely in a catalog this size.
- Any placeholder/markup mistake would be high impact; this chunk appears mostly structurally valid, but full-file validation is still required.

**Study notes**
- This is a **partial file view** (chunk ends mid-entry), so completeness cannot be assessed yet.
- Next checks to run on full file:
  - `msgfmt --check --check-format oc.po`
  - accelerator collision review for critical dialogs
  - targeted QA on high-risk domains: permissions, security, destructive actions, networking.

### Chunk 2: `chunk-9770177df4f2-00002-of-00002`

## Chunk Notes: `sources/desktop/gnome-control-center/po/oc.po` (chunk `00002-of-00002`)

### Purpose
This chunk is the latter half of the Occitan (`oc`) gettext catalog for GNOME Control Center. It localizes UI strings for multiple panels, including:
- Users
- Universal Access
- Wacom
- Wellbeing
- WWAN (mobile network)
- Shell/app metadata
- GVC sound strings

It also includes many obsolete historical entries (`#~ ...`).

### Important symbols/configuration
- `msgid` / `msgstr`: source string to localized string mapping.
- `msgctxt`: disambiguation context (for identical English strings used differently).
- `msgid_plural` + `msgstr[0]`, `msgstr[1]`: plural handling.
- `#, c-format`: format-placeholder-sensitive translations (`%s`, `%u`, `%d`, etc.).
- `#:` source references (e.g., `.blp`, `.c`, `.desktop.in`, `.gschema.xml`).
- Access key markers (`_`) and ellipsis (`…`) are preserved in many entries.
- Translator comments require constraints (notably search-term lists: semicolon-separated, ending with `;`).
- Obsolete entries are prefixed with `#~`; some are `#, fuzzy`.

### Dependencies and integration role
- Consumed by GNU gettext tooling (`msgfmt`, runtime locale lookup).
- Tightly coupled to referenced source strings in GNOME Control Center modules.
- Integrates with UI files (`.blp`), C code, desktop metadata, and GSettings schema descriptions.
- Affects runtime UI text, search keywords, accessibility text, and error/status messaging.

### Risks
- Placeholder mismatch in `c-format` strings can cause runtime formatting errors.
- Mnemonic (`_`) conflicts can degrade keyboard accessibility.
- Search keyword formatting mistakes (semicolon rules) can break panel discoverability.
- Inconsistent terminology across panels (e.g., network/security terms) harms UX consistency.
- Obsolete/fuzzy segments may confuse maintainers if mistaken for active strings.

### Study notes
- Treat `#~` entries as historical context, not active translations.
- Prioritize checks for `c-format`, plural forms, and mnemonic uniqueness.
- High-value review targets in this chunk: SIM/PUK flows, password/security prompts, accessibility descriptions, and desktop search terms.
