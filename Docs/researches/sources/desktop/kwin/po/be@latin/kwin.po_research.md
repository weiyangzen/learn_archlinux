# Research: sources/desktop/kwin/po/be@latin/kwin.po

Source group: `group-010956-cd38914b8167`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/po/be@latin/kwin.po`

- **Purpose**
  - Belarusian Latin (`be@latin`) gettext catalog for KWin (KDE window manager/compositor).
  - Maps English UI/runtime strings (`msgid`) to localized strings (`msgstr`) across core KWin, Wayland/X11 backends, effects/plugins, dialogs, and rule settings.

- **Important symbols / configuration**
  - PO header metadata: `Project-Id-Version: kwin`, `POT-Creation-Date: 2026-05-22`, `PO-Revision-Date: 2008-12-27`.
  - Plural logic is explicitly configured: `Plural-Forms: nplurals=4; ...`.
  - Uses `msgctxt` heavily for disambiguation (mouse buttons, actions, labels, KRunner keywords, etc.).
  - `#, kde-format` markers indicate KDE/i18n formatting expectations.
  - `#, fuzzy` flags indicate uncertain/stale translations.
  - Many entries have empty `msgstr ""` (untranslated).
  - Contains obsolete legacy entries (`#~ ...`) preserved for history/reference.

- **Dependencies**
  - Standard gettext PO pipeline plus KDE localization tooling (context-aware lookup, plural handling, format checks).
  - Source references (`#: path:line`) tie strings to many KWin C++/QML/UI files; updates are driven by upstream POT extraction.

- **Integration role**
  - Locale resource consumed at runtime when user locale is `be@latin`.
  - Affects window menus, debug console, plugin settings, input/screencast/output-management messages, and command/action labels.
  - Missing translations fall back to source language, so this file directly controls localization completeness/consistency.

- **Risks**
  - **Very stale catalog**: revision date (2008) vs POT date (2026) implies large untranslated drift.
  - **High untranslated volume** causes mixed-language UX.
  - **Fuzzy/misaligned mappings** can produce wrong semantics (e.g., some directional/button strings appear inherited from unrelated older translations).
  - Placeholder and markup strings (`%1`, KUIT/HTML-like tags) are correctness-sensitive; mistranslation can break clarity or formatting.
  - Terminology inconsistency risk across modern Wayland/features due to historical translation base.

- **Study notes**
  - Prioritize triage by user-facing impact: window actions, crash/kill dialogs, output/session errors, security prompts (remote control/input capture).
  - Resolve all `fuzzy` entries before expanding coverage; they are higher risk than blank fallbacks.
  - Validate placeholder/tag integrity (`%1`, `<application>`, `<para>`, etc.) during updates.
  - Re-check context-dependent keywords (especially KRunner command words and action labels) for intentional/non-literal localization choices.
  - After updates, run automated PO checks (format/plural/context) to catch regressions.

