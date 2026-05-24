# Research: sources/desktop/plasma-desktop/po/ca/docs/kcontrol/kcmactivities/index.docbook

Source group: `group-011966-4a9ad03924d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/ca/docs/kcontrol/kcmactivities/index.docbook`

### Purpose
Catalan DocBook documentation for KDE Plasma’s Activities control module (`kcmactivities`). It explains what Activities are and how users configure them in System Settings, including activity metadata, privacy, deletion/creation, and switching behavior.

### Important symbols / configuration
- Doc identity and metadata:
  - `<article id="kcmactivities" lang="&language;">`
  - `<date>12 d'abril de 2021</date>`
  - `<releaseinfo>Plasma 5.20</releaseinfo>`
- Localization setup:
  - Entity toggle for Catalan (`<!ENTITY % Catalan "INCLUDE">`)
  - Uses translator entity `&traductor.Antoni.Bella;`
- Main documented UI sections:
  - `activities-main` (`<guilabel>Activitats</guilabel>`)
  - `activities-switching` (`<guilabel>Canvi</guilabel>`)
- User-facing options documented:
  - Icon, Name, Description, Privacy toggle (`No segueixis l'ús d'aquesta activitat`)
  - Shortcut assignment/removal
  - “Create new...” and delete actions
  - “Remember current virtual desktop per activity” (requires restart)

### Dependencies
- KDE DocBook DTD: `dtd/kdedbx45.dtd`
- KDE documentation entity system (`&plasma;`, `&kde;`, translator entities)
- Referenced UI images:
  - `configure.png`
  - `edit-delete.png`
- Cross-doc link dependency:
  - `help:/fundamentals/shortcuts.html`

### Integration role
This file is part of the localized documentation tree under `po/ca/docs`, supplying Catalan help content for the Activities KCM. It aligns UI behavior descriptions with Plasma settings dialogs and links into broader KDE shortcut documentation.

### Risks / maintenance concerns
- Version drift risk: content targets Plasma 5.20; behavior/UI may differ in later Plasma releases.
- Screenshot/icon filename dependency: broken asset paths would degrade rendered help quality.
- Terminology consistency risk across Catalan translations (Activities, privacy wording, shortcut phrasing).
- Restart requirement note may become inaccurate if backend behavior changes.

### Study notes
- Structure is cleanly segmented by functional tabs; good candidate for diff-based audits against newer upstream English docs.
- Privacy semantics are explicitly documented as disabling usage tracking for that activity; verify this remains true in implementation.
- Useful anchor IDs (`activities-main`, `activities-switching`) can support automated link validation in documentation QA.

