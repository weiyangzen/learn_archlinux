# Research: sources/desktop/kwin/po/is/kwin.po

Source group: `group-011047-6bfdc25500d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/is/kwin.po`

**Purpose**
- Icelandic (`Language: is`) gettext catalog for KWin UI/CLI/runtime strings.
- Localizes user-visible text across compositor backends, debug tools, effects/plugins, window actions, rules, and error messages.

**Important symbols/configuration**
- Header metadata is current to KDE cycle:
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2026-05-07`
  - `X-Generator: Lokalize 23.08.5`
- Uses `msgctxt` heavily to disambiguate identical English strings in different UI contexts.
- Uses KDE-specific markers: `#, kde-format` and `#, kde-kuit-format` (KUIT rich-text strings).
- Placeholder-sensitive strings are common (`%1`, `%2`, `%3`) and must preserve ordering/format.
- Plural handling declared for Icelandic (`nplurals=2; plural=n != 1`), though header text shows duplicated prefix: `Plural-Forms: Plural-Forms: ...`.

**Dependencies**
- GNU gettext PO tooling and KDE i18n extraction/merge pipeline.
- Runtime integration with KWin/KF localization lookup by source references (`*.cpp`, `*.ui`, `*.qml`, `*.kcfg`).
- KUIT parsing for markup-bearing messages (`<para>`, `<application>`, emphasis tags).

**Integration role**
- Acts as a cross-module translation surface for:
  - Core compositor/backend status and errors (Wayland/X11, ICC, output management).
  - Debug Console labels and input event diagnostics.
  - Plugin config UIs and action names (overview, window view, screencast, zoom, etc.).
  - Window menu/actions and shortcut labels.
  - Rules engine (`rulesettings.kcfg`) labels and rule-type descriptions.
- Obsolete strings are retained as `#~` history and are non-active at runtime.

**Risks**
- Some active entries are still untranslated or fuzzy, e.g.:
  - Empty `msgstr` entries (e.g., tooltip in `plugins/eis/eisprompter.cpp`, some workspace/output labels).
  - `#, fuzzy` flags indicate uncertain translations.
- Accelerator and punctuation integrity risk:
  - Must preserve `&` mnemonics, ellipsis style (`…`), and line breaks in multi-line prompts.
- Placeholder/markup correctness risk:
  - Incorrect `%n` or KUIT tag handling can cause runtime formatting issues.
- Terminology consistency risk across similar concepts (e.g., “screencast” vs new “screenshots and screen recordings”).

**Study notes**
- Prioritize review of newest features/messages: capture privacy strings (`Hide from screenshots and screen recordings`), output labels, EIS permission tooltips.
- Validate fuzzy/empty entries with nearby source contexts before finalizing wording.
- Sanity-check header `Plural-Forms` duplication during next sync/merge to avoid parser/toolchain edge cases.

