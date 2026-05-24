# Research: sources/desktop/kscreen/po/ar/plasma_applet_org.kde.kscreen.po

Source group: `group-010822-c78681d3ec71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kscreen/po/ar/hdrcalibrator.po`

- **Purpose**: Arabic localization catalog for the HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`) in KScreen.
- **Important symbols/config**:
  - Header declares `Language: ar`, `Plural-Forms: nplurals=6 ...` (Arabic plural system).
  - Uses `msgctxt` for UI semantics (`@title:window`, `@action:button`, accessibility descriptions).
  - Runtime placeholders like `%1` in luminance strings (`%1cd/m²`) must remain intact.
  - Contains obsolete entries (`#~`) indicating recently changed UX wording.
- **Dependencies**:
  - KDE i18n extraction/lookup (`kde-format`), QML string IDs from `Main.qml`.
  - Text includes typography-sensitive units and punctuation (Arabic + Latin symbols).
- **Integration role**:
  - Drives all Arabic text for multi-step HDR calibration, including warnings, button labels, and compatibility note for Windows HDR apps.
- **Risks**:
  - Unit formatting risk (`%1cd/m²` vs spacing) can affect readability/consistency.
  - Obsolete strings suggest active UX churn; untranslated future additions are likely if sync lags.
  - Accessibility strings must stay semantically aligned with controls.
- **Study notes**:
  - Verify terminology consistency for HDR terms (luminance, paper white, calibration) across all KScreen PO files.
  - Regression-check placeholder order and punctuation whenever source strings change.

## `sources/desktop/kscreen/po/ar/kcm_kscreen.po`

- **Purpose**: Main Arabic localization file for the KScreen display configuration module (KCM), covering backend errors and extensive QML UI.
- **Important symbols/config**:
  - Large coverage across `kcm.cpp`, `output_model.cpp`, and many `ui/*.qml` files.
  - Multiple context-heavy strings (`@info`, `@label:listbox`, tooltips with `kde-kuit-format` and `<nl/>` markup).
  - Extensive `%1/%2/%3` placeholder usage for dimensions, rates, percentages, and dynamic status.
  - Pluralized countdown message uses all 6 Arabic plural forms.
  - Includes many obsolete (`#~`) historical strings documenting feature evolution.
- **Dependencies**:
  - KScreen backend state/errors, output model formatting, Plasma/QML UI.
  - KDE markup handling (`kde-format`, `kde-kuit-format`) and accelerator markers (`&Keep`, `&Revert`, `Enable &HDR`).
- **Integration role**:
  - Primary Arabic UX layer for display management: arrangement, scale, refresh, HDR/EDR, color pipeline, overscan/RGB range, brightness controls, X11 legacy scaling policy, and revert-confirmation flow.
- **Risks**:
  - High placeholder density increases breakage risk if parameters are reordered or dropped.
  - Mixed technical terminology (HDR, ICC, DDC/CI, EDR) can drift without glossary governance.
  - Old `PO-Revision-Date`/large obsolete block indicates potential mismatch with latest source behavior.
  - Tooltip markup (`<nl/>`) must remain valid or UI text rendering degrades.
- **Study notes**:
  - Prioritize QA on safety-critical strings: revert timer, apply failure reasons, and “all displays disabled” constraints.
  - Build a term map for color-management and HDR phrases to keep consistency across KCM and calibrator.
  - Check accelerator collisions in Arabic for `&`-marked actions.

## `sources/desktop/kscreen/po/ar/kscreen_common.po`

- **Purpose**: Shared Arabic strings used by common KScreen components (notably OSD actions and generic labels).
- **Important symbols/config**:
  - Small catalog with action labels from `osdaction.cpp` and generic display naming from `utils.cpp`.
  - Includes obsolete legacy action names showing naming transition history.
- **Dependencies**:
  - OSD action logic and utility naming in common code paths.
  - KDE i18n runtime lookup for reusable action text.
- **Integration role**:
  - Provides canonical Arabic labels for quick display-mode switching (external only, built-in only, mirror, extend left/right, unchanged).
- **Risks**:
  - Because these are shared/common strings, translation inconsistencies propagate to multiple UIs.
  - Directional wording (left/right extension) must stay unambiguous in RTL context.
- **Study notes**:
  - Cross-check these terms against KCM/appet text to avoid near-duplicate wording for the same action.
  - Keep obsolete entries reviewed; they are useful for migration history but can hide terminology drift.

## `sources/desktop/kscreen/po/ar/kscreen_osd.po`

- **Purpose**: Arabic localization for KScreen OSD-specific UI.
- **Important symbols/config**:
  - Minimal file: one tooltip in `qml/OsdSelector.qml`.
  - Standard Arabic plural header exists even though no pluralized active string is present.
- **Dependencies**:
  - OSD selector QML component and KDE translation domain loading.
- **Integration role**:
  - Supplies the “configure in more detail” affordance text linking OSD quick controls to full display settings.
- **Risks**:
  - Very small catalogs are easy to overlook in sync updates; missing future strings can silently degrade Arabic OSD UX.
- **Study notes**:
  - Track this file whenever OSD selector gains options; coverage gaps will be noticeable due to tiny baseline.

## `sources/desktop/kscreen/po/ar/plasma_applet_org.kde.kscreen.po`

- **Purpose**: Arabic localization for the Plasma KScreen applet (panel widget), especially presentation mode and quick layout controls.
- **Important symbols/config**:
  - Strings from `main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`.
  - Includes pluralized enforcement message with `%1/%2` app-count/app-name placeholders.
  - `PO-Revision-Date` is old (`2021-12-18`) relative to `POT-Creation-Date` (`2026-05-04`), signaling likely stale translation state.
- **Dependencies**:
  - Plasma applet QML runtime and presentation-mode state provider.
  - KDE plural-resolution and context handling for app-enforced mode messages.
- **Integration role**:
  - User-facing quick controls: open display settings, toggle presentation mode, and explain multi-display layout constraints.
- **Risks**:
  - Stale revision date suggests untranslated/newly changed strings may exist outside this excerpt.
  - Arabic plural grammar in enforcement strings is complex; mistakes are easy in mixed `%1/%2` templates.
- **Study notes**:
  - Audit applet catalog freshness first (date gap is a clear maintenance signal).
  - Validate wording around “presentation mode enforcement” because it affects power/sleep expectations and user trust.

