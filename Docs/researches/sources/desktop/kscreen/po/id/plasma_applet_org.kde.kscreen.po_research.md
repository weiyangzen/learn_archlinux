# Research: sources/desktop/kscreen/po/id/plasma_applet_org.kde.kscreen.po

Source group: `group-010847-bcfb95754791`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kscreen/po/id/kcm_kscreen.po`

- **Purpose**: Indonesian (`Language: id`) localization catalog for the KScreen KCM (System Settings display module), covering C++ backend errors and a large QML UI surface (layout, scaling, HDR, ICC profiles, brightness, adaptive sync, etc.).
- **Important symbols/config**:
  - PO header metadata: `POT-Creation-Date: 2026-05-08`, `PO-Revision-Date: 2023-02-04`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Context-heavy keys (`msgctxt`) for UI precision, including accessibility/tooltips (`@info`, `@label:listbox`, `@action:button`).
  - Many new strings are empty `msgstr ""` and several entries are marked `#, fuzzy`.
  - Contains many obsolete strings (`#~`) from older KScreen/KCM UX.
- **Dependencies**:
  - GNU gettext PO tooling and KDE i18n pipeline.
  - Source references point to `kcm.cpp`, `output_model.cpp`, and multiple QML files under `ui/`.
  - Uses KDE format markers (`kde-format`, `kde-kuit-format`) and plural handling.
- **Integration role**: Runtime translation layer for display configuration UI; directly affects user-facing labels, warnings, tooltips, and confirmation flows in Plasma display settings.
- **Risks**:
  - **Staleness gap**: template is from 2026 while translation revision is 2023.
  - **Coverage gap**: untranslated entries for newer display features (HDR/EDR/color pipeline/DDC/CI) can fall back to English.
  - **Quality risk**: fuzzy entries may carry semantically outdated wording after source text changes.
  - **Terminology consistency risk**: mixed borrowings/transliterations (`display`, `output`, `refresh rate`) may reduce UX consistency.
- **Study notes**:
  - Prioritize resolving fuzzy/empty entries tied to high-impact controls (apply/revert errors, HDR toggles, brightness controls).
  - Verify pluralized countdown and `%1` placeholder fidelity after translation updates.
  - Review obsolete block to distinguish intentional removals vs. potentially reintroduced concepts.

---

### `sources/desktop/kscreen/po/id/kscreen_common.po`

- **Purpose**: Indonesian localization for shared/common KScreen strings, especially OSD display-switch actions.
- **Important symbols/config**:
  - Header shows `POT-Creation-Date: 2025-11-17` but `PO-Revision-Date: 2018-06-22` (large lag).
  - Key action strings from `osdaction.cpp` include external-only, built-in-only, mirror, extend left/right, unchanged.
  - Some entries still fuzzy and several `msgstr` values are empty.
- **Dependencies**:
  - Shared by KScreen components that invoke common display mode/action labels.
  - Uses standard gettext + KDE formatting conventions.
- **Integration role**: Supplies text for quick display switching/OSD workflows, likely reused outside the full KCM page.
- **Risks**:
  - High chance of mixed Indonesian/English UI in OSD due to empty translations.
  - Old revision date implies untranslated newer wording and potential mismatch with current UX terminology.
- **Study notes**:
  - Small file with high visibility; low effort/high impact candidate for translation completion.
  - Normalize terminology for “built-in screen” vs “laptop screen” (legacy wording appears in obsolete entries).

---

### `sources/desktop/kscreen/po/id/plasma_applet_org.kde.kscreen.po`

- **Purpose**: Indonesian localization for Plasma KScreen applet strings (tray/plasmoid), especially presentation mode and screen layout messaging.
- **Important symbols/config**:
  - Metadata: `POT-Creation-Date: 2026-05-04`, `PO-Revision-Date: 2022-08-26`.
  - Covers `main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`.
  - Includes pluralized enforcement message with contextual `msgctxt`.
- **Dependencies**:
  - Plasma applet QML frontend and KDE localization runtime.
  - Correct `%1/%2` substitution and plural rules are essential.
- **Integration role**: User-visible strings in quick settings applet; directly affects presentation mode control and multi-display layout hints.
- **Risks**:
  - Moderate staleness vs POT date; newer applet strings may be missing or outdated in tone.
  - Minor phrasing/grammar issues in existing Indonesian text may impact polish.
- **Study notes**:
  - Translation coverage appears better than the KCM file; focus likely on linguistic refinement and consistency.
  - Re-check plural/context strings for natural Indonesian phrasing while preserving placeholders exactly.

