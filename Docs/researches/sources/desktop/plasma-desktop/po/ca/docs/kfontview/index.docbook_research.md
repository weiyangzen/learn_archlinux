# Research: sources/desktop/plasma-desktop/po/ca/docs/kfontview/index.docbook

Source group: `group-011979-18edfe06d638`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/ca/docs/kfontview/index.docbook`

**Purpose**
- Catalan DocBook user manual page for `kfontview` (Font Viewer), explaining preview/install workflows and supported font formats.

**Important symbols/configuration**
- DocBook setup: `DOCTYPE ... kdedbx45.dtd`, with entities `% addindex "IGNORE"` and `% Catalan "INCLUDE"`.
- Root metadata: `<article id="kfontview" lang="&language;">`, `<date>31 de març de 2018</date>`, `<releaseinfo>Plasma 5.12</releaseinfo>`.
- Translation/entity placeholders: author and translator are injected via entities (`&Burkhard.Lueck;`, `&traductor.Antoni.Bella;`).
- Cross-doc link: `help:/kcontrol/fontinst/index.html` to Font Management module.
- Screenshot binding: `<imagedata fileref="kfontview.png" format="PNG"/>`.

**Dependencies**
- KDE DocBook toolchain and shared entity catalogs (`&kfontview;`, `&TrueType;`, `&UNIX;`, etc.).
- KDE help system (`help:` URL resolution).
- Local image asset `kfontview.png`.

**Integration role**
- Localized end-user documentation for Plasma Desktop docs (`po/ca/...`), likely rendered in KDE Help Center and packaged docs.
- Complements System Settings Font Management docs by explaining standalone viewer behavior.

**Risks**
- Staleness risk: content targets Plasma 5.12 (2018); UI labels/flows may have changed.
- Embedded `FIXME` comment indicates unresolved validity of older Konqueror service integration text.
- Translation drift risk if upstream English source changed and Catalan file was not re-synced.

**Study notes**
- Documents supported font types (`ttf`, `otf`, Type1, `bdf`, `pcf`), preview modes (standard/all chars/Unicode block/script/custom string), zoom behavior, Unicode tooltip fields (UCS-4/UTF-16/UTF-8/XML decimal entity), install scopes (personal vs system), archive handling via Ark, and app restart requirement after install.

---

## FILE: `sources/desktop/plasma-desktop/po/ca/docs/kfontview/kfontview.png`

**Purpose**
- Screenshot asset for the Catalan `kfontview` manual page.

**Important symbols/configuration**
- Valid PNG signature present.
- IHDR indicates approximately `855x369`, `8-bit`, color type `6` (RGBA).

**Dependencies**
- Referenced directly by `index.docbook` via `fileref="kfontview.png"`.

**Integration role**
- Provides visual context in generated documentation (`<screenshot>` block), supporting UI comprehension of the described preview/install features.

**Risks**
- Binary asset is opaque in text form; visual correctness/accessibility cannot be confirmed from this chunk alone.
- Screenshot can become outdated when UI layout/theme changes, causing doc/UI mismatch.
- If missing/corrupted at package/build time, doc rendering will lose the screenshot section.

**Study notes**
- This file is content-only (no executable logic/config behavior) and should be tracked as a documentation resource coupled to the DocBook page.

