# Research: sources/desktop/kscreen/po/lv/plasma_applet_org.kde.kscreen.po

Source group: `group-010854-e88b1587c54c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kscreen/po/lv/hdrcalibrator.po`

- **Purpose**: Latvian localization for the HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`), including wizard actions, accessibility descriptions, and HDR brightness guidance text.
- **Important symbols/config**:
  - PO header: `Language: lv`, `Plural-Forms: nplurals=3; ...`.
  - Context-heavy keys (`@title:window`, `@action:button`, accessibility descriptions).
  - Runtime placeholders: `%1cd/m²` in luminance strings.
  - Marked `#, fuzzy` entries at `Main.qml:390`, `392`, `492`.
  - Several untranslated `msgstr ""` entries (`Main.qml:439`, `460`, `471`, `501`).
- **Dependencies**: KDE i18n/gettext pipeline; string IDs tied to QML/C++ source references.
- **Integration role**: Feeds localized text into the HDR calibration dialog used from KScreen display settings.
- **Risks**:
  - Fuzzy/untranslated strings will likely fall back to source language and create mixed-language UI.
  - Placeholder/unit formatting (`%1cd/m²`) is easy to break if edited incorrectly.
  - Accessibility text drift risk where “cancel” vs “finish” semantics changed.
- **Study notes**:
  - Prioritize clearing fuzzy flags for recently changed HDR guidance text.
  - Verify consistency for quote style and luminance terminology across all HDR-related PO files.

---

## `sources/desktop/kscreen/po/lv/kcm_kscreen.po`

- **Purpose**: Main Latvian translation catalog for the KScreen KCM UI (display configuration module), covering layout, scaling, HDR/EDR, color, brightness, and recovery dialogs.
- **Important symbols/config**:
  - PO header includes 3-form Latvian plural rule and KDE metadata.
  - Heavy use of contexts and KUIT markup (`<nl/><nl/>`) in tooltips.
  - Placeholders throughout: `%1`, `%2`, `%1%`, `%1 × %2`, etc.
  - Accelerator markers in labels (`&Keep`, `Enable &HDR`).
  - Untranslated strings still present (`msgstr ""`) for newer items (e.g., HDR apply prerequisite tooltip, adaptive backlight modulation, automatic brightness text/tooltip).
- **Dependencies**: `kcm.cpp`, `output_model.cpp`, and many `ui/*.qml` components; KDE translation system.
- **Integration role**: Primary locale layer for the display settings UI exposed in Plasma System Settings.
- **Risks**:
  - Partial localization for new features causes mixed Latvian/English UI.
  - Markup/placeholder mistakes can break runtime rendering or produce malformed text.
  - Some translated wording appears potentially inconsistent/typo-prone in technical labels; needs QA pass in UI context.
- **Study notes**:
  - Validate untranslated/fuzzy entries against latest POT (`2026-05-08`).
  - Run a focused review on HDR/color-management strings for terminology consistency.
  - Check accelerators for conflicts after localization updates.

---

## `sources/desktop/kscreen/po/lv/kscreen_common.po`

- **Purpose**: Shared Latvian strings for common KScreen actions (OSD display-switch actions and generic output naming).
- **Important symbols/config**:
  - Compact catalog with action labels from `osdaction.cpp` and `utils.cpp`.
  - Includes obsolete historical entries (`#~`) retained for translation history.
- **Dependencies**: Shared C++ components used outside the full KCM UI (e.g., OSD/action surfaces).
- **Integration role**: Supplies consistent wording for quick display-mode actions across KScreen-related UX.
- **Risks**:
  - Small file, but high visibility: wrong wording directly impacts hotkey/OSD comprehension.
  - Obsolete entries can confuse manual maintenance if mistaken for active keys.
- **Study notes**:
  - Low maintenance surface; mostly verify consistency with current naming in other lv catalogs.

---

## `sources/desktop/kscreen/po/lv/plasma_applet_org.kde.kscreen.po`

- **Purpose**: Latvian localization for the Plasma KScreen applet (presentation mode toggle, enforcement messages, screen layout entry points).
- **Important symbols/config**:
  - Includes pluralized enforcement message with `%1/%2` placeholders.
  - Source references are QML-only (`main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`).
  - PO revision is relatively old (`2024-02-27`) vs POT creation (`2026-05-04`).
- **Dependencies**: Plasma applet QML and KDE i18n plumbing.
- **Integration role**: Localized text in the panel applet/popup for quick display/presentation controls.
- **Risks**:
  - Date gap suggests potential missing updates even if visible entries are translated.
  - Plural and placeholder strings are sensitive to ordering/grammar correctness.
- **Study notes**:
  - Compare against latest POT to confirm no newly added msgids are untranslated.
  - Recheck punctuation/ellipsis style consistency with other modernized KDE catalogs.

