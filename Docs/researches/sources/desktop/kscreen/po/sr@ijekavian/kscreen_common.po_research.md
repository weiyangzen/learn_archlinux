# Research: sources/desktop/kscreen/po/sr@ijekavian/kscreen_common.po

Source group: `group-010869-109a90eb04a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kscreen/po/sr@ijekavian/kcm_kscreen.po`

**Purpose**
- Serbian (Ijekavian) localization catalog for KScreen’s display configuration KCM UI (QML + C++).
- Maps English `msgid` strings to localized `msgstr` values for settings, warnings, tooltips, dialogs, and display-control labels.

**Important symbols / configuration**
- Header metadata: `Project-Id-Version: kcm_displayconfiguration`, `Language: sr@ijekavian`, `Plural-Forms: nplurals=4 ...`.
- Formatting/semantic flags used heavily: `#, kde-format`, `#, kde-kuit-format`, `msgctxt`, and plural blocks (`msgid_plural` + `msgstr[0..3]`).
- Placeholder-sensitive strings: `%1`, `%2`, `%3`, `%4`, and percent forms (`%1%`) must stay structurally intact.
- Contains `#, fuzzy` entries and many empty `msgstr ""` (untranslated).
- Contains obsolete historical strings marked `#~`.

**Dependencies**
- GNU gettext PO toolchain and KDE localization pipeline.
- Source string references indicate coupling to `kcm.cpp`, `output_model.cpp`, and multiple QML files (`ui/main.qml`, `ui/OutputPanel.qml`, etc.).
- Relies on KDE markup semantics (`X-Text-Markup: kde4`, KUIT tags like `<nl/>`).

**Integration role**
- Runtime text surface for the Display Configuration module in Plasma/KScreen.
- Affects UX clarity in critical flows: applying/reverting display settings, HDR/EDR toggles, scaling behavior, color management, and error messaging.

**Risks**
- Large untranslated surface will produce fallback English in Serbian locale, causing mixed-language UX.
- `PO-Revision-Date` (2017) is far older than `POT-Creation-Date` (2026), implying substantial drift.
- `fuzzy` translations can be semantically wrong after upstream string changes.
- High risk of placeholder/markup breakage if edits don’t preserve `%n`, plural forms, and KUIT tags exactly.
- Accelerator marker collisions (`&`) may create keyboard shortcut conflicts.

**Study notes**
- Prioritize translating high-impact confirmation/error strings in `ui/main.qml` and core controls in `ui/OutputPanel.qml`.
- Validate pluralized revert countdown and all `%`/dimension formatting strings.
- Run `msgfmt --check` and KDE localization QA before merge.

---

## FILE: `sources/desktop/kscreen/po/sr@ijekavian/kscreen_common.po`

**Purpose**
- Shared Serbian (Ijekavian) localization catalog for common KScreen strings, especially OSD action labels and generic names.

**Important symbols / configuration**
- Header metadata: `Project-Id-Version: kscreen`, same Serbian plural rule (`nplurals=4`).
- Active entries are short action labels from `osdaction.cpp` and `utils.cpp`.
- Most active `msgstr` are empty; one obsolete translated entry remains under `#~` (`Switch Display`).

**Dependencies**
- Gettext + KDE i18n infrastructure.
- Directly tied to `osdaction.cpp` options (external only, built-in only, mirror, extend left/right, unchanged) and `utils.cpp` (“Built-in Screen”).

**Integration role**
- Supplies text shown in display-switching OSD/action UI paths outside the full KCM panel.

**Risks**
- Untranslated OSD actions degrade usability during quick display switching.
- `PO-Revision-Date` (2016) vs `POT-Creation-Date` (2025) indicates stale catalog and probable missing updates.
- Action labels are concise but user-critical; ambiguity or mistranslation can cause incorrect display mode choices.

**Study notes**
- Translate OSD action verbs consistently with KCM terminology to avoid cross-surface wording mismatch.
- Keep “built-in” vs “external” terminology aligned with broader Plasma locale conventions.

