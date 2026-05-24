# Research: sources/desktop/kscreen/po/nl/plasma_applet_org.kde.kscreen.po

Source group: `group-010857-a1a679b360ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kscreen/po/nl/hdrcalibrator.po`
- **Purpose:** Dutch localization for the HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`) in KScreen.
- **Important symbols/configuration:** Standard PO header (`Language: nl`, plural rule `n != 1`, `POT-Creation-Date: 2026-05-07`), KDE contexts (`@title:window`, `@action:button`, accessibility descriptions), runtime placeholders like `%1cd/m²`.
- **Dependencies:** Gettext PO pipeline, KDE i18n (`kde-format`), QML/C++ source string extraction.
- **Integration role:** Provides end-user text for HDR brightness calibration steps, warnings, and compatibility option for Windows HDR app calibration behavior.
- **Risks:** Unit formatting and placeholder integrity (`%1cd/m²`) must stay exact; accessibility strings must remain semantically aligned with buttons; obsolete `#~` entries indicate recently changed UX text and possible terminology drift.
- **Study notes:** This file captures HDR-specific UX language (maximum luminance, paper white, calibration completion), useful for tracking KScreen HDR feature evolution.

## `sources/desktop/kscreen/po/nl/kcm_kscreen.po`
- **Purpose:** Main Dutch translation catalog for the KScreen KCM (display settings module), covering backend errors, display arrangement, scaling, HDR/EDR, color management, brightness, and panel controls.
- **Important symbols/configuration:** Large cross-file message map (`kcm.cpp`, `output_model.cpp`, many `ui/*.qml`), plural forms, many `msgctxt` entries for UI semantics/tooltips, dynamic placeholders `%1..%4`, and many `%`-formatted slider values.
- **Dependencies:** KCM backend/state model (`kcm.cpp`, `output_model.cpp`), QML UI layer, KDE i18n with KUIT formatting (`<nl/>`), runtime device capability checks (HDR, adaptive sync, dock limitations, DDC/CI).
- **Integration role:** Supplies nearly all visible strings in Display Configuration UI and error/revert dialogs; tightly coupled to feature availability and per-output capability presentation.
- **Risks:** High placeholder/context density increases regression risk (wrong variable order, singular/plural issues); terminology consistency across related controls (HDR, color accuracy, color resolution) is critical; old `#~` messages show active feature churn, so stale translations are possible after upstream UI changes.
- **Study notes:** Best single file to understand KScreen feature surface and settings taxonomy in Plasma; also useful for spotting policy messages (performance tradeoffs, Wayland/X11 behavior, driver limitations).

## `sources/desktop/kscreen/po/nl/kscreen_common.po`
- **Purpose:** Shared Dutch strings for common KScreen actions, especially screen switching/mirroring OSD actions.
- **Important symbols/configuration:** Compact catalog with action labels from `osdaction.cpp` and device naming from `utils.cpp`; includes obsolete historical strings.
- **Dependencies:** Common KScreen action layer used by UI/OSD components, gettext/KDE formatting.
- **Integration role:** Centralizes short action phrases reused where quick display-mode switching is exposed.
- **Risks:** Because strings are short and action-oriented, minor translation ambiguity can cause behavioral misunderstanding (e.g., “leave unchanged” vs explicit mode switches).
- **Study notes:** Good reference for canonical verbs/nouns used in screen mode switching across the project.

## `sources/desktop/kscreen/po/nl/kscreen_osd.po`
- **Purpose:** Dutch localization for KScreen OSD-specific prompt(s).
- **Important symbols/configuration:** Minimal file; single tooltip from `qml/OsdSelector.qml`.
- **Dependencies:** OSD QML component, KDE i18n catalog loading.
- **Integration role:** Provides discoverability text linking OSD quick controls to full display configuration UI.
- **Risks:** Very small catalog means missing updates are easy to overlook; context (`@info:tooltip`) must remain precise.
- **Study notes:** Indicates OSD delegates advanced settings to the full KCM rather than duplicating controls.

## `sources/desktop/kscreen/po/nl/plasma_applet_org.kde.kscreen.po`
- **Purpose:** Dutch translations for the Plasma KScreen applet, especially presentation mode and quick screen layout actions.
- **Important symbols/configuration:** PO header shows mismatch risk: `POT-Creation-Date: 2026-05-04` but `PO-Revision-Date: 2021-11-10`; pluralized enforcement message with `%1/%2` ordering.
- **Dependencies:** Applet QML files (`main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`), Plasma presentation-mode state providers, KDE i18n.
- **Integration role:** User-facing text in system tray applet for toggling presentation mode, showing enforcing apps, and opening display settings.
- **Risks:** Likely stale localization due to old revision date vs newer template date; placeholder ordering in plural/context-rich strings is sensitive; app-enforced presentation mode messages can become misleading if untranslated newer source strings exist.
- **Study notes:** This file is a likely priority for l10n refresh audits compared with other NL KScreen catalogs that have 2025–2026 revision dates.

