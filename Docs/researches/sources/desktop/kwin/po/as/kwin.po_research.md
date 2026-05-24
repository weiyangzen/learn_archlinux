# Research: sources/desktop/kwin/po/as/kwin.po

Source group: `group-010950-7283f8339c8e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/as/kwin.po`

**Purpose**
- Assamese (`Language: as`) gettext catalog for KWin UI/CLI/runtime strings.
- Maps upstream English `msgid` values to Assamese `msgstr` for window manager core, Wayland/X11 backends, debug tools, plugins, rules, and dialogs.

**Important symbols/configuration**
- Header metadata defines catalog behavior: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Plural-Forms: nplurals=2; plural=n != 1;`, charset UTF-8.
- Contextual translation keys are heavily used via `msgctxt` (for disambiguation such as mouse buttons, actions, labels).
- `#, kde-format` indicates KDE formatting/placeholder conventions (`%1`, etc.) that must be preserved in translations.
- Contains active entries, `#, fuzzy` entries (needs review), and obsolete entries (`#~`) retained for history/reference.

**Dependencies**
- GNU gettext PO workflow (POT extraction/merge, msgfmt validation).
- KDE i18n stack and runtime loading of locale catalogs.
- Source-string producers across many KWin C++/QML/UI files (seen in `#:` references).
- Translation tooling noted by header (`X-Generator: Lokalize`).

**Integration role**
- This file is the Assamese localization surface for user-visible KWin behavior: window actions, shortcuts, effects configuration, diagnostic console text, error messages, screencast/screenshot prompts, Wayland/Xwayland/session messages.
- Acts as a cross-cutting localization layer spanning core compositor, plugins, helpers, and configuration UIs.

**Risks**
- Large number of empty `msgstr` values means significant untranslated UI fallback to English.
- Very old `PO-Revision-Date` (2009) vs very recent `POT-Creation-Date` (2026-05-22) suggests drift and low freshness.
- `fuzzy` translations can be semantically wrong (some visible mismatches in reused Assamese terms).
- Placeholder/context errors (`%1`, action labels, keyboard terms) can break clarity or formatting if edited incorrectly.
- Obsolete strings (`#~`) can cause maintenance noise if not periodically cleaned.

**Study notes**
- Prioritize high-impact domains first: `useractions.cpp`, `main_wayland.cpp`, `debug_console.*`, `plugins/*` prompts, and error/reporting strings.
- Validate plural handling and placeholder integrity with gettext/KDE checks before runtime testing.
- Use `msgctxt` carefully during review; many short tokens (“Left/Right/Top”, “Load/Unload”, “Close”) depend on context for correct Assamese wording.
- Treat this catalog as partially legacy: expect bulk update work rather than incremental typo fixes.

