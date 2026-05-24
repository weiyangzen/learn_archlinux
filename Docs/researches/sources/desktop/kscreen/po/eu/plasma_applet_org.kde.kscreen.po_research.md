# Research: sources/desktop/kscreen/po/eu/plasma_applet_org.kde.kscreen.po

Source group: `group-010837-934e5f5fb077`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kscreen/po/eu/hdrcalibrator.po`
- **Purpose**: Basque (`eu`) localization for the standalone HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`), including wizard navigation, luminance guidance, and compatibility hint text.
- **Important symbols/configuration**:
  - PO header defines `Plural-Forms: nplurals=2; plural=(n != 1);`, UTF-8, and KDE bug/report metadata.
  - Context-heavy entries (`msgctxt`) are used for accessibility labels and button semantics.
  - `%1` placeholder appears in luminance strings (`%1cd/m²`) and must stay intact.
- **Dependencies**:
  - KDE i18n/gettext pipeline (`kde-format` markers).
  - Runtime consumers in QML/C++ for HDR calibration UI.
- **Integration role**: Supplies user-facing text for HDR brightness calibration and “Windows HDR apps calibrated” compatibility behavior.
- **Risks**:
  - One translation appears corrupted: `everKonfiguratu...` prefix in a long guidance string.
  - Placeholder and unit formatting (`%1cd/m²`) is sensitive; minor translation edits can break interpolation/readability.
  - Includes obsolete strings (`#~`) indicating churn in calibration UX terminology.
- **Study notes**:
  - Run PO QA (`msgfmt --check`) and placeholder consistency checks against latest POT.
  - Review long instructional strings for accidental editor artifacts and line-wrap merge mistakes.

## `sources/desktop/kscreen/po/eu/kcm_kscreen.po`
- **Purpose**: Main Basque localization for KScreen KCM (display settings module), covering output topology, scaling, HDR/EDR, color management, brightness, and error states.
- **Important symbols/configuration**:
  - Dense use of `msgctxt` disambiguates UI semantics (labels, tooltips, list items, accessibility text).
  - Pluralized rollback countdown uses `msgid/msgid_plural` and two `msgstr[]`.
  - Multiple `%1`-style placeholders in resolutions, rates, percentages, and tooltips.
- **Dependencies**:
  - Backed by `kcm.cpp`, `output_model.cpp`, and many QML components (`OutputPanel.qml`, `Panel.qml`, etc.).
  - KDE formatting layers (`kde-format`, `kde-kuit-format`) with `<nl/>` markup.
- **Integration role**: Primary translation surface for Plasma display configuration UX; this file directly affects most display settings text users see.
- **Risks**:
  - Untranslated entries exist: `Adaptive Backlight Modulation` and its tooltip are empty `msgstr ""`.
  - Potential placeholder regression: some `%1%` entries translated as `%%1`, likely wrong for runtime formatting.
  - PO revision date (2026-02-21) predates POT creation (2026-05-08), so newer strings may be incomplete/stale.
  - Contains `#, fuzzy` obsolete history, signaling past uncertainty in terminology.
- **Study notes**:
  - Prioritize completeness/placeholder audit before release.
  - Validate KUIT tooltip markup survival in translation (`<nl/><nl/>`).
  - Cross-check HDR/EDR/color terms for consistency with `hdrcalibrator.po`.

## `sources/desktop/kscreen/po/eu/kscreen_common.po`
- **Purpose**: Shared/common KScreen Basque strings for display-switch actions and generic output naming.
- **Important symbols/configuration**:
  - Compact command-like strings from `osdaction.cpp` and `utils.cpp`.
  - Contains canonical action labels: external-only, built-in-only, mirror, extend left/right, unchanged.
- **Dependencies**:
  - Consumed by OSD/action logic and utility naming paths in KScreen core.
  - Standard gettext/KDE i18n processing.
- **Integration role**: Provides low-level/common wording reused outside the full KCM, especially in quick display mode switches.
- **Risks**:
  - Translator header mismatch (`xalb@ni.eus` vs `xalba@ni.eus`) may be metadata inconsistency.
  - Old obsolete strings suggest terminology migration; risk of drift between common and newer OSD/applet wording.
- **Study notes**:
  - Compare active strings with current OSD UX to keep action vocabulary consistent.
  - Low volume file; good candidate for strict manual QA pass.

## `sources/desktop/kscreen/po/eu/kscreen_osd.po`
- **Purpose**: Basque localization for KScreen OSD component; currently minimal surface.
- **Important symbols/configuration**:
  - Single active tooltip string from `qml/OsdSelector.qml`.
  - Modern header metadata (2026 translator and tooling).
- **Dependencies**:
  - OSD QML selector UI in KScreen/Plasma.
- **Integration role**: Provides quick-link tooltip for deeper display configuration from OSD.
- **Risks**:
  - Tiny file but translation quality issue: `Configure displays in more detail` translated as `Konfiguratu azalpenak zehatzago` (appears to target “explanations” not “displays”).
- **Study notes**:
  - High leverage fix despite small scope; this string appears in fast-access OSD workflow.

## `sources/desktop/kscreen/po/eu/plasma_applet_org.kde.kscreen.po`
- **Purpose**: Basque localization for Plasma KScreen applet, especially presentation mode status/control and quick access to display settings.
- **Important symbols/configuration**:
  - Includes pluralized enforcement message (`%2 and %1 other application(s)...`).
  - References applet QML files (`main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`).
- **Dependencies**:
  - Plasma applet runtime + KScreen integration.
  - gettext plural handling and argument interpolation.
- **Integration role**: User-facing panel widget text for presentation mode and screen layout shortcuts.
- **Risks**:
  - PO revision date is old (`2022-07-29`) while POT is recent (`2026-05-04`), implying likely untranslated/new strings not yet synchronized.
  - Potential punctuation/style drift (`...` vs typographic ellipsis) relative to newer KDE localization conventions.
- **Study notes**:
  - Rebase this PO against current POT and run completion diff.
  - Verify plural forms and `%1/%2` ordering under real runtime examples.

