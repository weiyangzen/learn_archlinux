# Research: sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/tbird-reminder-attribute-2.png

Source group: `group-011144-604af26dc5a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/tbird-main-attribute.png`
- **Purpose**: Screenshot asset used in Russian KWin docs to illustrate Thunderbird “main window” rule attributes.
- **Important symbols/configuration**: PNG IHDR `850x729`, 8-bit RGB (`color_type=2`), non-interlaced; chunks: `IHDR,pHYs,IDAT,IEND`.
- **Dependencies**: Referenced by Russian DocBook at `po/ru/.../index.docbook` via `<imagedata fileref="tbird-main-attribute.png">`; tied to DocBook/image toolchain.
- **Integration role**: Documentation-only runtime asset; also referenced in upstream source docbook (`doc/windowspecific/index.docbook`) and many other locale docbooks.
- **Risks**: Filename/path coupling is strict; rename/move breaks rendered docs. No embedded `gAMA/tIME`, so consistency relies on external workflows.
- **Study notes**: “attribute” naming convention pairs with corresponding “info” screenshot for the same walkthrough step.

### FILE: `sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/tbird-main-info.png`
- **Purpose**: “Info” dialog screenshot companion for Thunderbird main-window matching walkthrough.
- **Important symbols/configuration**: `766x359`, 8-bit RGB; chunks: `IHDR,gAMA,pHYs,tIME,IDAT,IEND`; `gAMA=0.45455`, `tIME=2018-05-16T09:05:26`.
- **Dependencies**: Bound to DocBook `imagedata` reference in Russian `index.docbook`.
- **Integration role**: Context screenshot used before/with attribute configuration image.
- **Risks**: Visual drift risk if UI changes but screenshots are not refreshed; locale docs may become semantically outdated while still building.
- **Study notes**: Presence of `gAMA/tIME` suggests this image came from a different export path than several others in this set.

### FILE: `sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/tbird-reminder-attribute-2.png`
- **Purpose**: Attribute-state screenshot for Thunderbird reminder window rule example (likely second variant, per suffix `-2`).
- **Important symbols/configuration**: `850x727`, 8-bit RGB; chunks: `IHDR,pHYs,IDAT,IEND`.
- **Dependencies**: Referenced in Russian `index.docbook` as `tbird-reminder-attribute-2.png`.
- **Integration role**: Part of multi-step reminder-window matching/configuration narrative.
- **Risks**: Suffix-based naming (`-2`) is fragile for maintainability if related variants are reordered/deleted.
- **Study notes**: Keep paired with reminder “info” image and text section to preserve instructional sequence.

### FILE: `sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/tbird-reminder-info.png`
- **Purpose**: Reminder-window “info” screenshot companion in Thunderbird rules walkthrough.
- **Important symbols/configuration**: `763x356`, 8-bit RGB; chunks: `IHDR,gAMA,pHYs,tIME,IDAT,IEND`; `gAMA=0.45455`, `tIME=2018-05-16T09:21:53`.
- **Dependencies**: DocBook `imagedata` link in Russian `index.docbook`.
- **Integration role**: Documentation visual aid feeding into subsequent attribute configuration step.
- **Risks**: Same path/filerf fragility; potential mismatch with “attribute-2” if one is updated independently.
- **Study notes**: “info”/“attribute” pairing appears systematic across this doc folder.

### FILE: `sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/window-matching-emacs.png`
- **Purpose**: Screenshot showing Emacs window-matching setup/example in KWin docs.
- **Important symbols/configuration**: `850x712`, 8-bit RGB; chunks: `IHDR,pHYs,IDAT,IEND`.
- **Dependencies**: Referenced from Russian `index.docbook` and mirrored across other locale docbooks.
- **Integration role**: One scenario-specific figure in the generic “window matching” instruction flow.
- **Risks**: If KWin rule editor UI evolves, this screenshot can become misleading while docs still compile.
- **Study notes**: Name indicates scenario-specific specialization (`window-matching-*`) under a shared pattern.

### FILE: `sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/window-matching-init.png`
- **Purpose**: Initial-state screenshot for the window-matching workflow.
- **Important symbols/configuration**: `851x728`, 8-bit RGB; chunks: `IHDR,pHYs,IDAT,IEND`.
- **Dependencies**: Referenced in Russian `index.docbook` and in canonical `doc/windowspecific/index.docbook`.
- **Integration role**: Foundational figure likely used before scenario branches (e.g., Emacs/Thunderbird/Kopete).
- **Risks**: Core instructional anchor; if broken, downstream narrative clarity degrades significantly.
- **Study notes**: Slightly different width from peers (`851` vs `850`) suggests independent capture/export; worth normalizing if visual consistency is required.

