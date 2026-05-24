# Research: sources/desktop/kwin/po/fr/docs/kcontrol/windowspecific/index.docbook

Source group: `group-011017-e19eb96ffea2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/fr/docs/kcontrol/windowspecific/index.docbook`

### Purpose
French DocBook manual for KWin “Window Rules” (`Règles de la fenêtre`) in KDE System Settings.  
It explains how users define per-window matching criteria and override behavior (size/position, stacking, focus, appearance, task switcher visibility, etc.), with step-by-step examples and workaround recipes.

### Important symbols / configuration
- Document root and metadata:
  - `<book id="windowspecific" lang="&language;">`
  - `<!DOCTYPE ... kdedbx45.dtd>` with entities `%French`, `%addindex`.
  - `<date>23-06-2016</date>`, `<releaseinfo>Plasma 5.8</releaseinfo>`.
- Core structure by chapter ids:
  - `window-specific`, `overview`, `kwin-rule-editor`, `window-matching0`, `window-attributes1`, `examples`, `application-workarounds`, `credits`.
- Rule model documented in content:
  - Window matching fields: class, role, type, title, machine.
  - Match operators: ignore, exact, substring, regex (`QRegExp` doc link).
  - Attribute policy modes: `Ne pas affecter`, `Appliquer initialement`, `Se souvenir`, `Forcer`, `Appliquer maintenant`, `Forcer temporairement`.
- Rule evaluation semantics:
  - Top-to-bottom processing; first matching rule wins for conflicting attributes.
- Extensive screenshot references via `<imagedata fileref="...png">`.

### Dependencies
- KDE DocBook toolchain and DTD:
  - `dtd/kdedbx45.dtd`
  - KDE entities/macros such as `&kwin;`, `&configurationDuSysteme;`, `&FDLNotice;`, `&documentation.index;`.
- External links:
  - KDE UserBase page/history, KDE bug tracker, Qt regex docs.
- Local media assets:
  - Many PNG files (e.g., `kwin-rule-editor.png`, `pager-4-desktops.png`, `tbird-*.png`).

### Integration role
- Acts as localized end-user documentation for the KWin window-rules KCM under French `po/fr` docs.
- Bridges UI labels/actions in KDE settings with conceptual behavior (matching + attribute enforcement).
- Serves as a support artifact for user troubleshooting and app-specific behavior overrides.

### Risks / quality concerns
- Version staleness: content targets Plasma 5.8 (2016), potentially divergent from newer KWin/Plasma UI and behavior.
- Link rot / drift risk for external URLs (UserBase, Qt 4.8 regex page, bug references).
- Translation/editorial inconsistencies and minor typos may reduce clarity.
- Potential XML/doc lint hazards from small formatting anomalies (stray special whitespace, awkward tag text formatting) should be validated with DocBook build tooling.

### Study notes
- The most critical conceptual part is precedence: rule ordering controls conflict resolution.
- Distinguish clearly between:
  - matching criteria (when rule applies),
  - attribute values (what to change),
  - attribute policy mode (how strongly/when to enforce).
- Practical examples (Kopete, Thunderbird, KNotes, Emacs/gVim) encode reusable patterns for:
  - child-window specialization,
  - focus-stealing mitigation,
  - pager/taskbar visibility control,
  - app bug workarounds.

