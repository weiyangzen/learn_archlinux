# Research: sources/desktop/plasma-desktop/po/es/docs/kcontrol/splashscreen/index.docbook

Source group: `group-012038-7fc430d92090`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/es/docs/kcontrol/splashscreen/index.docbook`

**Purpose**
- Spanish DocBook user documentation for the Plasma System Settings module that manages splash screen themes (`article id="splashscreen"`).
- Explains viewing installed themes, previewing a theme, downloading new themes, and applying a selected theme.

**Important symbols / configuration**
- DocBook + KDE DTD:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`
  - Entity toggles: `% addindex "IGNORE"`, `% Spanish "INCLUDE"`.
- Locale and KDE entities used:
  - `lang="&language;"` (resolved by build-time entities).
  - `&Anne-Marie.Mahfouf.mail;`, `&systemsettings;`.
- Metadata:
  - `<date>2021-04-08</date>`
  - `<releaseinfo>Plasma 5.20</releaseinfo>`
  - Translator credit and KDE keywords.
- UI labels documented in Spanish:
  - `Vista previa de la pantalla de bienvenida`
  - `Obtener nuevas pantallas de bienvenida...`
  - `Instalar`, `Aplicar`.
- Referenced media assets:
  - `splash-main.png`
  - `get-new-theme.png`.
- External URL in docs: `https://store.kde.org`.

**Dependencies**
- KDE documentation toolchain that resolves KDE entities and validates against `kdedbx45.dtd`.
- Availability of referenced PNG screenshots during doc build/package.
- Network access for the described “Get New...” workflow (user-facing dependency, not build-time code dependency).

**Integration role**
- Lives under `po/es/...`, so it is part of Spanish localized docs for plasma-desktop.
- Serves as end-user guidance synchronized with the splashscreen KCM behavior and button labels.
- Helps bridge UI actions (preview/install/apply) with expected workflow in System Settings.

**Risks**
- **Version drift:** content is tagged `Plasma 5.20`; UI text/flow may differ in newer Plasma versions.
- **Localization drift:** translated labels may mismatch current runtime strings.
- **Asset/link fragility:** missing PNG files or changed KDE Store URL would degrade doc quality.
- **Entity resolution fragility:** build failures if KDE entity catalogs or DTD paths are misconfigured.

**Study notes**
- This file is documentation-only; no executable logic.
- For research cross-checks, pair with:
  - the corresponding English source doc (to detect translation divergence),
  - current splashscreen KCM UI strings (to detect terminology drift),
  - packaging rules that include DocBook images and entity catalogs.

