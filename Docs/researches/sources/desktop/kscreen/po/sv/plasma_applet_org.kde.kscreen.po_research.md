# Research: sources/desktop/kscreen/po/sv/plasma_applet_org.kde.kscreen.po

Source group: `group-010872-82e3a974a24c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kscreen/po/sv/hdrcalibrator.po`

- **Purpose:** Swedish localization for the HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`), covering wizard navigation, luminance instructions, accessibility text, and completion messaging.
- **Important symbols/configuration:** PO header metadata (`POT-Creation-Date: 2026-05-07`, `PO-Revision-Date: 2026-01-23`), placeholders like `%1cd/m²`, context tags (`@title:window`, `@action:button`), and `#, fuzzy` markers on updated HDR guidance strings.
- **Dependencies:** KDE i18n/gettext pipeline, QML/C++ source keys, and runtime substitution for `%1` numeric luminance values.
- **Integration role:** Supplies translated UI strings specifically for HDR calibration UX invoked from display settings.
- **Risks:** Fuzzy entries may be outdated/unreviewed; typography differences (curly quotes vs ASCII quotes) can drift from source intent; placeholder spacing consistency (`%1cd/m²` vs `%1 cd/m²`) must match source formatting expectations.
- **Study notes:** Includes obsolete (`#~`) prior wording, useful for tracking semantic changes (e.g., “maximum average brightness” wording evolution).

## FILE: `sources/desktop/kscreen/po/sv/kcm_kscreen.po`

- **Purpose:** Main Swedish localization for the KScreen KCM (display configuration module), including output management, scaling, HDR/EDR, color controls, orientation, accessibility labels, and error/revert flows.
- **Important symbols/configuration:** Extensive `msgctxt` usage for UI semantics, plural forms (`nplurals=2`), dynamic placeholders (`%1`, `%2`, `%1%`, `%1 × %2`), and mixed tooltip formats including `kde-kuit-format` with `<nl/>`.
- **Dependencies:** `kcm.cpp`, `output_model.cpp`, and multiple QML files (`ui/main.qml`, `ui/OutputPanel.qml`, etc.); depends on KDE formatting/context-aware translation extraction.
- **Integration role:** Core locale layer for nearly all visible strings in Plasma display settings, including advanced modern controls (HDR calibration launch, adaptive sync, color accuracy tradeoffs, DDC/CI, ambient light adaptation).
- **Risks:** Some entries are untranslated (`msgstr ""`, e.g., certain new tooltips/labels), which can cause fallback to English; long technical tooltips are high-risk for semantic drift; many placeholders and percent-format strings increase interpolation error risk.
- **Study notes:** Large `#~` obsolete block provides historical feature/deprecation trail (X11-era behaviors, older warnings, removed options), useful for understanding UI evolution.

## FILE: `sources/desktop/kscreen/po/sv/kscreen_common.po`

- **Purpose:** Shared Swedish strings for common KScreen actions, especially display-switch OSD actions and generic naming.
- **Important symbols/configuration:** Compact key set from `osdaction.cpp` and `utils.cpp`; action labels for external-only, internal-only, mirror, extend left/right, unchanged.
- **Dependencies:** Common KScreen runtime components that show quick-switch/OSD UI text.
- **Integration role:** Reused translation surface for display-toggle workflows outside the full settings KCM.
- **Risks:** Small file but user-facing action wording must stay precise to avoid wrong user choices; obsolete strings indicate behavior/name changes that may confuse translators if reintroduced.
- **Study notes:** Revision cadence is older than latest source creation window in other files, so consistency checks across modules are worth doing.

## FILE: `sources/desktop/kscreen/po/sv/plasma_applet_org.kde.kscreen.po`

- **Purpose:** Swedish localization for the Plasma KScreen applet, mainly presentation mode and quick access to display settings/layout.
- **Important symbols/configuration:** Applet/QML keys (`main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`), pluralized enforcement messages with `%1/%2`, and app-provided reason string support.
- **Dependencies:** Plasma applet frontend and i18n runtime for plural handling and injected app names/reasons.
- **Integration role:** Locale text layer for tray/widget-level display controls, complementary to full KCM.
- **Risks:** `PO-Revision-Date` is old (`2021-11-10`) while `POT-Creation-Date` is `2026-05-04`, suggesting probable untranslated drift/new keys; older generator/version metadata may correlate with stale terminology.
- **Study notes:** Focus review on plural/enforcement strings and any newly added applet keys since 2021 to prevent mixed-language UI in current Plasma builds.

