# Research: sources/desktop/plasma-desktop/po/id/docs/kcontrol/baloo/index.docbook

Source group: `group-012087-e06640b95610`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/id/docs/kcontrol/baloo/index.docbook`

**Purpose**
- Indonesian DocBook documentation page for KDE Plasma System Settings module “Pencarian File” (File Search).
- Explains user-facing Baloo indexing behavior and key toggles in File Search settings.

**Important symbols / configuration**
- DocBook identity/meta:
  - `<article id="baloo" ...>`, title `Pencarian File`
  - Date `28-07-2017`, release `Plasma 5.10`
  - Translator credit present (`Wantoyo`)
- Key UI labels documented:
  - `Jangan cari di lokasi ini` (exclude locations)
  - `Fungsikan Pencarian File` (enable/disable file search globally)
  - `Juga mengindeks konten file` (index file contents in addition to names)
- Behavioral defaults explicitly stated:
  - By default, only `$HOME` is indexed.
  - Removable media is not indexed by default.
- External reference:
  - `https://community.kde.org/Baloo/Configuration` for advanced setup (e.g., paths outside `$HOME`).

**Dependencies**
- Depends on KDE DocBook DTD/entity setup (`kdedbx45.dtd`, language entities).
- Content depends on KDE Plasma/Baloo feature semantics and System Settings UI labels.
- Links to KDE community wiki for extended configuration guidance.

**Integration role**
- Serves as localized help/documentation for KDE Control Module (`kcontrol`) File Search page.
- Bridges UI controls and expected indexing behavior for Indonesian-speaking users.
- Complements runtime UI by documenting defaults, scope, and optional deeper configuration.

**Risks / maintenance concerns**
- Potential drift risk: documented defaults/options may diverge from newer Plasma/Baloo behavior (doc is tagged Plasma 5.10, dated 2017).
- Translation quality/terminology consistency may affect user understanding of technical options.
- External wiki link may change or become stale.

**Study notes**
- This file is descriptive only (no executable logic), but important for understanding intended UX and default indexing policy.
- Useful anchor points for cross-checking:
  - Actual KCM option names in current UI vs translated labels here.
  - Current Baloo indexing defaults vs stated `$HOME` + removable media behavior.
- If researching behavior changes, compare this doc against newer English upstream docs and current KCM implementation.

