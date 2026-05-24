# Research: sources/desktop/plasma-desktop/po/es/docs/kcontrol/kcmactivities/index.docbook

Source group: `group-012028-6b5cc422cb5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/es/docs/kcontrol/kcmactivities/index.docbook`

**Purpose**
- Spanish DocBook user documentation for KDE Plasma System Settings module `kcmactivities` (“Actividades”).
- Explains what Activities are, how to configure them, privacy behavior, and activity-switching settings.

**Important symbols/configuration**
- Document identity and metadata:
  - `<article id="kcmactivities" lang="&language;">`
  - `<date>2021-04-12</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`
- DTD and localization entities:
  - KDE DocBook 4.5 variant DTD: `dtd/kdedbx45.dtd`
  - Entity toggles: `% Spanish "INCLUDE"` and `% addindex "IGNORE"`
- Internal structure anchors used for navigation:
  - `activities`, `activities-intro`, `activities-main`, `activities-switching`
- UI elements documented:
  - Activity fields: `Icono`, `Nombre`, `Descripción`, `Privacidad`, keyboard shortcut for switching.
  - Actions: configure (`configure.png`), delete (`edit-delete.png`), and `Crear nueva...`.
  - Switching option: remember per-activity current virtual desktop (requires restart).

**Dependencies**
- Depends on KDE DocBook toolchain/entity resolution (`&language;`, `&plasma;`, `&kde;`).
- References image assets by filename (`configure.png`, `edit-delete.png`) expected in doc asset paths.
- Links to KDE fundamentals help page: `help:/fundamentals/shortcuts.html`.

**Integration role**
- Part of `po/es` localized docs, contributing Spanish end-user help for Plasma Desktop control modules.
- Mirrors UX and terminology of KCM Activities, likely consumed by KDE Help Center/doc build output.

**Risks**
- Translation can drift from actual UI labels/behavior in newer Plasma versions (doc is tied to Plasma 5.20).
- Entity/DTD mismatches or missing assets can break doc rendering/build.
- Restart requirement and privacy semantics must stay aligned with runtime behavior to avoid user confusion.

**Study notes**
- This file is descriptive documentation only; no executable logic.
- For deeper source research, pair with:
  - Original/base-language DocBook for change comparison.
  - KCM Activities implementation to validate current option names and behavior.
  - Localization conventions in adjacent `po/es/docs/kcontrol/*` files for consistency.

