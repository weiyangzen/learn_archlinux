# Research: sources/desktop/plasma-workspace/po/nl/docs/kcontrol/fonts/index.docbook

Source group: `group-012922-7a707a3ea4f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/nl/docs/kcontrol/fonts/index.docbook`

- **Purpose:** Dutch DocBook user documentation for KDE/Plasma Fonts KCM (`kcontrol/fonts`), explaining how users configure UI font groups, anti-aliasing, and DPI behavior.
- **Important symbols/configuration:**
  - Doc metadata: `<article id="fonts">`, date `2021-04-09`, release `Plasma 5.20`.
  - Main section IDs: `kcm_fonts`, `fonts-aa`, `fonts-dpi`.
  - UI options documented via `<guilabel>`/`<guibutton>`: font groups (`Algemeen`, `Vaste breedte`, `Klein`, `Werkbalk`, `Menu`, `Venstertitels`, `Taakbalk`, `Bureaublad`), `Kiezen...`, `Alle lettertypen aanpassen...`, anti-aliasing enable/exclusion, subpixel/hinting, forced DPI.
  - Media refs: `main.png`, `adjust-all.png`.
- **Dependencies:**
  - KDE DocBook DTD: `dtd/kdedbx45.dtd`.
  - KDE entity set (`&kde;`, author entities, `&Qt;`, `&bijv;`, `&language;`).
  - External informational links: Wikipedia pages for subpixel rendering, font hinting, DPI.
  - Runtime concepts referenced: X server (`xdpyinfo | grep resolution`), Qt font rendering stack.
- **Integration role:** Acts as localized end-user help content tied to the Fonts settings module in Plasma workspace docs; likely shown in KDE Help Center and packaged with Dutch localization.
- **Risks / quality issues visible in file:**
  - Version staleness risk: text targets Plasma `5.20`; behavior/UI may differ in later Plasma versions.
  - Terminology aging: explicit X-server guidance may be less relevant under newer display stacks.
  - Minor editorial issues: repeated paragraph about “Alleen lettertypen met gelijke afstanden tonen”; stray closing parenthesis in menu sentence.
  - Link dependency risk: external Wikipedia URLs may change and are non-authoritative for product behavior.
- **Study notes:**
  - Map each documented label/button to current KCM UI strings to detect drift.
  - Verify whether “restart all KDE components” is still accurate in current Plasma sessions.
  - Check if DPI and anti-aliasing options still map to the same backend settings and applicability (“newly started apps” claim).

