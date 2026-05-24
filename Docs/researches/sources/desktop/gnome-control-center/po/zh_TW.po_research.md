# Research: sources/desktop/gnome-control-center/po/zh_TW.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/zh_TW.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/zh_TW.po/chunk-7d9ac0596202-00001-of-00002_research.md` |
| 2 | 262144-418705 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/zh_TW.po/chunk-7d9ac0596202-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7d9ac0596202-00001-of-00002`

## File: [sources/desktop/gnome-control-center/po/zh_TW.po](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/po/zh_TW.po)

- **Chunk scope**: first half of the PO file (`chunk-...00001-of-00002`), ending mid-entry; analysis is partial by design.
- **Purpose**: Traditional Chinese (`zh_TW`) localization catalog for GNOME Control Center UI, covering many panels (Apps, Display, Network, Privacy, Users, Power, Printers, etc.).
- **Important symbols/config**:
  - PO header metadata: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, translator/team fields.
  - `Plural-Forms: nplurals=1; plural=0;` (Chinese plural handling).
  - Core gettext structures: `msgid`, `msgstr`, `msgid_plural`, `msgstr[0]`, `msgctxt`.
  - Formatting/behavior markers: `#, c-format`, mnemonic underscores (`_Cancel`), and markup entities (`&amp;`, `<a href=...>`).
  - Source mapping via `#:` to `.c`, `.blp`, `.ui`, `.desktop.in`, `.policy.in` enables traceability to originating code/UI files.
- **Dependencies**:
  - Gettext toolchain (POT extraction, PO merge, MO compilation).
  - GNOME Control Center source strings and UI templates (`.blp`, `.ui`, C source).
  - Runtime desktop/i18n loading for `zh_TW` locale.
- **Integration role**:
  - Central locale layer for user-facing text across nearly all settings modules.
  - Preserves UI semantics (accelerators, placeholders, security wording, policy prompts).
  - Includes translated search keywords in `.desktop` entries, affecting Settings discoverability.
- **Risks / quality hotspots**:
  - **Placeholder safety**: `%s/%d/%u`, positional formats (`%1$s`) must stay exact.
  - **Mnemonic conflicts**: underscore accelerators can collide within dialogs/panels.
  - **Terminology consistency** across large surface (e.g., permissions/security/network terms).
  - **Search keyword integrity**: semicolon-delimited keyword lists must retain format constraints.
  - **Markup safety**: embedded links/tags must remain valid and unbroken.
  - **Potential translation anomalies** visible in this chunk (worth QA pass), e.g. nuanced hardware terms and mixed wording style.
- **Study notes**:
  - This file gives a high-value map of Control Center feature coverage and UX flows without reading all source modules.
  - Comments from translators reveal localization policy decisions (Taiwan usage preferences, capitalization handling).
  - For follow-up, compare this chunk against the second chunk for completeness checks (unfinished trailing entry indicates boundary split).

### Chunk 2: `chunk-7d9ac0596202-00002-of-00002`

## CHUNK Notes — [sources/desktop/gnome-control-center/po/zh_TW.po](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/po/zh_TW.po)

### Purpose
Traditional Chinese (`zh_TW`) gettext catalog for GNOME Control Center UI.  
This chunk is the latter half, covering strings for `universal-access`, `wacom`, `wellbeing`, `wwan`, shell/app metadata, and `subprojects/gvc`, plus a large obsolete (`#~`) history block.

### Important Symbols / Configuration
- Core PO units: `msgid`, `msgstr`, `msgctxt`, plural pairs (`msgid_plural` + `msgstr[0]`), source refs (`#:`), translator comments.
- Context-sensitive keys are used heavily (e.g., `"cursor size"`, `"Sound panel name"`, `"Network mode"`), so translation meaning depends on `msgctxt`.
- Search keyword entries in `.desktop.in` explicitly require semicolon-preserved token format.
- Obsolete and fuzzy history present as `#~` and `#, fuzzy` entries (not active at runtime unless revived/merged).

### Dependencies
- Runtime i18n stack: gettext/libintl loading compiled `zh_TW.mo` from this PO.
- Tight coupling to source UI definitions in:
  - `.blp` blueprint files (labels, toggles, dialog text),
  - `.c` files (formatted/runtime strings),
  - `.desktop.in` and `.metainfo` search/app metadata,
  - `.gschema.xml` setting descriptions.

### Integration Role
- Provides localized UI text across multiple panels; one catalog spans many subsystems.
- Ensures accessibility/shell/network/device flows are understandable in zh_TW.
- Must preserve formatting/placeholder semantics for C-format and pluralized strings.

### Risks Observed in This Chunk
- Placeholder/order risk in formatted strings (`%s`, `%u`, `%1$u`, `%3$s`) if changed incorrectly.
- Search term token risk: semicolon list format must remain exact.
- Potential translation correctness issues visible in chunk, e.g.:
  - `msgid "2G, 4G, 5G"` mapped to `2G、3G、5G` (likely wrong `3G` insertion).
  - `msgid "4G, 5G (Preferred)"` mapped to `3G、5G（偏好）` (likely wrong leading generation).
- Chunk starts mid-content with a garbled leading character, indicating this is a split view and not safe for standalone edits without full-file context.
- Large obsolete block can cause confusion during maintenance if mistakenly reactivated.

### Study Notes
- Validate WWAN network-mode translations systematically against `msgid` to catch generation mismatches.
- When editing, prioritize:
  1. format-placeholder integrity,
  2. `msgctxt` correctness,
  3. `.desktop` search token structure.
- Treat `#~` block as historical reference only unless intentionally reintroducing strings.
