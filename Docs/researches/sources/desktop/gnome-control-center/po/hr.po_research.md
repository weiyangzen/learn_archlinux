# Research: sources/desktop/gnome-control-center/po/hr.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/hr.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/hr.po/chunk-284675c8d6c0-00001-of-00002_research.md` |
| 2 | 262144-341659 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/hr.po/chunk-284675c8d6c0-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-284675c8d6c0-00001-of-00002`

## `sources/desktop/gnome-control-center/po/hr.po` (chunk 1 of 2)

### Purpose
This file is the Croatian (`Language: hr`) gettext catalog for GNOME Control Center.  
It maps English UI/source strings (`msgid`) to Croatian translations (`msgstr`) used across many settings panels (Applications, Network, Power, Printers, Accessibility, etc.).

### Important symbols and configuration
- PO header metadata defines localization behavior and provenance:
  - `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`
  - `Language: hr`, `charset=UTF-8`
  - `Plural-Forms: nplurals=3; ...` (critical for Slavic plural handling)
- Standard gettext constructs present:
  - `msgid` / `msgstr`
  - plural entries: `msgid_plural` with `msgstr[0..2]`
  - context-qualified entries via `msgctxt` to disambiguate same English text in different UI contexts
  - source references (`#:`) back to C/UI/XML files for traceability
- Accelerator/markup-bearing strings are present (`_Cancel`, `<b>...</b>`, links), which require careful preservation in translation.

### Dependencies and integration role
- Consumed by gettext at build/runtime; GNOME Control Center panels resolve strings through this catalog.
- Tightly coupled to source templates (`.pot`) and many UI definitions (`.ui`, `.desktop.in.in`, C sources).
- Integration impact is broad: one catalog feeds user-facing text across privacy, networking, firmware security, input, display, sharing, etc.

### Risks observed in this chunk
- High regression risk from translation quality issues:
  - Typo/inconsistency examples: “Croatiann” in header comment, spelling/grammar irregularities in multiple strings.
  - Some semantic mistranslations appear likely (e.g., phrases that invert meaning or read awkwardly in security/policy text).
- Functional i18n risks:
  - Mnemonic collisions (`_` accelerators) can break shortcut uniqueness.
  - Markup/placeholder integrity (`%s`, `%d`, HTML tags) must remain exact; any mismatch can cause runtime formatting errors.
  - Plural correctness must match `nplurals=3`; wrong form mapping degrades UI correctness.

### Study notes
- Treat this as data, not logic: review with i18n QA tooling (`msgfmt --check`, placeholder consistency checks, accelerator collision scan).
- Prioritize sensitive domains for manual review: security/firmware, network auth, account management, and destructive actions.
- Since this is chunk 1/2, final assessment should wait for full-file pass to catch duplicated/contradictory translations across remaining entries.

### Chunk 2: `chunk-284675c8d6c0-00002-of-00002`

## `sources/desktop/gnome-control-center/po/hr.po` (CHUNK `00002-of-00002`)

### Purpose
This chunk is the Croatian (`hr`) gettext catalog for GNOME Control Center UI text, covering major panels in this slice:
- `user-accounts` (account lifecycle, password hints/errors, enterprise/domain join)
- `wacom` (tablet/stylus mapping and calibration)
- `wwan` (mobile network/SIM/PIN/PUK/network modes/errors)
- `shell` (app metadata, CLI/help strings, schema descriptions)
- `subprojects/gvc` (audio input/output count strings)

It also includes many obsolete translations (`#~`) retained for history.

### Important Symbols / Configuration
- `msgid` / `msgstr`: source-to-translation pairs.
- `msgctxt`: disambiguation for same English word in different contexts (for example `"Password mode"`, `"display setting"`).
- `msgid_plural` + `msgstr[0..2]`: Croatian plural forms are actively used (notably SIM try counts and audio counts).
- `#, c-format`: format placeholders must be preserved exactly (`%s`, `%u`, `%1$u`).
- Keyboard accelerator markers (`_`) and ellipsis (`…`) are present and must remain consistent.
- Desktop search-term entries explicitly require semicolon-separated format and trailing semicolon.

### Dependencies
- GNU gettext/i18n toolchain (`.po` semantics).
- Runtime callers referenced by source locations (for example `panels/wwan/*.c`, `panels/user-accounts/*.c`, `shell/*.c`).
- GNOME panel `.ui`, `.desktop.in.in`, policy, and schema files that load these strings.

### Integration Role
This file is the localization layer binding GNOME Control Center code/UI resources to Croatian text.  
In this chunk, it directly affects:
- high-impact security/account flows (password policy feedback, auth failures, user deletion)
- telecom operational flows (SIM unlock, roaming, network mode selection)
- device configuration UX (Wacom mapping/calibration)
- shell discoverability and metadata (panel names, app descriptions, search terms)

### Risks / Quality Flags
- Placeholder/format risk: many `%` substitutions and pluralized forms; any mismatch can break runtime rendering.
- Semantic drift risk in security text: several password hints/errors are nuanced and easy to mistranslate.
- Potential translation anomalies visible in chunk that warrant QA review:
- `"None"` rendered as `"Nepoznata"` in at least one context (could alter meaning from “none” to “unknown”).
- `"APN"` rendered as `"NPT"` (possible acronym inconsistency).
- Some phrasing appears grammatically awkward or semantically shifted (for example lowercase/uppercase guidance text).
- Obsolete block (`#~`) is large; if tooling/scripts parse without filtering obsolete entries, stale strings may contaminate analyses.

### Study Notes
- When auditing this file, prioritize:
- `c-format` entries
- pluralized entries
- account/security and SIM unlock messages
- accelerator-marked labels (`_X`) and search-term token lists.
- Treat `#~` entries as historical only unless explicitly validating translation churn.
