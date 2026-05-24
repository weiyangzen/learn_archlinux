# Research: sources/desktop/kwin/po/ru/kwin.po

Source group: `group-011131-7803b4d004e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/ru/kwin.po`

**Purpose**
- Russian gettext catalog for KWin (window manager/compositor), covering core runtime messages, debug console, helpers (`killer`, `dialoghelper`), Wayland/X11 backend text, effect/plugin UI labels, KCMs, and window-action strings.
- Also carries historical/obsolete strings (`#~`) from removed features for translation history.

**Important symbols/configuration**
- PO header fields define catalog identity and behavior: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language: ru`, `X-Generator: Lokalize`, `X-Environment: kde`, `X-Text-Markup: kde4`.
- `Plural-Forms` is critical for Russian plural resolution (`nplurals=4`).
- Message structure relies on:
  - `msgctxt` for disambiguation (same English word in different UI meanings).
  - `#, kde-format` / `#, kde-kuit-format` for KDE formatting and KUIT markup handling.
  - Placeholders like `%1`, `%2`; must be preserved exactly.
  - Flags: `#, fuzzy` (needs review), and empty `msgstr ""` (untranslated).
- Source references (`#: file:line`) map strings to C++/QML/UI/KCFG origins across KWin modules.

**Dependencies**
- Gettext PO toolchain (`xgettext/msgmerge/msgfmt` semantics).
- KDE i18n stack (KI18n/KLocalizedString, KUIT handling).
- Loaded at runtime by KWin and related helper binaries/plugins; source-side keys come from Qt/KDE code and `.ui/.qml/.kcfg` resources.

**Integration role**
- This file is the RU localization layer for user-facing and diagnostic text across the KWin ecosystem.
- It links many subsystems in one catalog: compositor/runtime errors, input event inspector, desktop/window actions, plugin configuration UIs, and Wayland output management validation errors.

**Risks / quality concerns**
- Multiple `fuzzy` and untranslated entries are visible (including security-sensitive permission prompts like remote input control), causing mixed-language UX or misleading prompts.
- At least one fuzzy mapping is clearly wrong in snippet (`Pick Window…` mapped to unrelated “Pack Window Up” translation history).
- Header `Plural-Forms` appears duplicated/corrupted in the provided text (extra trailing expression line). If literal in file, this can break plural evaluation/tool validation.
- Placeholder/markup safety risk: `%n` tokens and XML-like KUIT tags (`<application>`, `<para>`) must remain structurally valid.
- Terminology consistency drift across large catalog (e.g., “свернуть/минимизировать”, “вывод/экран”) can cause UX inconsistency.

**Study notes**
- Validate with `msgfmt --check` and fuzzy/untranslated reporting before release.
- Review all `#, fuzzy` and empty `msgstr` entries first; prioritize prompts/actions affecting permissions and destructive actions.
- Preserve context, placeholders, accelerators (`&`), ellipsis style, and KUIT/XML tags exactly during edits.
- Treat `#~` obsolete entries as reference only; they do not affect runtime unless reintroduced.

