# Research: sources/desktop/plasma-workspace/po/de/docs/kcontrol/fonts/index.docbook

Source group: `group-012760-08d0840f829d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/de/docs/kcontrol/fonts/index.docbook`

**Purpose**
- German DocBook user documentation for KDE/Plasma font settings module (`Schriften`) in KControl/System Settings.
- Explains per-font-group customization, global “adjust all fonts” flow, anti-aliasing options, and forced DPI behavior.

**Important Symbols / Configuration**
- Doc structure and metadata:
  - `<article id="fonts" ...>`, `<sect1 id="kcm_fonts">`
  - `<sect2 id="fonts-aa">` (anti-aliasing), `<sect2 id="fonts-dpi">` (DPI override)
  - `<date>2021-04-09</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`
- Localization and entities:
  - German include entity (`<!ENTITY % German "INCLUDE">`)
  - KDE DocBook entities/macros like `&plasma;`, `&kde;`, `&Qt;`, `&eg;`
- UI labels documented (German): `Allgemein`, `Feste Breite`, `Klein`, `Werkzeugleiste`, `Menü`, `Fenstertitel`, `Fensterleiste`, `Arbeitsfläche`, `Nur nichtproportionale Schriften anzeigen`, `Alle Schriftarten anpassen ...`, `DPI für Schriften erzwingen`.
- Assets referenced:
  - `main.png`
  - `adjust-all.png`

**Dependencies**
- KDE DocBook DTD: `dtd/kdedbx45.dtd`.
- KDE documentation entity catalog (for author/entity substitutions and product macros).
- External informational links to German Wikipedia pages on subpixel rendering, hinting, and pixel density.
- Runtime concepts referenced from platform stack: X server (`xdpyinfo | grep resolution`), Qt font rendering support.

**Integration Role**
- Lives under `po/de/docs/...`: this is localized end-user documentation, not executable code.
- Integrates with KDE docs build/help system and translated documentation set for Plasma Workspace.
- Serves as guidance aligned to the font KCM UI and expected restart/apply behavior.

**Risks / Potential Issues**
- Mentions X server–specific diagnostic (`xdpyinfo`), which may be incomplete/outdated guidance for Wayland-centric setups.
- Claims about restarting “all necessary KDE applications” may diverge from current Plasma session behavior depending on version/session type.
- Duplicate paragraph about `Nur nichtproportionale Schriften anzeigen` appears twice (possible translation/editorial redundancy).
- External Wikipedia links are non-authoritative for product behavior and may drift.

**Study Notes**
- Good source for mapping German UI strings to functional areas in the font KCM.
- Section IDs (`kcm_fonts`, `fonts-aa`, `fonts-dpi`) are useful anchors when correlating docs with module/help navigation.
- Keep in mind documented behavior is tied to Plasma 5.20 timeframe (explicit in metadata).

