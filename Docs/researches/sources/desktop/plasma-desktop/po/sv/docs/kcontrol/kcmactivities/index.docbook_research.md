# Research: sources/desktop/plasma-desktop/po/sv/docs/kcontrol/kcmactivities/index.docbook

Source group: `group-012310-ebe5011e808c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/sv/docs/kcontrol/kcmactivities/index.docbook`

**Purpose**
- Swedish DocBook help page for KDE Plasma System Settings module `kcmactivities` (“Aktiviteter”).
- Documents user-facing behavior for creating, configuring, switching, and privacy controls of Plasma Activities.

**Important symbols / configuration**
- Doc type and localization setup:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`
  - Entity toggles: `% addindex "IGNORE"`, `% Swedish "INCLUDE"`.
  - Root metadata: `<article id="kcmactivities" lang="&language;">`.
- Version metadata:
  - `<date>2021-04-12</date>`
  - `<releaseinfo>Plasma 5.20</releaseinfo>`
- Key section IDs used for anchors/navigation:
  - `activities`, `activities-intro`, `activities-main`, `activities-switching`, `activities-privacy`.
- UI strings/features described:
  - Activity properties: icon, name, description, privacy tracking toggle, per-activity switching shortcut.
  - Switching tab option to remember current virtual desktop per activity (requires restart).
  - Privacy tab retention window and history clearing actions (last hour, two hours, day, all).
  - Per-application history policy and blacklist behavior.
- Referenced assets/links:
  - Images: `configure.png`, `edit-delete.png`.
  - Internal help URL: `help:/fundamentals/shortcuts.html`.

**Dependencies**
- KDE DocBook toolchain and KDE DTD variant (`kdedbx45.dtd`).
- Runtime entity resolution for placeholders like `&plasma;`, `&kde;`, `&language;`.
- Presence of referenced PNG assets in the same doc set.
- KDE help system handling of `help:/...` links.

**Integration role**
- Locale-specific documentation under `po/sv/...`, integrated into KDE/Plasma help packaging for Swedish users.
- Complements the `kcmactivities` UI by explaining tab semantics and privacy/switching behaviors.
- Anchor IDs likely used by help navigation and cross-links in generated documentation.

**Risks**
- Potential drift against newer Plasma behavior because page is tagged `Plasma 5.20` (older baseline).
- Translated UI labels may desync from current UI strings, causing discoverability issues.
- `help:/fundamentals/shortcuts.html` and image references can break if packaging paths/assets change.
- “Requires restart” note may become inaccurate if backend behavior changed in later Plasma versions.

**Study notes**
- This file is content/translation, not executable logic; changes mostly affect docs UX, not runtime behavior.
- For consistency checks, compare section IDs and structure with source-language `kcmactivities` docbook.
- High-value validation targets: label accuracy, version applicability, and referenced assets/link resolution.

