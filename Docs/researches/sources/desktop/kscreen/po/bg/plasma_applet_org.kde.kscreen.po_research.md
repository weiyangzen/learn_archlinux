# Research: sources/desktop/kscreen/po/bg/plasma_applet_org.kde.kscreen.po

Source group: `group-010825-a214a6f95c98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/kscreen/po/bg/hdrcalibrator.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/bg/hdrcalibrator.po)
- Purpose: Bulgarian localization for the HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`) including wizard navigation, luminance guidance, and compatibility option text.
- Important symbols/configuration: PO header metadata (`POT-Creation-Date: 2026-05-07`, `PO-Revision-Date: 2026-02-25`, plural rule `nplurals=2; plural=n != 1;`), accessibility contexts (`@info accessible description`), placeholder token `%1` in luminance strings.
- Dependencies: KDE i18n tooling (`kde-format`), gettext PO format, runtime strings from QML/C++ sources.
- Integration role: Supplies end-user strings for HDR brightness calibration UI and explanatory warnings; affects usability and accessibility labels.
- Risks: Potential translation typo in HDR acronym (“HDE” in one translated sentence), and `%1cd/m²` formatting must remain exact or runtime interpolation/display quality can break.
- Study notes: Check consistency of technical terms (HDR, paper white, luminance), verify punctuation/spacing around placeholders, and confirm obsolete (`#~`) entries reflect intended source evolution.

### [sources/desktop/kscreen/po/bg/kcm_kscreen.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/bg/kcm_kscreen.po)
- Purpose: Main Bulgarian translation catalog for KScreen KCM (display settings module), covering error handling, output config controls, HDR/EDR, scaling, color management, and accessibility text.
- Important symbols/configuration: Extensive `msgctxt` usage for UI semantics, pluralized revert countdown (`msgid_plural`), many `%1` numeric placeholders, and tooltips with KUIT markup (`<nl/>`).
- Dependencies: `kcm.cpp`, `output_model.cpp`, and many QML components (`ui/main.qml`, `ui/OutputPanel.qml`, etc.); KDE translation extraction and formatting pipeline.
- Integration role: Localizes nearly all Settings UI strings for display management; directly impacts discoverability of advanced options and safety dialogs.
- Risks: Two visible untranslated entries (`Adaptive Backlight Modulation`, related tooltip with empty `msgstr`), likely user-facing English leakage. One translation appears semantically mismatched (`“%1” is the only resolution...` translated as refresh-rate wording). High placeholder density raises interpolation-risk if modified incorrectly.
- Study notes: Prioritize QA on untranslated/misaligned lines, verify `%1%` and `%1 bits per color` consistency, and validate technical phrasing for HDR/ICC/performance tradeoff texts.

### [sources/desktop/kscreen/po/bg/kscreen_common.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/bg/kscreen_common.po)
- Purpose: Shared/common Bulgarian strings for quick display actions (external only, built-in only, mirror, extend left/right, unchanged) and built-in screen label.
- Important symbols/configuration: Small PO with stable action labels tied to `osdaction.cpp` and `utils.cpp`; standard plural metadata present though not heavily used.
- Dependencies: Core KScreen action logic and OSD/menu components consuming these shared labels.
- Integration role: Provides concise labels reused across display-switch workflows; consistency-critical for hotkey/OSD scenarios.
- Risks: Low functional risk due to small scope; main risk is terminology consistency with KCM/app/applet catalogs.
- Study notes: Cross-check wording alignment with OSD/applet strings to avoid mixed vocabulary for the same actions.

### [sources/desktop/kscreen/po/bg/kscreen_osd.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/bg/kscreen_osd.po)
- Purpose: Bulgarian localization for OSD-specific display selector tooltip.
- Important symbols/configuration: Single translated tooltip entry from `qml/OsdSelector.qml:108`; standard PO metadata.
- Dependencies: KScreen OSD QML component and KDE i18n loading.
- Integration role: Localizes “configure in more detail” affordance from quick OSD into full settings.
- Risks: Minimal technical risk; discoverability depends on tooltip clarity.
- Study notes: Ensure this phrasing stays aligned with entry points in the applet/KCM (“Configure Display Settings…”).

### [sources/desktop/kscreen/po/bg/plasma_applet_org.kde.kscreen.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/bg/plasma_applet_org.kde.kscreen.po)
- Purpose: Bulgarian strings for the Plasma KScreen applet, especially presentation mode status/actions and screen layout shortcut text.
- Important symbols/configuration: Pluralized enforcement message with `%1/%2` placeholders, contexts for reason-qualified status text, metadata shows older `PO-Revision-Date: 2024-05-13` vs `POT-Creation-Date: 2026-05-04`.
- Dependencies: Applet QML files (`main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`), Plasma shell integration.
- Integration role: User-facing quick-control surface for display behavior and presentation lockout.
- Risks: Stale revision date suggests potential drift from newer template terms; placeholder order in pluralized enforcement messages must stay intact to avoid incorrect agent/app counts.
- Study notes: Reconcile catalog freshness against template date, and validate presentation-mode phrasing consistency with system power/display behavior language.

