# Research: sources/desktop/kscreen/po/ca/plasma_applet_org.kde.kscreen.po

Source group: `group-010827-c8f85fe73471`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kscreen/po/ca/hdrcalibrator.po`
- Purpose: Catalan localization for the HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`) in KScreen.
- Important symbols/configuration: `msgctxt` is heavily used for UI semantics (`@title:window`, `@action:button`, accessibility descriptions); numeric placeholders like `%1cd/m²`; plural policy is `nplurals=2; plural=n != 1;`.
- Dependencies: GNU gettext PO format, KDE i18n tooling (`kde-format`), source string keys from QML/C++.
- Integration role: Supplies runtime UI text for HDR wizard steps (max luminance, paper white, Windows HDR compatibility option, Done/Cancel flow).
- Risks: Placeholder formatting consistency is sensitive (`%1cd/m²` vs rendered spacing in translation); accessibility strings must stay aligned with button actions; commented obsolete strings indicate recent UX wording shifts that can drift across locales.
- Study notes: Header dates show active maintenance in 2026; verify whether unit formatting conventions are consistent across related locales/components.

## `sources/desktop/kscreen/po/ca/kcm_kscreen.po`
- Purpose: Main Catalan translation catalog for the KScreen Settings KCM (display configuration module).
- Important symbols/configuration: Broad coverage of `kcm.cpp`, `output_model.cpp`, and many QML files (`ui/main.qml`, `ui/OutputPanel.qml`, etc.); extensive `%1` placeholders, pluralized countdown message, and many context-qualified strings (`@info`, `@label:listbox`, `@option:check`).
- Dependencies: KDE Plasma display stack strings from backend/model/QML layers; gettext plural handling; KUIT text fragments (`<nl/>`) embedded in tooltips.
- Integration role: Localizes nearly all display-management UX: identify screens, arrangement, scaling, refresh, adaptive sync, HDR/EDR, ICC profiles, brightness/DDC/CI, tearing behavior, and restart prompts.
- Risks: High regression surface from many dynamic placeholders and domain-specific terminology; tooltip text with KUIT markup can break presentation if malformed; performance/accuracy option labels must stay semantically precise to avoid user misconfiguration.
- Study notes: `PO-Revision-Date` closely matches `POT-Creation-Date` (both 2026-05-08), suggesting freshness; includes obsolete prior strings, useful for tracking feature evolution (e.g., HDR/ICC compatibility wording changes).

## `sources/desktop/kscreen/po/ca/kscreen_common.po`
- Purpose: Shared Catalan strings for common KScreen actions and labels (notably OSD action names).
- Important symbols/configuration: Compact set mapped to `osdaction.cpp` and `utils.cpp`; includes canonical mode labels (external only, built-in only, mirror, extend left/right, unchanged).
- Dependencies: Common code paths reused by OSD and possibly other display-switch entry points.
- Integration role: Provides baseline action vocabulary used in quick display mode switching and built-in screen naming.
- Risks: Small file but high UX impact because these are core mode labels; stale terminology could confuse quick-switch behavior.
- Study notes: Last revised mid-2025 while POT is late-2025, so check for missing newer msgids not shown in this excerpt.

## `sources/desktop/kscreen/po/ca/kscreen_osd.po`
- Purpose: Catalan localization for KScreen OSD-specific UI.
- Important symbols/configuration: Currently contains a tooltip from `qml/OsdSelector.qml` (“configure displays in more detail”).
- Dependencies: QML OSD selector component and KDE i18n runtime.
- Integration role: Bridges quick OSD interactions to full display settings entry point with localized guidance.
- Risks: Very small catalog means additions can be easy to miss if template grows; OSD text is short but context-critical.
- Study notes: POT and PO dates both 2025-12-22 indicate this file appears up to date at the captured point.

## `sources/desktop/kscreen/po/ca/plasma_applet_org.kde.kscreen.po`
- Purpose: Catalan translation for the Plasma KScreen applet (presentation mode + screen layout controls).
- Important symbols/configuration: Strings from `main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`; includes pluralized enforcement message with `%1/%2` placeholders and context annotations.
- Dependencies: Plasma applet QML components, presentation-mode integration, gettext plural/context handling.
- Integration role: Localizes tray/applet UX for enabling presentation mode, explaining power behavior, and opening display settings/layout selection.
- Risks: `PO-Revision-Date` is 2022-02-04 while `POT-Creation-Date` is 2026-05-04, indicating likely outdated translation coverage and potential missing/untranslated newer strings.
- Study notes: Prioritize this file for freshness audit (`msgmerge` status, untranslated/fuzzy entries) before relying on locale completeness.

