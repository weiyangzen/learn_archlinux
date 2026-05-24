# Research: sources/desktop/kscreen/po/ca@valencia/plasma_applet_org.kde.kscreen.po

Source group: `group-010828-6f67629a07da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kscreen/po/ca@valencia/hdrcalibrator.po`

- **Purpose:** Catalan (Valencian) localization for the standalone HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`), including wizard navigation and luminance guidance text.
- **Important symbols/configuration:** Header metadata (`Language: ca@valencia`, plural rule `n != 1`, `POT-Creation-Date: 2026-05-07`), accessibility contexts (`@info accessible description`), and `%1` interpolation for luminance limits (`%1cd/m²`).
- **Dependencies:** gettext/PO tooling, KDE i18n context markers (`kde-format`, `msgctxt`), and runtime strings emitted by QML/C++ sources.
- **Integration role:** Supplies user-visible text for HDR setup UX, especially safety/performance guidance around maximum average brightness and Windows HDR calibration compatibility toggle.
- **Risks:** Unit spacing inconsistency appears in source keys (`%1cd/m²` vs translated `%1 cd/m²` in some lines); translator must preserve placeholders exactly. Long instructional strings are sensitive to truncation in UI.
- **Study notes:** Good file to map HDR calibration state machine text-by-text (Next/Cancel/Done, slider instructions, optional Windows calibration assumption).

## `sources/desktop/kscreen/po/ca@valencia/kcm_kscreen.po`

- **Purpose:** Main Catalan (Valencian) localization for KScreen KCM (display settings module), covering backend errors, per-output controls, global scaling, HDR/EDR, color management, brightness, and layout editing.
- **Important symbols/configuration:** Dense use of contexts (`@label`, `@info`, `@option:check`), plurals (`Will revert ... second(s)`), formatted values (`%1%`, `%1 × %2`, `%1 Hz`), and KUIT markup (`<nl/>`) in tooltips.
- **Dependencies:** QML files under `ui/` and C++ models (`kcm.cpp`, `output_model.cpp`) provide keys; translation correctness depends on preserving placeholders, markup, accelerator markers (`X-Accelerator-Marker: &`), and context-specific wording.
- **Integration role:** This is the primary localization surface for display configuration UX in Plasma System Settings; it carries most feature discoverability text and warnings.
- **Risks:** Very high regression risk from placeholder or markup breakage due to many interpolated/tooltipped strings. Terminology consistency is critical across related features (HDR, adaptive sync, RGB range, ICC, scaling modes). Accessibility descriptions must remain semantically accurate.
- **Study notes:** Use this file to reconstruct KCM feature matrix and expected constraints/messages (apply/revert flow, unsupported gaps, backend missing, performance-vs-accuracy tradeoffs).

## `sources/desktop/kscreen/po/ca@valencia/kscreen_common.po`

- **Purpose:** Shared Catalan (Valencian) strings for common KScreen actions and labels used outside the full KCM (e.g., display switching actions, generic built-in screen label).
- **Important symbols/configuration:** Minimal action set from `osdaction.cpp` and one label from `utils.cpp`; includes topology actions (external-only, built-in-only, mirror, extend left/right, unchanged).
- **Dependencies:** Common C++ helpers (`osdaction.cpp`, `utils.cpp`) and any UI consuming those shared enums/texts.
- **Integration role:** Provides canonical wording for quick-switch display modes, likely reused by OSD and shortcuts-driven flows.
- **Risks:** Small file but high UX impact: incorrect directional wording (left/right) can mislead users during multi-display setup.
- **Study notes:** Good baseline glossary source for cross-file consistency of “built-in screen” and display mode verbs.

## `sources/desktop/kscreen/po/ca@valencia/kscreen_osd.po`

- **Purpose:** Catalan (Valencian) localization for OSD module text; this snippet shows a tooltip for opening detailed display configuration.
- **Important symbols/configuration:** Single contextual tooltip string from `qml/OsdSelector.qml:108`; standard PO metadata with `POT-Creation-Date: 2025-12-22`.
- **Dependencies:** OSD QML selector component and gettext lookup via KDE i18n.
- **Integration role:** Bridges lightweight OSD controls to full settings UI by clarifying the “more detail” action.
- **Risks:** Low technical complexity, but wording quality matters because this is a navigation hint in an ephemeral OSD context.
- **Study notes:** Tiny file; likely part of a split-domain localization strategy (`kscreen_common` + `kscreen_osd` + KCM/app-specific domains).

## `sources/desktop/kscreen/po/ca@valencia/plasma_applet_org.kde.kscreen.po`

- **Purpose:** Catalan (Valencian) localization for the Plasma KScreen applet, especially presentation mode and quick access to display settings/layout.
- **Important symbols/configuration:** Pluralized enforcement messages with two placeholders (`%2 and %1 other application(s)`), applet actions (`Configure Display Settings…`), and explanatory warning about preventing automatic screen/computer power-off.
- **Dependencies:** Applet QML files (`main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`) and runtime app/activity sources that enforce presentation mode.
- **Integration role:** User-facing quick-control surface in Plasma panel; communicates who/what is forcing presentation mode and when layout options are available.
- **Risks:** Metadata suggests possible staleness (`PO-Revision-Date: 2022-02-04` vs `POT-Creation-Date: 2026-05-04`), implying potential untranslated/fuzzy entries outside snippet. Placeholder order in plural/context strings is easy to break.
- **Study notes:** Prioritize diffing this PO against current POT to identify missing modern strings; this file is likely behind compared with other ca@valencia KScreen domains.

