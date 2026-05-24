# Research: sources/desktop/plasma-desktop/po/id/docs/kfontview/index.docbook

Source group: `group-012102-fdecf3f37f02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/id/docs/kfontview/index.docbook`

- **Purpose**
  - Indonesian DocBook manual page for `kfontview` (KDE Font Viewer), covering supported font formats, preview modes, install flow, and relation to System Settings Font Management.

- **Important symbols / configuration**
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`: KDE DocBook 4.5 variant dependency.
  - Entities: `% Indonesian "INCLUDE"` and runtime entities like `&kfontview;`, `&systemsettings;`, `&Windows;`, `&UNIX;`, `&Linux;`.
  - Root metadata: `<article id="kfontview" lang="&language;">`, `<date>31-03-2018</date>`, `<releaseinfo>Plasma 5.12</releaseinfo>`.
  - Translator credit block and localized keywords (`tampilan font`, `font`).
  - UI semantic tags used heavily: `<guilabel>`, `<guibutton>`, `<ulink>`, `<filename class="extension">`.
  - Screenshot asset reference: `kfontview.png`.

- **Dependencies**
  - KDE DocBook toolchain/entities must resolve correctly.
  - Linked help target: `help:/kcontrol/fontinst/index.html` (Font Management module docs).
  - Image file `kfontview.png` must exist in expected doc asset path.
  - Consistency dependency with upstream/original `kfontview` documentation for translation sync.

- **Integration role**
  - Acts as localized end-user documentation in KDE/Plasma docs for Indonesian (`po/id/docs`).
  - Bridges standalone app usage and control-module usage (`Pengelolaan Font`), so it supports both app help and settings-module help navigation.

- **Risks / quality concerns**
  - Content age risk: explicitly tied to **Plasma 5.12 (2018-03-31)**; behavior/UI may differ in newer Plasma.
  - Contains a commented `FIXME still valid?`, signaling known uncertainty in historical instructions.
  - Terminology/typo consistency issues (e.g., `mendisplaikan`, `Kodeunik`) may reduce clarity.
  - Potential format typo in OpenType list (`otf` shown once without leading dot).
  - Statement “application must be restarted after installing fonts” may be outdated on modern desktop stacks.

- **Study notes**
  - Verify against current English source doc for drift and obsolete workflow text.
  - Check whether `help:/kcontrol/fontinst/index.html` target is still valid in current KDE help structure.
  - Validate screenshot freshness and whether preview modes/tooltips still match current UI labels.
  - If this repo tracks translation QA, this file is a candidate for terminology normalization and modernization pass.

