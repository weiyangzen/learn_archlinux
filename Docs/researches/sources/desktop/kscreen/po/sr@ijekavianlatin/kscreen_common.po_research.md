# Research: sources/desktop/kscreen/po/sr@ijekavianlatin/kscreen_common.po

Source group: `group-010870-fcec0e9e76f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kscreen/po/sr@ijekavianlatin/kcm_kscreen.po`

**Purpose**
- Serbian (Ijekavian Latin) localization catalog for the KScreen display configuration module (`kcm_displayconfiguration`), covering both backend/status messages and QML UI labels/tooltips.

**Important symbols/configuration**
- Header metadata shows strong staleness gap: `POT-Creation-Date: 2026-05-08` vs `PO-Revision-Date: 2017-08-25`.
- Plural rules are explicitly defined with 4 forms:
  - `Plural-Forms: nplurals=4; ...`
  - Used by entries like “Will revert ... in %1 second(s)” with `msgstr[0..3]`.
- KDE/i18n formatting markers:
  - `#, kde-format` and `#, kde-kuit-format`
  - Context tags via `msgctxt` (UI semantics like `@label`, `@info:tooltip`, `@action:button`).
- Placeholder-bearing strings (`%1`, `%2`, `%3:%4`) and inline markup (`<nl/>`) require exact preservation in translation.
- Contains `#, fuzzy` entries indicating uncertain/outdated translations.
- Many `msgstr ""` (untranslated) entries across critical UI and error states.

**Dependencies**
- Extracted from C++ and QML sources referenced in comments:
  - `kcm.cpp`, `output_model.cpp`
  - `ui/*.qml` (e.g., `OutputPanel.qml`, `Panel.qml`, `main.qml`)
- Depends on KDE localization infrastructure (gettext-style PO + KLocalizedString conventions).

**Integration role**
- Supplies locale text for KScreen KCM runtime UI: display arrangement, scaling, HDR/EDR controls, color profile/ICC workflows, brightness/DDC/CI, adaptive sync, and error/revert dialogs.
- Missing translations likely fall back to source language (English), causing mixed-language UX.

**Risks**
- High translation drift from upstream template updates (2017 vs 2026).
- Untranslated and fuzzy entries in safety-critical UX paths (apply/revert, backend errors) can reduce clarity.
- High placeholder density increases risk of format-token mistakes during future translation updates.
- Technical UI terms (HDR, EDR, adaptive sync, color resolution) need consistent glossary treatment to avoid user confusion.

**Study notes**
- Prioritize completion/review of:
  - Apply/revert/error flow strings in `ui/main.qml`.
  - New display-tech terminology in `ui/OutputPanel.qml`.
- Run strict validation checks (`msgfmt --check`/equivalent) after edits to catch placeholder/plural/markup issues.
- Review accelerator (`&`) usage once translations are filled to prevent mnemonic conflicts.

---

## `sources/desktop/kscreen/po/sr@ijekavianlatin/kscreen_common.po`

**Purpose**
- Shared Serbian (Ijekavian Latin) localization catalog for common KScreen strings, mainly OSD action labels and a generic device name.

**Important symbols/configuration**
- Staleness gap: `POT-Creation-Date: 2025-11-17` vs `PO-Revision-Date: 2016-11-23`.
- Same Serbian 4-form plural rule present in header, though this file’s active entries are simple singular labels.
- Active msgids are short action phrases from `osdaction.cpp` and one label from `utils.cpp`.
- Current active entries are largely untranslated (`msgstr ""`).
- Contains obsolete (`#~`) historical entries (e.g., “Switch Display”).

**Dependencies**
- Source linkage is small and focused:
  - `osdaction.cpp` (display mode switch actions)
  - `utils.cpp` (“Built-in Screen”)
- Uses KDE gettext PO pipeline like the larger KScreen catalogs.

**Integration role**
- Provides localized text for quick display switching/OSD actions (external only, built-in only, mirror, extend left/right, unchanged).
- Impacts concise user-facing system prompts where wording clarity is important.

**Risks**
- Because strings are short and action-oriented, untranslated state directly degrades usability in localized sessions.
- Directional phrases (“left/right of built-in screen”) are easy to mistranslate semantically if updated without context.
- Old obsolete entries suggest ongoing source churn; translation maintenance may lag behind behavior changes.

**Study notes**
- This file is a high-impact/low-volume translation target; finishing it yields immediate UX gains.
- Validate action terminology consistency with `kcm_kscreen.po` (e.g., “screen/display/output” naming).

