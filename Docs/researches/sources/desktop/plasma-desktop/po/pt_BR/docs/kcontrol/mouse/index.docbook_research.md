# Research: sources/desktop/plasma-desktop/po/pt_BR/docs/kcontrol/mouse/index.docbook

Source group: `group-012220-7786761311dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/pt_BR/docs/kcontrol/mouse/index.docbook`

- **Purpose**
  - Brazilian Portuguese (`pt_BR`) DocBook article for the KDE Plasma Mouse settings module in System Settings.
  - Documents user-facing behavior for pointing-device options (left-handed mode, middle-button emulation, pointer speed/acceleration, reverse scrolling).

- **Important symbols / configuration**
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`: binds to KDE DocBook 4.5-based variant.
  - Entity toggles:
    - `% Brazilian-Portuguese "INCLUDE"` controls language inclusion at DTD/entity layer.
    - `<article id="mouse" lang="&language;">` uses resolved language entity.
  - Metadata anchors:
    - `<date>06/04/2021</date>`, `<releaseinfo>Plasma 5.21</releaseinfo>`.
    - Translators listed in `<othercredit role="translator">`.
  - Structural/UI terms:
    - `<varlistentry>` + `<guilabel>` for each setting.
    - `<term id="peripherals-mouse-acceleration">` defines a stable anchor id.
    - `<ulink url="help:/kcontrol/workspaceoptions/index.html">` cross-module help link.

- **Dependencies**
  - KDE DocBook toolchain and `kdedbx45.dtd`.
  - KDE entity sets for placeholders like `&systemsettings;`, `&plasma;`, `&MMB;`, and author entities.
  - KDE help system URL scheme (`help:/...`) for internal documentation navigation.

- **Integration role**
  - Part of localized documentation bundle under `po/pt_BR/docs/...`; consumed by KDE help viewers/build pipelines.
  - Maps directly to UI labels, so it acts as user documentation coupled to control-module behavior and naming.

- **Risks**
  - Version drift: references Plasma `5.21` and note about behavior in `5.13`; may be stale for newer Plasma releases.
  - Localization drift: translated labels can diverge from current UI strings, reducing discoverability.
  - Entity/link fragility: unresolved entities or changed `help:/` target paths can break rendering/navigation.
  - Ambiguity risk in date format (`06/04/2021`) across locales if tooling assumes different ordering.

- **Study notes**
  - Verify whether current module still exposes the exact listed options and labels.
  - Check if click behavior docs still belong to `workspaceoptions` module in current Plasma docs.
  - When auditing localization quality, compare this file against source-language DocBook and current UI text keys.

