# Research: sources/desktop/kscreen/po/fi/plasma_applet_org.kde.kscreen.po

Source group: `group-010838-da622c5c2a91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kscreen/po/fi/hdrcalibrator.po`

- **Purpose:** Finnish localization for the HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`) in KScreen.
- **Important symbols/config:** PO header metadata (`POT-Creation-Date: 2026-05-07`), plural rule `nplurals=2`, translator metadata, many UI/action contexts (`@title:window`, `@action:button`, accessibility descriptions), and runtime placeholders like `%1cd/m²`.
- **Dependencies:** Source strings from `Main.qml` and `hdrcalibrator.cpp`; KDE i18n tooling (`kde-format`), Lokalize workflow.
- **Integration role:** Supplies end-user Finnish copy for HDR calibration steps, including calibration guidance, completion/cancel actions, and compatibility option for Windows HDR app calibration.
- **Risks:** Contains `fuzzy` entries and empty `msgstr` for newer strings (e.g., “Maximum luminance…”, “Reference luminance…”, Windows HDR checkbox/help), so shipped UI may fall back to English or partially outdated phrasing; placeholder spacing consistency (`%1cd/m²` vs `%1 cd/m²`) needs care.
- **Study notes:** Compare fuzzy entries against updated source text (quote style and sentence split changed); verify accessibility string for “Done” now maps to “Finish the calibration process” instead of cancel semantics.

## `sources/desktop/kscreen/po/fi/kcm_kscreen.po`

- **Purpose:** Main Finnish translation catalog for the KScreen display configuration module (KCM), covering C++ errors/status and extensive QML UI.
- **Important symbols/config:** Header shows active maintenance (`PO-Revision-Date: 2026-01-05`), plural handling, rich `msgctxt` usage, many parameterized strings (`%1`, `%2`, `%1%`, `%1 × %2`), and tooltip text with KUIT markup (`<nl/>`).
- **Dependencies:** `kcm.cpp`, `output_model.cpp`, and multiple `ui/*.qml` components (OutputPanel, Panel, Orientation, etc.); relies on KDE formatting/context systems.
- **Integration role:** Provides virtually all Finnish text for monitor setup UX: topology, resolution/refresh, HDR/EDR, color management (ICC/built-in), scaling, adaptive sync/backlight, brightness/DDC-CI, and apply/revert flows.
- **Risks:** A few untranslated current strings remain empty (e.g., HDR calibration availability tooltip, adaptive backlight modulation label/tooltip). Historical obsolete/fuzzy entries indicate ongoing terminology churn; long warning string near global scale appears semantically overloaded in Finnish and may require QA for readability.
- **Study notes:** High-value QA targets are parameterized hardware terms (HDR/EDR/ICC/DDC-CI), plural countdown revert message, and context-sensitive labels shared with different semantic scopes (“Automatic”, “None”, percentages).

## `sources/desktop/kscreen/po/fi/kscreen_common.po`

- **Purpose:** Shared Finnish strings for common KScreen actions, especially display-switch OSD actions.
- **Important symbols/config:** Minimal catalog with direct action phrases (“Only use external screen”, “Mirror screens”, “Leave unchanged”), plus utility naming (“Built-in Screen”).
- **Dependencies:** Referenced from `osdaction.cpp` and `utils.cpp`.
- **Integration role:** Centralizes reusable display-layout action labels likely consumed by OSD and shortcut-triggered display switching logic.
- **Risks:** Compact file but terminology consistency matters (“built-in” translated as “oma näyttö”); obsolete historical strings suggest earlier naming variants that may still appear in docs/tests.
- **Study notes:** Good candidate for consistency checks against `kscreen_osd.po` and applet strings to avoid mixed terms for internal/external displays.

## `sources/desktop/kscreen/po/fi/kscreen_osd.po`

- **Purpose:** Finnish localization for KScreen OSD-specific UI.
- **Important symbols/config:** Very small catalog; currently one tooltip string for detailed display configuration entry point.
- **Dependencies:** `qml/OsdSelector.qml`.
- **Integration role:** Provides localized affordance text in OSD overlay, bridging quick OSD actions and full configuration UI.
- **Risks:** Sparse catalog means low translation risk, but any source expansion could easily outpace translation updates.
- **Study notes:** Track future POT updates; ensure terminology remains aligned with KCM wording (“Configure displays…” vs “Display settings…”).

## `sources/desktop/kscreen/po/fi/plasma_applet_org.kde.kscreen.po`

- **Purpose:** Finnish translations for the Plasma KScreen applet, especially presentation mode and quick display actions.
- **Important symbols/config:** Header indicates older revision date (`2022-01-04`) despite new POT (`2026-05-04`), pluralized enforcement message with `%1/%2` placeholders, and standard action labels.
- **Dependencies:** QML sources (`main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`).
- **Integration role:** Localizes panel/applet UX for presentation mode toggles/status and shortcut entry to display settings/layout.
- **Risks:** Stale `PO-Revision-Date` strongly suggests potential untranslated newer strings not visible in snippet; placeholder ordering in pluralized enforcement text must remain exact to avoid broken runtime messages.
- **Study notes:** Prioritize diff against current POT to identify drift since 2022; verify whether applet has moved to newer terminology used in KCM (e.g., “Display configuration” vs “Display settings”).

