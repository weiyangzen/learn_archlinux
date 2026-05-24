# Research: sources/desktop/plasma-desktop/doc/kcontrol/joystick/joystick-calibration.png

Source group: `group-011795-f2f802dfc01e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/doc/kcontrol/joystick/CMakeLists.txt`
- Purpose: Builds/installs the joystick handbook documentation.
- Important symbols/configuration: `kdoctools_create_handbook(index.docbook INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en SUBDIR kcontrol/joystick)`.
- Dependencies: KDE CMake/KDocTools macros and `index.docbook`.
- Integration role: Registers this doc set into KDE’s bundled docs tree under `en/kcontrol/joystick`.
- Risks: Hardcoded `en` install target means translation packaging relies on external i18n workflow; if macro or install vars change upstream, docs may stop installing.
- Study notes: This file is intentionally minimal; most behavior is inherited from KDocTools.

## `sources/desktop/plasma-desktop/doc/kcontrol/joystick/index.docbook`
- Purpose: User handbook page for the System Settings “Game Controller” module, focused on calibration and input mapping visibility.
- Important symbols/configuration:
  - DocBook article metadata: `id="joystick"`, `<date>2015-04-09</date>`, `<releaseinfo>Plasma 5.3</releaseinfo>`.
  - i18n entities: `addindex IGNORE`, `English INCLUDE`.
  - Screenshot references: `joystick-main.png`, `joystick-calibration.png`.
  - UI topics documented: `Device`, `Position`, `Buttons`, `Axes`, `Calibrate`.
- Dependencies: KDE DocBook DTD (`dtd/kdedbx45.dtd`), the two PNG assets, KDE doc build/install pipeline.
- Integration role: Primary end-user documentation content consumed by the handbook generation macro in CMake.
- Risks: Content age (Plasma 5.3 era) may not match current UI labels/flows; screenshots can drift from current module visuals.
- Study notes: Good functional overview of calibration workflow and expected axis/button behavior; useful as baseline for UX regression checks.

## `sources/desktop/plasma-desktop/doc/kcontrol/joystick/joystick-calibration.png`
- Purpose: Screenshot asset showing the calibration dialog.
- Important symbols/configuration: PNG binary; referenced by `index.docbook` via `fileref="joystick-calibration.png"`.
- Dependencies: DocBook rendering pipeline that can package/serve image assets.
- Integration role: Visual aid embedded in the “Calibrate” section.
- Risks: Binary file is not review-friendly in diffs; likely stale relative to modern UI; can increase doc payload size.
- Study notes: Validate image presence/path correctness during doc build; visual freshness should be checked against current module UI.

## `sources/desktop/plasma-desktop/doc/kcontrol/joystick/joystick-main.png`
- Purpose: Main module screenshot asset for the game controller KCM page.
- Important symbols/configuration: PNG binary; referenced by `index.docbook` via `fileref="joystick-main.png"`.
- Dependencies: Same doc toolchain and packaging path as other handbook media.
- Integration role: Introductory screenshot in the module overview section.
- Risks: Same binary-review and staleness risks as above; if renamed/moved without docbook update, handbook rendering breaks image links.
- Study notes: Keep filename/path synchronized with DocBook refs; consider periodic screenshot refresh when UI changes.

