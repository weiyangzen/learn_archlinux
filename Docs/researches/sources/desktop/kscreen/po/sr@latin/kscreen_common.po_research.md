# Research: sources/desktop/kscreen/po/sr@latin/kscreen_common.po

Source group: `group-010871-d4ac115c56d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kscreen/po/sr@latin/kcm_kscreen.po`

- **Purpose:** Serbian Latin (`sr@latin`) localization catalog for the KScreen display configuration KCM UI (C++ + QML strings).
- **Important symbols/configuration:**
  - PO header defines `Project-Id-Version: kcm_displayconfiguration`, `Language: sr@latin`, and a Serbian 4-form `Plural-Forms` rule.
  - Heavy use of `msgctxt` for UI disambiguation (`@label`, `@info:tooltip`, `@action:button`, etc.).
  - Mix of `kde-format` and `kde-kuit-format` messages, including markup like `<nl/>`.
  - Numerous `#, fuzzy` entries and many empty `msgstr ""` translations.
  - Contains obsolete history entries marked `#~`.
- **Dependencies:**
  - GNU gettext PO tooling.
  - KDE i18n extraction/merge workflow (POT sync).
  - Source message producers in `kcm.cpp`, `output_model.cpp`, and many QML files under `ui/`.
- **Integration role:**
  - Provides runtime translated labels/tooltips/errors for display setup flows: output arrangement, scaling, HDR/EDR, color profile/ICC, adaptive sync, brightness, screen priorities, rollback confirmation.
- **Risks:**
  - `PO-Revision-Date` (2017) is far older than `POT-Creation-Date` (2026), so likely translation drift.
  - Empty `msgstr` values imply English fallback at runtime and inconsistent UX language coverage.
  - `fuzzy` entries may be semantically stale after source-string changes.
  - Complex technical strings (HDR/color pipeline) are high risk for mistranslation or outdated terminology.
- **Study notes:**
  - Prioritize untranslated/fuzzy strings in high-visibility dialogs (`main.qml`, `OutputPanel.qml`).
  - Validate placeholder fidelity (`%1`, plural forms, context-specific strings) with `msgfmt --check`.
  - Review KUIT-marked help text carefully to preserve formatting/meaning.

### `sources/desktop/kscreen/po/sr@latin/kscreen_common.po`

- **Purpose:** Shared Serbian Latin localization catalog for common KScreen actions/messages (notably OSD display-switch actions).
- **Important symbols/configuration:**
  - Header uses `Project-Id-Version: kscreen`, `Language: sr@latin`, and same 4-form Serbian plural expression.
  - Current active strings come from `osdaction.cpp` and `utils.cpp` (e.g., mirror/extend/external/built-in screen labels).
  - Includes obsolete translated entry `#~ "Switch Display"`.
- **Dependencies:**
  - GNU gettext/KDE localization pipeline.
  - Upstream code in `osdaction.cpp`, `utils.cpp`.
- **Integration role:**
  - Supplies localized text for display mode switching prompts/actions and canonical device naming (`Built-in Screen`).
- **Risks:**
  - `PO-Revision-Date` (2016) lags well behind `POT-Creation-Date` (2025), indicating likely untranslated additions.
  - Active msgstr values are mostly empty, so end users likely see English in OSD/action surfaces.
- **Study notes:**
  - Small file with high UX impact; quick-win candidate for translation completion.
  - Confirm consistency of terms (“built-in”, “external”, “mirror”, “extend left/right”) with terminology used in `kcm_kscreen.po`.

