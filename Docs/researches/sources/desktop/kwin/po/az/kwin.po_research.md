# Research: sources/desktop/kwin/po/az/kwin.po

Source group: `group-010953-58d0a4c7221e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/az/kwin.po`

**Purpose**
- Azerbaijani (`az`) localization catalog for KWin (KDE window manager), mapping source UI/runtime strings (`msgid`) to translated strings (`msgstr`).
- Covers a very wide surface: compositor/backend errors, debug console, window actions, Wayland/X11 startup options, effect/plugin UIs, rules KCM labels, and runtime notifications.

**Important symbols / configuration**
- Standard PO header metadata is present:
  - `Project-Id-Version: kwin`
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2022-10-17`
  - `Language: az`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Context-sensitive entries use `msgctxt` heavily (important for disambiguation like button labels, actions, placeholders).
- Pluralization entries exist (`msgid_plural` + indexed `msgstr[0/1]`).
- Quality/state markers appear:
  - `#, fuzzy` (needs review)
  - empty `msgstr ""` (untranslated)
  - obsolete entries prefixed with `#~`.

**Dependencies**
- Depends on KDE/Qt i18n flow consuming gettext PO catalogs (KWin source references like `debug_console.cpp`, `main_wayland.cpp`, plugin QML/UI files).
- Placeholder and markup compatibility matters with upstream strings:
  - Qt/KDE substitutions (`%1`, `%2`)
  - KUIT/XML-like markup (`<para>`, `<application>`, `<emphasis>`).

**Integration role**
- This file is a localization boundary between KWin code and Azerbaijani UI output.
- Source references (`#: file:line`) show integration with core compositor paths, helper binaries, plugins, and configuration modules.
- Missing or low-quality entries directly affect user-visible diagnostics, prompts, and settings text in the AZ locale.

**Risks**
- **Staleness risk:** PO revision (2022) is much older than POT creation (2026), indicating likely untranslated/new strings.
- **Coverage risk:** many empty `msgstr` entries cause English fallback and inconsistent AZ UX.
- **Quality risk:** fuzzy entries and some apparent semantic mismatches/typos can degrade correctness.
- **Safety/usability risk:** incorrect translation of warnings, termination dialogs, or command-line option descriptions may mislead users.
- **Formatting risk:** placeholders/markup must remain intact; translator edits can break runtime formatting if altered incorrectly.

**Study notes**
- Prioritize triage by:
  1. non-empty `fuzzy` entries,
  2. empty `msgstr`,
  3. strings with `%n` placeholders or markup tags.
- Validate terminology consistency for core UI verbs (move/resize/close, desktop/screen/window, input events).
- Run locale QA focused on critical flows: crash dialogs, output management errors, kill/terminate prompts, and Wayland startup options.

