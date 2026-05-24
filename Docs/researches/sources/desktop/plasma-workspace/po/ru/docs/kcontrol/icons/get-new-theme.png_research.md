# Research: sources/desktop/plasma-workspace/po/ru/docs/kcontrol/icons/get-new-theme.png

Source group: `group-012984-ee2e781f324a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/ru/docs/kcontrol/icons/delete-theme.png`
- **Purpose:** Screenshot asset for icon-theme deletion UI flow (not referenced by `ru/docs/kcontrol/icons/index.docbook`).
- **Important symbols/config:** PNG, `491x168`, 8-bit RGB, non-interlaced, ~`13K`.
- **Dependencies:** Consumed only if a DocBook page references `fileref="delete-theme.png"`.
- **Integration role:** Present in this RU icons asset folder; same filename is actively used in other locales (notably `po/sr` and `po/sr@latin` icon docs).
- **Risks:** In RU docs this appears currently unused; can become stale/orphaned versus text.
- **Study notes:** Treat as localized documentation image inventory, not runtime Plasma UI code.

### FILE: `sources/desktop/plasma-workspace/po/ru/docs/kcontrol/icons/effects.png`
- **Purpose:** Screenshot asset for icon effects/options UI (currently unreferenced by RU icons docbook).
- **Important symbols/config:** PNG, `532x165`, 8-bit RGB, non-interlaced, ~`5.6K`.
- **Dependencies:** Requires explicit DocBook `imagedata fileref`.
- **Integration role:** File exists in RU assets; cross-locale usage exists in `sr`/`sr@latin` icon docs.
- **Risks:** Unused in RU page may drift from current UI.
- **Study notes:** Keep for parity with upstream/other translations unless cleanup is intentional.

### FILE: `sources/desktop/plasma-workspace/po/ru/docs/kcontrol/icons/get-new-theme.png`
- **Purpose:** Screenshot for “download/install icon themes” dialog.
- **Important symbols/config:** PNG, `706x513`, 8-bit RGB, non-interlaced, ~`69K`.
- **Dependencies:** Referenced by DocBook `imagedata`.
- **Integration role:** Directly referenced in RU icons doc (`index.docbook` line ~180); also broadly reused by other docs/locales.
- **Risks:** High coupling to UI text/layout; screenshot can age quickly after Plasma UI changes.
- **Study notes:** One of the key user-flow images in this page.

### FILE: `sources/desktop/plasma-workspace/po/ru/docs/kcontrol/icons/index.docbook`
- **Purpose:** Russian user documentation page for Plasma Icons settings module.
- **Important symbols/config:**  
  - XML DocBook article with `id="icons"` and `lang="&language;"`.  
  - DTD: `kdedbx45.dtd` with entities `%addindex` and `%Russian`.  
  - Metadata: release `Plasma 5.20`, date `9 апреля 2021 г.`.  
  - Main screenshot refs: `main.png`, `use-of-icons.png`, `get-new-theme.png`.  
  - Inline button icons: `edit-delete.png`, `edit-undo.png`.
- **Dependencies:** KDE DocBook toolchain/entity set; relative image assets in same folder; translated glossary/entities (`&plasma;`, `&systemsettings;`, `&dolphin;`).
- **Integration role:** Primary source driving RU HTML/manual output for this module.
- **Risks:**  
  - Text/version drift (`Plasma 5.20` is old).  
  - Screenshot-reference mismatch if assets change or disappear.  
  - RU page currently does not use some bundled images (`delete-theme.png`, `effects.png`, `install-theme.png`, `size.png`).
- **Study notes:** This file is the authoritative mapping between narrative steps and screenshot files for RU docs.

### FILE: `sources/desktop/plasma-workspace/po/ru/docs/kcontrol/icons/install-theme.png`
- **Purpose:** Screenshot asset for “install icon theme from file” flow (currently unreferenced in RU page).
- **Important symbols/config:** PNG, `615x149`, 8-bit RGB, non-interlaced, ~`9.7K`.
- **Dependencies:** Requires `imagedata fileref="install-theme.png"` from a DocBook page.
- **Integration role:** Stored in RU icons assets; actively used in some other locales (`sr`, `sr@latin`) but not RU.
- **Risks:** Potentially stale/orphaned for RU.
- **Study notes:** Candidate for either RU doc expansion or asset cleanup review.

### FILE: `sources/desktop/plasma-workspace/po/ru/docs/kcontrol/icons/main.png`
- **Purpose:** Primary screenshot of Icons module overview.
- **Important symbols/config:** PNG, `613x352`, 8-bit RGB, non-interlaced, ~`23K`.
- **Dependencies:** Referenced from RU icons docbook (line ~83).
- **Integration role:** Core top-of-page visual context for the module.
- **Risks:** UI-aging risk; if controls move, explanatory text may no longer match screenshot.
- **Study notes:** This is the most important visual anchor in the RU icons page.

### FILE: `sources/desktop/plasma-workspace/po/ru/docs/kcontrol/icons/size.png`
- **Purpose:** Screenshot asset likely for icon size controls (not currently referenced by RU icons doc).
- **Important symbols/config:** PNG, `237x76`, 8-bit RGB, non-interlaced, ~`3.0K`.
- **Dependencies:** Needs explicit `fileref` usage in DocBook.
- **Integration role:** In RU assets; used by other locales (`sr`, `sr@latin`) for icons documentation.
- **Risks:** Orphan/staleness risk in RU branch.
- **Study notes:** Small, focused UI snippet; may have been superseded by `use-of-icons.png` in RU.

### FILE: `sources/desktop/plasma-workspace/po/ru/docs/kcontrol/icons/use-of-icons.png`
- **Purpose:** Screenshot for icon size-selection section (“Выбрать размеры значков”).
- **Important symbols/config:** PNG, `290x236`, 8-bit RGB, non-interlaced, ~`6.9K`.
- **Dependencies:** Referenced by RU icons docbook (line ~151).
- **Integration role:** Supports the variablelist section describing per-component icon-size slider behavior.
- **Risks:** Tight coupling to specific control layout; can desync after settings UI redesign.
- **Study notes:** Functional explanatory image rather than overview screenshot.

