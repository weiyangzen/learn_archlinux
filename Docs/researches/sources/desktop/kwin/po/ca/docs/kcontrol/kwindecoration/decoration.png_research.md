# Research: sources/desktop/kwin/po/ca/docs/kcontrol/kwindecoration/decoration.png

Source group: `group-010966-d5d0af88e861`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

**`sources/desktop/kwin/po/ca/docs/kcontrol/kwindecoration/button.png`**
- **Purpose:** PNG asset for the “Botons de la barra de títol” screenshot in the Catalan KWin decoration docs.
- **Important symbols/config:** Binary PNG (`IHDR`, `pHYs`, `IDAT`, `IEND` chunks visible); no source-level symbols.
- **Dependencies:** Referenced by `index.docbook` via `<imagedata fileref="button.png" format="PNG"/>`.
- **Integration role:** Provides visual guidance for titlebar button arrangement/options in the generated help page.
- **Risks:** Binary-only asset (hard to diff/review), can become stale when UI changes, potential localization mismatch if UI text in screenshot differs from Catalan docs.
- **Study notes:** Use image tools (`file`, `identify`, OCR) if exact UI content/version verification is needed.

**`sources/desktop/kwin/po/ca/docs/kcontrol/kwindecoration/decoration.png`**
- **Purpose:** PNG screenshot for the “Decoracions” subsection (Breeze decoration options).
- **Important symbols/config:** Standard PNG binary structure; content not inspectable from text dump alone.
- **Dependencies:** Referenced by `index.docbook` (`fileref="decoration.png"`).
- **Integration role:** Documents configurable decoration options visually alongside Catalan explanatory text.
- **Risks:** Same binary-maintenance risks; screenshot may drift from current Plasma UI behavior/options.
- **Study notes:** Validate against current KCM UI if doing doc freshness checks.

**`sources/desktop/kwin/po/ca/docs/kcontrol/kwindecoration/index.docbook`**
- **Purpose:** Main Catalan DocBook article for KWin “Decoració de les finestres” System Settings module.
- **Important symbols/config:**
  - DocBook 4.5 KDE DTD declaration.
  - Entities: `%addindex "IGNORE"`, `%Catalan "INCLUDE"`.
  - `<article id="kwindecoration" lang="&language;">`.
  - Metadata: date `9 d'abril de 2021`, release `Plasma 5.21`.
  - Key sections: `window-deco`, subsections for general decoration, per-decoration options, titlebar buttons.
  - Embedded assets: `main.png`, `decoration.png`, `button.png`, inline `configure.png`.
  - Links: internal `help:/kcontrol/windowspecific`; external Aurorae guide.
- **Dependencies:** KDE doc toolchain (DocBook + KDE entities/macros), referenced PNG files, systemsettings help URI resolver.
- **Integration role:** Canonical localized help content shown for this KCM; binds UI concepts, screenshots, and user instructions.
- **Risks:** UI/help drift (Plasma 5.21 text vs newer versions), broken links or missing images, potential translation typo/wording issues, entity/DTD coupling.
- **Study notes:** Cross-check with current KWin/KCM labels; verify all `fileref` targets exist and external URL is still valid.

**`sources/desktop/kwin/po/ca/docs/kcontrol/kwindecoration/main.png`**
- **Purpose:** Primary screenshot for the top-level “Decoració de les finestres” module overview.
- **Important symbols/config:** PNG binary with standard chunk structure; no textual symbols.
- **Dependencies:** Referenced by `index.docbook` as `<imagedata fileref="main.png" format="PNG"/>`.
- **Integration role:** First visual anchor for users reading the module introduction and style-selection workflow.
- **Risks:** Binary review limitations; likely the most visible screenshot, so staleness has high documentation impact.
- **Study notes:** Prioritize this image when auditing doc freshness because it represents the main KCM entry screen.

