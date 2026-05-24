# Research: sources/desktop/kscreen/po/nb/plasma_applet_org.kde.kscreen.po

Source group: `group-010856-5a723991df2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kscreen/po/nb/kcm_kscreen.po`

- **Purpose:** Norwegian Bokmål localization catalog for the KScreen System Settings module (`kcm_kscreen`), covering core C++ errors/status strings plus extensive QML UI text for display configuration.
- **Important symbols/configuration:** Standard PO header fields are present (`Language: nb`, `Plural-Forms: nplurals=2; plural=n != 1;`, `X-Accelerator-Marker: &`, `X-Text-Markup: kde4`). Entries use `kde-format` / `kde-kuit-format`, many `msgctxt` tags, and pluralized `msgid_plural` strings with `%1` placeholders.
- **Dependencies:** Depends on gettext/PO tooling and KDE i18n conventions (placeholder ordering, context disambiguation, KUIT markup like `<nl/>`). Source references point to `kcm.cpp`, `output_model.cpp`, and many `ui/*.qml` files.
- **Integration role:** Provides user-facing text for display layout, scaling, refresh/adaptive sync, HDR/EDR, ICC profile selection, brightness controls, and error/revert flows in the KCM frontend.
- **Risks:** Multiple untranslated entries (`msgstr ""`) in newer UI features (e.g., `Collapse`, `Edit Arrangement`, HDR calibration/color-resolution/backlight/DDC/CI/EDR-related tooltips). Some entries are marked `#, fuzzy`, indicating uncertain translations that may be outdated or semantically off.
- **Study notes:** High-change area appears to be modern color/HDR/brightness stack; prioritize review of empty/fuzzy strings with placeholders and KUIT markup to avoid runtime UX regressions or broken localization formatting.

## FILE: `sources/desktop/kscreen/po/nb/kscreen_common.po`

- **Purpose:** Shared Bokmål translations for common KScreen actions/messages used outside the KCM (notably OSD-style layout actions).
- **Important symbols/configuration:** Same KDE PO header pattern; includes action labels from `osdaction.cpp` and device naming from `utils.cpp`.
- **Dependencies:** Tied to common KScreen runtime components that surface quick display-mode actions (external only, built-in only, mirror, extend directions, unchanged).
- **Integration role:** Supplies localized labels likely used in shortcut/OSD decision UI when switching screen topologies.
- **Risks:** Several entries are `#, fuzzy`; some newer actions have empty `msgstr` (`Mirror screens`, `Extend to left of built-in screen`). This can cause mixed-language UI or low-confidence wording in high-visibility quick actions.
- **Study notes:** Because these are short imperative labels, translation precision matters for action safety; verify directional semantics (“left/right of built-in”) and keep terminology consistent with KCM strings.

## FILE: `sources/desktop/kscreen/po/nb/plasma_applet_org.kde.kscreen.po`

- **Purpose:** Bokmål localization for the Plasma KScreen applet, especially presentation mode state/actions and quick navigation to display settings.
- **Important symbols/configuration:** PO header aligned with KDE conventions; includes contextual plural handling for enforcing applications and `%1/%2` placeholder interpolation.
- **Dependencies:** Referenced QML files (`main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`) imply dependence on Plasma applet UI and session power/display state integration.
- **Integration role:** Provides localized text for tray/applet UX: presentation mode toggle messaging, “configured by app” explanations, and screen layout availability guidance.
- **Risks:** No obvious empty translations in this snippet, but plural/context strings are placeholder-sensitive; any placeholder-order mismatch would produce confusing runtime messages.
- **Study notes:** This file looks comparatively complete; primary validation target is plural/context correctness in enforcement messages and consistency with broader KScreen terminology.

