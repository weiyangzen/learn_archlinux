# Research: sources/desktop/plasma-desktop/po/id/docs/plasma-desktop/index.docbook

Source group: `group-012104-072f75353a7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/id/docs/plasma-desktop/index.docbook`

### Purpose
Indonesian (`po/id`) DocBook handbook for Plasma Desktop, covering user-facing concepts (widgets/containments), panel components, desktop configuration, KRunner, Activities, and keyboard shortcuts. It is a localized manual snapshot for **Plasma 5.7** (`<releaseinfo>`), dated **21-08-2016**.

### Important symbols / configuration
- DocBook setup:
  - `<!DOCTYPE book ... "dtd/kdedbx45.dtd">` (KDE DocBook variant)
  - Entities: `kappname=&plasma;`, `package="kde-module"`, `% Indonesian "INCLUDE"`.
- Core structure:
  - `<book id="plasma-desktop" lang="&language;">`
  - Major IDs used for internal linking: `panel-launcher`, `panel-taskbar`, `panel-system-tray`, `panel-digital-clock`, `panel-toolbox`, `desktop`, `krunner`, `activities-interface`, `shortcuts`.
- Image-map annotations:
  - `<areaspec>` with `<area ... linkends="...">` ties screenshot hotspots to section IDs.
- Metadata:
  - Translator credit (`Wantoyo`), copyright/legal notice, keywordset.

### Dependencies
- KDE DocBook toolchain and DTD (`kdedbx45.dtd`) plus shared entity catalogs (`&plasma;`, `&systemsettings;`, `&FDLNotice;`, etc.).
- Many screenshot assets referenced by `fileref` (PNG files) must exist in the doc asset set.
- Help-center links rely on KDE help modules:
  - `help:/kcontrol/solid-actions/index.html`
  - `help:/kcontrol/solid-device-automounter/index.html`

### Integration role
Serves as the Indonesian localized source for Plasma Desktop handbook generation in KDE documentation builds/help viewer. Internal `linkend` IDs and screenshot maps integrate narrative text with UI illustrations and section navigation.

### Risks / quality concerns
- **Version staleness:** content targets Plasma 5.7 (2016), likely mismatched with newer Plasma behavior/UI.
- **Translation consistency:** noticeable wording/typo issues and mixed terminology may reduce clarity.
- **Unresolved TODOs:** inline `FIXME` comments and commented-out `area`/`listitem` blocks indicate incomplete curation.
- **Shortcut ambiguity:** `Meta+Tab` appears for different actions in the same shortcut list, potentially conflicting in documentation accuracy.
- **Doc completeness issues:** some empty `<screeninfo>` / `<phrase>` elements may degrade accessibility or output quality.

### Study notes
- Compare against the current upstream English handbook to identify drift and deprecated UI instructions.
- Validate shortcut table against current Plasma defaults before reuse.
- Audit all `fileref` image assets and `linkend` targets for build/runtime consistency.
- If modernization is planned, prioritize sections with hard version coupling: launcher UI, task manager, system tray/device notifier, Activities workflow.

