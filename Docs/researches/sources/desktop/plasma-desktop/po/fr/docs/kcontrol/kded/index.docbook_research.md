# Research: sources/desktop/plasma-desktop/po/fr/docs/kcontrol/kded/index.docbook

Source group: `group-012058-618cc160deb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/fr/docs/kcontrol/kded/index.docbook`

- **Purpose**
  - French DocBook help page for KDE/Plasma **Background Services** (`Gestionnaire de services`) in System Settings.
  - Explains the two service categories shown by KDED: **on-demand services** and **startup services**.

- **Important symbols / configuration**
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`: uses KDE DocBook 4.5-based DTD variant.
  - Entities:
    - `% French "INCLUDE"` toggles language include.
    - `lang="&language;"` sets article language via shared entity set.
    - `&traducteurLudovicGrossard;` translator metadata injection.
    - `&kde;` product/entity substitution in prose.
  - Metadata:
    - `id="kded"`, `<date>08-04-2015</date>`, `<releaseinfo>Plasma 5.3</releaseinfo>`.
  - UI terms documented: `Services chargés à la demande`, `Services au démarrage`, `Utilisation`, `Démarrage`, `Arrêter`, `N'est pas lancé`, `En fonctionnement`.

- **Dependencies**
  - KDE DocBook toolchain and shared entity catalogs (for `&language;`, `&kde;`, translator entity).
  - Plasma documentation build system that consumes localized `po/fr/docs/...` DocBook sources.

- **Integration role**
  - Localized end-user documentation tied to the KDED control module.
  - Clarifies behavior: on-demand services are listed but not user-manipulable; startup services are enable/disable + start/stop controllable.

- **Risks**
  - **Version staleness risk**: text targets Plasma **5.3** (2015); UI labels/behavior may differ in newer Plasma.
  - **Operational risk called out in doc**: disabling unknown startup services can break vital KDE functionality.
  - Translation drift risk if upstream English docs changed and French file was not updated.

- **Study notes**
  - Validate this file against current upstream English `kded` doc for semantic drift.
  - Check whether documented controls (`Démarrage`/`Arrêter`, startup checkbox semantics) still match current UI.
  - Track entity definitions location to ensure reliable localization builds.

