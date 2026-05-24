# Research: sources/desktop/plasma-workspace/doc/kcontrol/cursortheme/main.png

Source group: `group-012526-bdad6093fba2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/doc/kcontrol/cursortheme/main.png`

- **Purpose**
  - Binary screenshot asset used in the Cursor Theme handbook page (DocBook), specifically the “Cursor Theme Management” screenshot.

- **Important symbols / configuration**
  - Referenced in DocBook as:
    - `<imagedata fileref="main.png" format="PNG" />`
    - Within `<sect2 id="cursorthememanagement">` and `<screeninfo>Screenshot of the Cursor Theme manager</screeninfo>`.
  - Image metadata:
    - PNG, RGBA, non-interlaced
    - `1150 x 859`
    - `137,310` bytes

- **Dependencies**
  - Consumed by `sources/desktop/plasma-workspace/doc/kcontrol/cursortheme/index.docbook`.
  - Included in handbook build/install via:
    - `kdoctools_create_handbook(index.docbook INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en SUBDIR kcontrol/cursortheme)` in `.../cursortheme/CMakeLists.txt`.

- **Integration role**
  - Provides the visual UI example for the Cursor Theme KCM documentation.
  - Packaged as part of the generated KDE documentation bundle under `kcontrol/cursortheme`.

- **Risks**
  - **UI drift/staleness risk**: Doc page metadata is for Plasma 5.27 (dated 2023-01-29); screenshot may no longer match current UI.
  - **Build/package risk**: Missing/renamed file breaks doc image linkage.
  - **Content maintenance risk**: As a binary image, changes are not diff-friendly and are harder to review for subtle regressions.

- **Study notes**
  - `main.png` naming is reused across other doc modules, but path-local `fileref` keeps resolution scoped to each module directory.
  - When updating docs, verify screenshot-to-text consistency in `cursortheme/index.docbook` and rebuild handbook to catch missing asset references early.

