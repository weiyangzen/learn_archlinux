# Research: sources/desktop/plasma-desktop/po/ca/docs/kcontrol/baloo/index.docbook

Source group: `group-011961-f63ea2ad175d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/ca/docs/kcontrol/baloo/index.docbook`

- **Purpose**
  - Catalan DocBook article for the Plasma System Settings module “File Search” (`baloo`), documenting how users configure Baloo indexing behavior (enable/disable search, content indexing, hidden files, folder-specific inclusion/exclusion).

- **Important symbols / configuration surfaced**
  - Doc identity and locale wiring:
    - `<!DOCTYPE ... kdedbx45.dtd ...>`
    - Entities: `% Catalan "INCLUDE"`, `% addindex "IGNORE"`, `lang="&language;"`
  - Metadata:
    - `<date>30 de gener de 2023</date>`
    - `<releaseinfo>Plasma 5.27</releaseinfo>`
  - User-facing options documented:
    - `Activa la cerca de fitxers`
    - `Indexa també el contingut dels fitxers`
    - `Indexa els fitxers i carpetes ocults`
    - Folder policy via `Configuració específica de carpeta`
    - Actions: `Inicia la indexació d'una carpeta...` / `Atura la indexació d'una carpeta...`
  - Behavioral defaults called out:
    - Hidden names starting with `.` are excluded by default.
    - Default indexing scope is `$HOME`.
    - Removable media are not indexed by default unless exclusion is removed.
  - External reference:
    - `https://community.kde.org/Baloo/Configuration`

- **Dependencies**
  - KDE DocBook toolchain and DTD (`kdedbx45.dtd`).
  - KDE documentation entity set (e.g., `&systemsettings;`, `&krunner;`, `&dolphin;`, `&kde;`, translator macro).
  - Baloo feature set and Plasma UI labels matching the documented strings.
  - Community wiki page for advanced configuration guidance.

- **Integration role**
  - Part of `po/ca` localized documentation for Plasma Desktop; this file provides Catalan help content for KCM/Baloo settings and should track both upstream English docs and current UI text.

- **Risks**
  - **UI-string drift:** labels in docs may diverge from actual Plasma UI text across releases.
  - **Version staleness:** explicitly tied to Plasma 5.27; behavior/options may differ in later Plasma versions.
  - **Entity/toolchain fragility:** unresolved KDE entities or DTD mismatch can break doc build/render.
  - **External-link drift:** community wiki URL/content may change.

- **Study notes**
  - Verify against current upstream source for semantic parity (especially option names and defaults).
  - Check whether hidden/removable-media defaults still match current Baloo behavior.
  - Validate localized build/render in KDE DocBook pipeline to catch entity or markup regressions.

