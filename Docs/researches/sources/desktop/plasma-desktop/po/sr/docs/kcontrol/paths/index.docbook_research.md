# Research: sources/desktop/plasma-desktop/po/sr/docs/kcontrol/paths/index.docbook

Source group: `group-012286-996f019c7d3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/sr/docs/kcontrol/paths/index.docbook`

### Purpose
Serbian (`po/sr`) DocBook user documentation for the KDE/Plasma “Paths” control module (`kcontrol/paths`). It explains configurable standard directories in Plasma System Settings (desktop, autostart, documents, downloads, videos, pictures, music) and user behavior when applying path changes.

### Important Symbols / Configuration
- Doc type and localization setup:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`
  - Entity toggles include Serbian language (`<!ENTITY % Serbian "INCLUDE">`) and `lang="&language;"`.
- Document metadata:
  - `article id="paths"`, title `Локације`.
  - `date` = `21. 8. 2016.`, `releaseinfo` = `Плазма 5.7`.
  - Authorship + translator credits are embedded in `articleinfo`.
- UI semantics captured with DocBook tags:
  - `variablelist` + `varlistentry` for each configurable path.
  - `guilabel` names map to UI labels.
  - `guibutton` (`Примени`) documents apply behavior.
- Media reference:
  - Screenshot `paths.png` via `<imagedata fileref="paths.png" format="PNG"/>`.

### Dependencies
- KDE DocBook DTD variant (`kdedbx45.dtd`) and entity resolution for language.
- Associated screenshot asset `paths.png`.
- Terminology consistency with Plasma/KControl UI strings in Serbian.

### Integration Role
- Part of localized help docs for Plasma Desktop.
- Serves as end-user guidance for the Paths settings module; likely surfaced through KDE Help/manual pipelines and translation packaging under `po/sr`.

### Risks
- **Version drift:** Content targets Plasma 5.7; behavior/UI labels may differ in newer Plasma releases.
- **Localization mismatch:** If UI strings changed but docs not updated, Serbian labels in docs can diverge from runtime UI.
- **Asset coupling:** Missing/renamed `paths.png` would degrade documentation quality.

### Study Notes
- This file is descriptive documentation, not executable configuration.
- Main technical value for research: mapping between user-facing directory concepts and documented UI actions (especially move-vs-switch behavior after clicking Apply).
- If auditing current behavior, compare these path categories and apply dialog semantics against current Plasma settings implementation and modern docs/translations.

