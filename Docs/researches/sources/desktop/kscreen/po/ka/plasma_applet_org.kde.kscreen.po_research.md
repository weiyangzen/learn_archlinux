# Research: sources/desktop/kscreen/po/ka/plasma_applet_org.kde.kscreen.po

Source group: `group-010851-67191e6a4cdb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kscreen/po/ka/hdrcalibrator.po`
- **Purpose:** Georgian localization for the HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`) in KScreen.
- **Important symbols/configuration:** Standard PO metadata (`Project-Id-Version`, `Plural-Forms`, translator/team fields), context-tagged UI strings (`@title:window`, `@action:button`, accessibility descriptions), numeric placeholders like `%1cd/m²`.
- **Dependencies:** KDE i18n/gettext pipeline; QML/C++ source keys must match exactly; runtime formatting of `%1`.
- **Integration role:** Supplies translated copy for the HDR wizard steps, luminance prompts, warning text, and compatibility toggle for Windows HDR app calibration assumptions.
- **Risks:** Unit/placeholder integrity (`%1`, `cd/m²`) must remain exact; accessibility strings are easy to overlook; obsolete entries (`#~`) indicate evolving UX text and potential drift.
- **Study notes:** This file is tightly coupled to HDR UX correctness and user safety messaging (brightness fluctuation guidance).

## FILE: `sources/desktop/kscreen/po/ka/kcm_kscreen.po`
- **Purpose:** Main Georgian localization for the KScreen display configuration module (KCM), spanning backend errors and extensive QML settings UI.
- **Important symbols/configuration:** Dense use of `msgctxt` for semantic disambiguation, plural handling for countdown/revert messaging, many `%1` substitutions, KUIT markup (`<nl/>`), and accelerator markers (`&Keep`, `&Revert`, `Enable &HDR`).
- **Dependencies:** `kcm.cpp`, `output_model.cpp`, and multiple QML files (`ui/*.qml`); gettext plural rules; KDE/KUIT rendering behavior.
- **Integration role:** Provides virtually all end-user text for display arrangement, scaling, refresh rate, HDR/EDR, ICC profiles, adaptive sync, DDC/CI brightness, overscan, RGB range, and X11 legacy scaling behavior.
- **Risks:** High regression surface from placeholder/markup mistakes; accelerator collisions or broken mnemonics; terminology consistency across related controls (HDR/EDR/color-resolution); outdated/removed `#~` strings show frequent feature churn.
- **Study notes:** This is the core language surface for KScreen settings and a key file for validating feature completeness after UI/backend changes.

## FILE: `sources/desktop/kscreen/po/ka/kscreen_common.po`
- **Purpose:** Shared Georgian strings used across common KScreen components/actions.
- **Important symbols/configuration:** Compact action labels from `osdaction.cpp` and device naming from `utils.cpp`; includes deprecated historical entries.
- **Dependencies:** Common C++ helpers (`osdaction.cpp`, `utils.cpp`) and any UI that consumes those shared action enums/labels.
- **Integration role:** Normalizes core display-mode action text (external only, built-in only, mirror, extend left/right, unchanged).
- **Risks:** Because these are reused labels, translation inconsistency propagates broadly; semantic mismatch in directionality/action wording can confuse OSD flows.
- **Study notes:** Small file but high reuse impact; good candidate for terminology lock-in across modules.

## FILE: `sources/desktop/kscreen/po/ka/kscreen_osd.po`
- **Purpose:** Georgian localization for KScreen OSD-specific UI.
- **Important symbols/configuration:** Single tooltip string in `qml/OsdSelector.qml` with context `@info:tooltip`.
- **Dependencies:** OSD QML component and KDE translation loading for the OSD package.
- **Integration role:** Provides discoverability text that routes users from quick OSD controls to full display settings.
- **Risks:** Minimal technical risk, but wording quality directly affects feature discoverability.
- **Study notes:** Very narrow scope; changes likely track OSD UX refinements.

## FILE: `sources/desktop/kscreen/po/ka/plasma_applet_org.kde.kscreen.po`
- **Purpose:** Georgian localization for the Plasma KScreen applet, especially presentation mode and quick layout switching.
- **Important symbols/configuration:** Applet metadata strings, presentation-mode status/reason texts, plural forms for “n other applications”, and action label for opening full display settings.
- **Dependencies:** QML applet files (`main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`) and presentation-inhibition backend state.
- **Integration role:** User-facing text in system tray/panel workflow for presentation mode toggling and multi-display quick actions.
- **Risks:** `PO-Revision-Date` (2022-12-01) is much older than `POT-Creation-Date` (2026-05-04), indicating likely translation lag/missing new strings; plural phrasing must align with runtime app-count substitution.
- **Study notes:** Prioritize freshness review here first, since stale applet text impacts day-to-day UX visibility.

