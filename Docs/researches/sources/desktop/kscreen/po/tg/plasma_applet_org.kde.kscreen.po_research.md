# Research: sources/desktop/kscreen/po/tg/plasma_applet_org.kde.kscreen.po

Source group: `group-010874-e08e94e2b502`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kscreen/po/tg/kcm_kscreen.po`

- **Purpose**
  - Tajik (`tg`) localization catalog for the KScreen KCM (display settings module), covering core C++ errors (`kcm.cpp`, `output_model.cpp`) and extensive QML UI strings (`ui/*.qml`).

- **Important symbols/configuration**
  - PO header: `Language: tg`, `Plural-Forms: nplurals=2; plural=n != 1;`.
  - Context-heavy entries via `msgctxt` (e.g., width/height formatting, accessibility labels, tooltips).
  - Pluralized revert countdown in `ui/main.qml` with `msgid_plural`.
  - Large number of empty `msgstr` entries; several `#, fuzzy` markers indicate low-confidence or stale mappings.
  - Contains many newer display-domain terms (HDR/EDR, ICC, adaptive sync, RGB range, overscan, DDC/CI, color resolution).

- **Dependencies / integration role**
  - Consumed by KDE/Qt i18n (gettext-style PO pipeline) for KScreen settings UI at runtime.
  - String references map to both backend logic and QML controls, so translation quality directly affects settings comprehension.

- **Risks**
  - **Coverage gap**: many untranslated strings likely fall back to English, causing mixed-language UX.
  - **Terminology drift**: fuzzy/legacy mappings may mistranslate technical display concepts.
  - **Age mismatch**: `PO-Revision-Date` (2019) vs `POT-Creation-Date` (2026) suggests significant upstream string churn not yet localized.

- **Study notes**
  - Prioritize high-impact untranslated areas: apply/revert safety prompts, error states, and HDR/color-management tooltips.
  - Validate plural handling and `%1/%2` placeholder ordering in Tajik for countdown/status messages.
  - Build a glossary for display terms (HDR, EDR, ICC, adaptive sync, RGB range) to keep consistency across KDE modules.

---

## FILE: `sources/desktop/kscreen/po/tg/kscreen_common.po`

- **Purpose**
  - Shared Tajik translations for common KScreen actions, especially OSD layout switching commands (`osdaction.cpp`) and device naming (`utils.cpp`).

- **Important symbols/configuration**
  - Header includes same plural rule (`nplurals=2`).
  - Core action strings: external-only, built-in-only, mirror, extend left/right, leave unchanged.
  - Some entries are fuzzy; multiple newer entries remain empty.

- **Dependencies / integration role**
  - Used by OSD/switch-display workflows, likely invoked by hotkeys or display change prompts.
  - Acts as common string pool reused outside the full KCM UI.

- **Risks**
  - Incorrect/empty action labels can cause wrong user choices during fast display switching.
  - Fuzzy old wording (“Switch to external screen”) may not match current semantics (“Only use external screen”).

- **Study notes**
  - Verify directional phrasing (“left/right of built-in screen”) for clarity in Tajik.
  - Align vocabulary with `kcm_kscreen.po` for consistency between OSD quick actions and full settings module.

---

## FILE: `sources/desktop/kscreen/po/tg/plasma_applet_org.kde.kscreen.po`

- **Purpose**
  - Tajik localization for the Plasma KScreen applet UI: presentation mode status/control and quick navigation to display settings.

- **Important symbols/configuration**
  - Includes strings from `main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`.
  - Has pluralized enforcement message (`"%2 and %1 other application(s)..."`) requiring correct Tajik plural handling.
  - Mix of translated legacy strings and many empty newer strings; one fuzzy “Configure Display Settings…” entry.

- **Dependencies / integration role**
  - Integrated into Plasma panel applet, user-facing for quick display/presentation behavior toggles.
  - Cross-connects with power/session behavior (presentation mode preventing auto screen/computer off).

- **Risks**
  - Empty enforcement/reason strings reduce transparency about which app forces presentation mode.
  - Mixed-language applet can degrade quick-action usability compared with fully localized desktop shell.

- **Study notes**
  - Prioritize completion of presentation-mode explanatory and enforcement strings (high user visibility).
  - Re-check placeholder order in `%1/%2` enforcement messages for natural Tajik sentence flow.

