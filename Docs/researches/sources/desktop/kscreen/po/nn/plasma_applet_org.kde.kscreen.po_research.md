# Research: sources/desktop/kscreen/po/nn/plasma_applet_org.kde.kscreen.po

Source group: `group-010858-47d1ec9f54f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kscreen/po/nn/hdrcalibrator.po`
- **Purpose**: Norwegian Nynorsk localization catalog for the HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`) in KScreen/Plasma.
- **Important symbols/config**: Standard PO header fields (`Language: nn`, plural rule `n != 1`, `X-Environment: kde`, `X-Text-Markup: kde4`), plus contextual keys (`@title:window`, `@action:button`, accessibility descriptions).
- **Dependencies**: Bound to source msgids extracted from `hdrcalibrator.cpp` and `Main.qml`; runtime uses KDE i18n lookup (`msgid`/`msgctxt` matching).
- **Integration role**: Supplies end-user text for HDR setup UX (navigation, luminance guidance, Windows-HDR compatibility option, completion/cancel actions).
- **Risks**: Several entries are still untranslated (`msgstr ""`), including explanatory HDR luminance/help text; this leads to English fallback and mixed-language UI.
- **Study notes**: Good accessibility coverage via dedicated accessible-description strings; technical units (`cd/m²`) and placeholder `%1` are present and must remain format-safe in translation.

## FILE: `sources/desktop/kscreen/po/nn/kcm_kscreen.po`
- **Purpose**: Main Nynorsk translation file for the KScreen settings KCM (display config module) and related QML UI.
- **Important symbols/config**: Large set of context-qualified strings (`@label`, `@info:tooltip`, `@option:check`, plural forms), many `%1` placeholders, and KUIT markup (`<nl/>`) in tooltips.
- **Dependencies**: References C++ (`kcm.cpp`, `output_model.cpp`) and many QML components (`ui/main.qml`, `ui/OutputPanel.qml`, etc.); relies on KDE i18n + KUIT rendering behavior.
- **Integration role**: Localizes almost all user-facing display controls: resolution/scale/refresh, HDR/EDR, color profile/accuracy, adaptive sync, DDC/CI brightness, orientation, screen priority, X11 legacy scaling.
- **Risks**: Multiple newer feature strings appear untranslated (empty `msgstr`), especially around color-accuracy tradeoffs, dock-related color-depth fallback, adaptive backlight modulation, DDC/CI/ALS descriptions, EDR tooltip; this likely reflects feature drift vs translation update date.
- **Study notes**: Contains both singular/plural and nuanced technical wording; `%1` and `%1/%2` ordering must be checked carefully to avoid semantic inversion in complex sentences.

## FILE: `sources/desktop/kscreen/po/nn/kscreen_common.po`
- **Purpose**: Shared/common Nynorsk strings for KScreen core actions and utility naming.
- **Important symbols/config**: Small catalog with OSD action labels (`Only use external screen`, `Mirror screens`, etc.) and generic device naming (`Built-in Screen`).
- **Dependencies**: Linked to `osdaction.cpp` and `utils.cpp`; reused by components that trigger display-switch OSD or need canonical built-in display labeling.
- **Integration role**: Provides consistent wording for cross-component screen switching actions, likely used in shortcuts/OSD prompts beyond the settings module.
- **Risks**: Minimal technical risk due to small scope; main risk is terminology consistency drift versus other PO files if style changes are not propagated.
- **Study notes**: Recently revised (2026-05-15), suggesting this shared baseline is relatively current compared with some applet-localized files.

## FILE: `sources/desktop/kscreen/po/nn/plasma_applet_org.kde.kscreen.po`
- **Purpose**: Nynorsk localization for the Plasma KScreen applet (tray/panel UI), especially presentation mode and quick layout selection.
- **Important symbols/config**: Includes pluralized enforcement message with two placeholders (`%1`, `%2`) and context tags clarifying app-enforced presentation mode variants.
- **Dependencies**: Maps to applet QML (`main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`) and the presentation-mode state provider in Plasma.
- **Integration role**: Localizes quick actions/messages outside full KCM: “Configure Display Settings…”, presentation mode toggling, and constraints when only one display is connected.
- **Risks**: PO revision date is old (`2022-01-23`) while POT is recent (`2026-05-04`), indicating likely untranslated new strings and possible outdated terminology.
- **Study notes**: Plural/context handling is non-trivial here; verify placeholder order in `%2 and %1 other application(s)` paths to avoid incorrect agent/count rendering.

