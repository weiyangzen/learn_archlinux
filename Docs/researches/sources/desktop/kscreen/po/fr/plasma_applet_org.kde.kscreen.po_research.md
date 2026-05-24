# Research: sources/desktop/kscreen/po/fr/plasma_applet_org.kde.kscreen.po

Source group: `group-010839-ebcc7f7f9f9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kscreen/po/fr/hdrcalibrator.po`
- **Purpose**: French localization for the HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`) in KScreen.
- **Important symbols/config**:
  - Standard PO metadata (`Language: fr`, `Plural-Forms: nplurals=2; plural=(n > 1);`, Lokalize generator).
  - UI/action contexts like `@title:window`, `@action:button`, accessibility descriptions, and `%1` numeric placeholders (luminance values in `cd/m²`).
  - Contains obsolete (`#~`) prior strings, useful for translation history.
- **Dependencies**: KDE i18n/`kde-format`, QML UI text IDs, runtime substitution of `%1`.
- **Integration role**: Supplies user-facing French text for multi-step HDR calibration, including guidance and warnings.
- **Risks**:
  - Placeholder/unit formatting drift (`%1cd/m²` vs `%1 cd / m²`) could become inconsistent with source expectations.
  - Obsolete strings indicate fast-evolving HDR UX; translations may lag behavior changes.
- **Study notes**:
  - Check consistency of HDR terminology (“calibration” vs “étalonnage”) and punctuation style.
  - Verify accessibility strings remain aligned with button behavior after QML changes.

## `sources/desktop/kscreen/po/fr/kcm_kscreen.po`
- **Purpose**: Main French localization for the Display Configuration KCM (core display settings UI and logic).
- **Important symbols/config**:
  - Large coverage across `kcm.cpp`, `output_model.cpp`, and many QML panels (`OutputPanel.qml`, `Panel.qml`, etc.).
  - Heavy use of contexts for UI semantics and tooltips; many `%1` placeholders, plural forms, and KUIT markup (`<nl/>`).
  - Includes modern features: HDR/EDR, ICC profiles, adaptive sync/backlight, DDC/CI, color resolution, overscan, scaling/X11 behavior.
- **Dependencies**:
  - KDE translation stack (`kde-format`, `kde-kuit-format`), KCM QML components, backend model strings from C++.
  - Correct handling of pluralization and runtime argument insertion.
- **Integration role**: Primary language pack for the full display settings control module; directly affects usability and safety confirmations (apply/revert, warnings).
- **Risks**:
  - High placeholder density increases risk of `%1/%2` mismatch during source updates.
  - Translation quality issues visible in current text (e.g., duplicated clause in one tooltip and punctuation duplication), suggesting possible regressions.
  - One pluralized countdown translation appears grammatically identical in singular/plural, which may be stylistically incorrect in French.
- **Study notes**:
  - Prioritize QA on safety/confirmation strings and technical tooltips.
  - Audit legacy `#~` blocks to track removed features and terminology drift over time.

## `sources/desktop/kscreen/po/fr/kscreen_common.po`
- **Purpose**: Shared French strings used by common KScreen components (OSD actions and utility naming).
- **Important symbols/config**:
  - Small set of action labels from `osdaction.cpp` and `utils.cpp`.
  - Includes obsolete historical strings (`#~`) for old action names.
- **Dependencies**: Common KScreen C++ modules and KDE i18n runtime.
- **Integration role**: Provides consistent French wording for quick display-mode switching actions across modules.
- **Risks**:
  - Because this file is shared/common, wording changes can have broad UX impact across OSD and related entry points.
- **Study notes**:
  - Keep terminology synchronized with KCM/app labels (“mirror”, “extend”, “built-in screen”) to avoid cross-surface inconsistency.

## `sources/desktop/kscreen/po/fr/kscreen_osd.po`
- **Purpose**: French localization for KScreen OSD-specific UI text.
- **Important symbols/config**:
  - Minimal file with one tooltip string (`qml/OsdSelector.qml`).
  - Standard PO metadata and plural config present despite low string count.
- **Dependencies**: OSD QML component and KDE i18n loader.
- **Integration role**: Localizes the “configure in more detail” affordance from OSD to full settings.
- **Risks**:
  - Very small catalogs are easy to overlook during updates; missing future strings may go unnoticed.
- **Study notes**:
  - Monitor POT updates to ensure this file grows in lockstep with OSD feature additions.

## `sources/desktop/kscreen/po/fr/plasma_applet_org.kde.kscreen.po`
- **Purpose**: French localization for the Plasma KScreen applet (including presentation mode and layout shortcuts).
- **Important symbols/config**:
  - Strings from `main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`.
  - Pluralized enforcement message with `%1/%2` placeholders.
  - Metadata shows `POT-Creation-Date: 2026-05-04` but `PO-Revision-Date: 2021-11-11`.
- **Dependencies**: Plasma applet QML, KDE i18n plural/placeholder resolution.
- **Integration role**: Localizes tray/applet interactions for quick display and presentation controls.
- **Risks**:
  - **Staleness risk is high** due to old PO revision date versus newer POT date; likely untranslated or outdated entries in real catalog lifecycle.
  - Placeholder/plural strings in presentation enforcement are user-visible and easy to break if source changes.
- **Study notes**:
  - Run freshness and completeness checks first (msgmerge status, untranslated/fuzzy counts).
  - Validate presentation-mode reason strings for natural French under singular/plural paths.

