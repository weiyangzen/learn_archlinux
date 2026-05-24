# Research: sources/desktop/kwin/po/ia/kwin.po

Source group: `group-011036-42bbf9ab1ab1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/ia/kwin.po`

### Purpose
Interlingua (`ia`) localization catalog for KWin (KDE window manager/compositor). It maps upstream English `msgid` strings to translated `msgstr` values used across KWin core, Wayland/X11 backends, debug tools, effects/plugins, dialogs, and UI forms.

### Important symbols / configuration
- PO metadata header:
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2026-05-19`
  - `Language: ia`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
- Uses `msgctxt` heavily to disambiguate identical source strings (e.g., mouse buttons, actions, placeholders).
- Uses format placeholders (`%1`, `%2`, `%3`) across runtime messages; translation must preserve these.
- Contains pluralized entries (`msgid` / `msgid_plural` / indexed `msgstr[n]`).
- Contains `#, fuzzy` markers and many obsolete entries (`#~ ...`) indicating carryover/history and pending translation cleanup.

### Dependencies
- GNU gettext PO tooling and KDE i18n pipeline (Lokalize/XLIFF workflow implied by `X-Generator`).
- KWin source references in comments (`#: file.cpp:line`) tie translations to concrete code/UI points.
- KDE KI18n runtime formatting behavior (context, plural, placeholders).

### Integration role
- User-facing text layer for KWin in Interlingua:
  - compositor/runtime diagnostics,
  - input/debug console labels,
  - plugin configuration UIs,
  - window operations and shortcuts,
  - Wayland/Xwayland/session/output-management errors.
- Acts as the language pack artifact consumed at build/package/runtime; no logic changes, but directly affects UX clarity and correctness.

### Risks
- Placeholder integrity risk: mistranslated or reordered `%N` tokens can break runtime messages.
- Semantic drift: stale/obsolete (`#~`) and `fuzzy` entries may expose outdated wording.
- Terminology inconsistency: mixed translations/transliterations across domains (input, graphics, window ops) can confuse users.
- Minor quality issues visible in excerpt (typos/grammar inconsistencies) can reduce professionalism and supportability.

### Study notes
- High-value QA pass areas:
  - all entries with `fuzzy`,
  - entries containing `%1/%2/%3`,
  - pluralized strings,
  - safety/permission prompts (terminate app, remote control input, screenshot/capture controls).
- Useful to diff against current POT to identify untranslated/newly changed strings and prune obsolete blocks.
- For future research linkage, this file is a strong map of KWin feature surface area because it references many subsystems by source path.

