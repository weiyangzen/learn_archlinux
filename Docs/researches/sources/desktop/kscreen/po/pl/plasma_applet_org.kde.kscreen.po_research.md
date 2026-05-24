# Research: sources/desktop/kscreen/po/pl/plasma_applet_org.kde.kscreen.po

Source group: `group-010860-6e29dae0db14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kscreen/po/pl/hdrcalibrator.po`

- **Purpose:** Polish localization for the HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`) in KScreen.
- **Important symbols/configuration:** Standard PO header, Polish plural rule (`nplurals=3`), translator metadata, UI contexts (`@title:window`, `@action:button`, accessibility descriptions), runtime placeholders like `%1cd/m²`.
- **Dependencies:** KDE i18n/gettext pipeline, QML/C++ source string extraction, Lokalize workflow.
- **Integration role:** Supplies user-facing strings for multi-step HDR calibration (next/cancel/done, brightness guidance, Windows-HDR compatibility option).
- **Risks:** Two active entries are marked `#, fuzzy`, so wording may be outdated or semantically drifted after source-string edits; long instructional strings with `%1` and line breaks are error-prone.
- **Study notes:** Validate fuzzy entries first, then check consistency of HDR terminology and luminance phrasing across KScreen modules.

## `sources/desktop/kscreen/po/pl/kcm_kscreen.po`

- **Purpose:** Main Polish translation catalog for the KScreen settings module (KCM), including backend errors and most display-setting UI.
- **Important symbols/configuration:** Very large message surface across `kcm.cpp`, `output_model.cpp`, many QML files; pluralized confirmations; many tooltips with `<nl/>`; placeholders `%1..%4`; accessibility contexts.
- **Dependencies:** KCM backend + QML frontend string IDs, KDE KI18n context handling, gettext plural forms, UI behavior tied to backend capabilities (HDR, ICC, DDC/CI, adaptive sync, EDR).
- **Integration role:** Core localization layer for display configuration UX: arrangement, scaling, refresh, color pipeline, HDR/EDR controls, brightness automation, and recovery dialogs.
- **Risks:** High regression surface from frequent upstream UI churn; placeholder/context mismatches can break clarity; mixed legacy/new terminology can cause inconsistency; obsolete `#~` history suggests ongoing feature rename churn.
- **Study notes:** Prioritize checks for placeholder integrity and context-sensitive terms (`Primary`, `Automatic`, HDR/EDR labels), plus consistency between tooltip claims and technical behavior wording.

## `sources/desktop/kscreen/po/pl/kscreen_common.po`

- **Purpose:** Shared Polish strings for common KScreen actions, especially display-switch OSD actions.
- **Important symbols/configuration:** Small catalog keyed from `osdaction.cpp` and `utils.cpp`; concise imperative labels; one generic device-name string (“Built-in Screen”).
- **Dependencies:** Display-switch action codepaths and OSD presentation logic using these canonical action labels.
- **Integration role:** Provides stable baseline wording reused across components for quick display mode switching.
- **Risks:** Short strings are highly visible in OSD; subtle wording differences can confuse mode semantics (mirror vs extend left/right).
- **Study notes:** Keep terminology aligned with KCM and applet labels so users see consistent action names across settings and OSD.

## `sources/desktop/kscreen/po/pl/kscreen_osd.po`

- **Purpose:** Polish translation for dedicated KScreen OSD UI text.
- **Important symbols/configuration:** Minimal catalog; one tooltip in `qml/OsdSelector.qml`.
- **Dependencies:** OSD QML component loading this catalog domain.
- **Integration role:** Adds contextual help entry-point from quick OSD into full display configuration.
- **Risks:** Tiny file but critical discoverability text; inconsistency with KCM wording can reduce navigation clarity.
- **Study notes:** Verify phrase parity with applet/KCM “configure display settings” wording.

## `sources/desktop/kscreen/po/pl/plasma_applet_org.kde.kscreen.po`

- **Purpose:** Polish localization for the Plasma KScreen applet (tray/popup), especially presentation mode and layout quick actions.
- **Important symbols/configuration:** Older translation metadata (`PO-Revision-Date: 2021-11-13`) against recent POT date (2026-05-04); pluralized enforcement message with `%1/%2`; strings from `main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`.
- **Dependencies:** Plasma applet QML, presentation-mode state providers, KI18n plural/context handling.
- **Integration role:** User-facing quick controls outside KCM: presentation mode toggle/status and shortcut to display settings/layout.
- **Risks:** Stale revision date suggests potential linguistic aging or untranslated newer nuances; plural/app-name interpolation is sensitive to variable ordering.
- **Study notes:** Re-review this file for modern terminology/punctuation consistency and confirm plural forms render naturally with dynamic app names.

