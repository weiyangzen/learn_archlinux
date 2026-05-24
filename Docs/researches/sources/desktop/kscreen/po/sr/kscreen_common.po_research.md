# Research: sources/desktop/kscreen/po/sr/kscreen_common.po

Source group: `group-010868-395531885109`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kscreen/po/sr/kcm_kscreen.po`

- **Purpose**: Serbian (`sr`) localization catalog for the KScreen display configuration module (KCM), covering UI strings from C++ (`kcm.cpp`, `output_model.cpp`) and many QML views (`ui/*.qml`).
- **Important symbols/configuration**:
  - PO header defines locale behavior: `Plural-Forms: nplurals=4` (Serbian plural logic), UTF-8, KDE markers (`X-Accelerator-Marker`, `X-Text-Markup`, `X-Environment`).
  - Rich contextual keys via `msgctxt` (`@label`, `@info:tooltip`, `@action:button`, etc.) are important for correct translator intent.
  - Contains pluralized entries (`msgid_plural`) and many `%1/%2/...` placeholders that must remain structurally aligned.
  - Includes `#, fuzzy` flags and obsolete `#~` entries, indicating partial/stale translation state.
- **Dependencies**:
  - GNU gettext PO tooling and KDE i18n extraction pipeline.
  - Runtime consumers in KScreen KCM C++/QML codepaths that resolve these keys.
- **Integration role**:
  - User-facing text layer for display management features: layout, scaling, refresh rate, HDR/EDR, color profiles/ICC, brightness/DDC/CI, adaptive sync, priorities, restart/revert dialogs.
  - Strongly tied to newly added display/color/HDR capabilities; untranslated strings will surface directly in English.
- **Risks**:
  - `PO-Revision-Date` (2017) is far older than `POT-Creation-Date` (2026-05-08): high likelihood of missing or outdated Serbian coverage.
  - Many empty `msgstr` values can degrade UX consistency and accessibility in localized environments.
  - Fuzzy translations may be semantically wrong for newer terminology (HDR/EDR/color pipeline options).
  - Placeholder/plural mistakes would cause runtime formatting issues or grammatically broken text.
- **Study notes**:
  - Prioritize auditing all `fuzzy` and empty `msgstr` entries first.
  - Validate plural forms specifically for revert countdown text.
  - Cross-check terminology consistency for display tech terms (HDR, adaptive sync, ICC, color resolution) against upstream Serbian KDE glossary if available.

## `sources/desktop/kscreen/po/sr/kscreen_common.po`

- **Purpose**: Serbian localization for shared/common KScreen strings, mainly OSD display-switch actions and generic naming (`Built-in Screen`).
- **Important symbols/configuration**:
  - Same Serbian plural/header setup as above; simpler catalog with a small string set.
  - Source references: `osdaction.cpp` action labels and `utils.cpp`.
  - Contains obsolete historical entry (`#~ "Switch Display"`).
- **Dependencies**:
  - KDE gettext localization flow and runtime OSD/action components in KScreen.
- **Integration role**:
  - Provides localized labels for quick display-mode switching flows (external only, built-in only, mirror, extend left/right, unchanged).
  - Likely used in shell/OSD interactions, where concise and clear wording is critical.
- **Risks**:
  - `PO-Revision-Date` (2016) vs `POT-Creation-Date` (2025-11-17) suggests stale translation maintenance.
  - Empty translations for all active action strings likely lead to English fallback in Serbian sessions.
  - Action text ambiguity can cause wrong user choices in screen-switch scenarios if mistranslated.
- **Study notes**:
  - Verify directional semantics (“left/right of built-in screen”) in Serbian to avoid UX errors.
  - Keep wording short for OSD constraints; test in real OSD context if possible.
  - Review if obsolete entries should remain for translator history or be cleaned during maintenance.

