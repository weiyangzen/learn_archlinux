# Research: sources/desktop/gnome-shell/po/fa.po

Source group: `group-010262-7a60fbae9d17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gnome-shell/po/fa.po`

**Purpose**
- Persian (`fa`) gettext catalog for GNOME Shell and related subprojects.
- Localizes user-facing strings across core shell UI, login/auth flows, notifications, quick settings, screenshots/screencasts, accessibility, networking, power/session dialogs, and extension tooling/apps.

**Important symbols / configuration**
- Standard PO header fields are present and meaningful:
  - `Language: fa`, `Plural-Forms: nplurals=2; plural=(n > 1);`
  - `POT-Creation-Date: 2026-02-03`, `PO-Revision-Date: 2026-02-04`
  - `X-DamnedLies-Scope: partial`, `X-DL-State: Translating` (work still in progress).
- Uses plural blocks (`msgid`/`msgid_plural` with `msgstr[0|1]`) and format flags (`javascript-format`, `c-format`, `no-c-format`).
- Contains RTL/LTR handling in time/date formats with isolate markers and localized numeric specifiers (`%O*`), which are critical for Persian rendering.
- Includes UI mnemonic markers (`_Cancel`, `_Remove`, etc.) that affect keyboard navigation.

**Dependencies**
- gettext toolchain (`xgettext`, `msgfmt`, runtime locale loading).
- GNOME Shell string sources from:
  - XML/desktop/schema data files (`data/*.xml`, `*.desktop.in`, `org.gnome.shell.gschema.xml.in`)
  - JS UI/service modules (`js/ui/*`, `js/misc/*`, `js/gdm/*`)
  - C sources (`src/*.c`)
  - subprojects (`extensions-app`, `extensions-tool`, `gvc`).
- Semantic correctness depends on source string context (`msgctxt`) and placeholder preservation (`%s`, `%d`, `%H:%M`, etc.).

**Integration role**
- Acts as the Persian language pack input for GNOME Shell builds/runtime.
- Bridges many components under one locale file, so changes here affect login screen, shell session behavior messaging, extension management UX, and command-line extension tool output simultaneously.
- Also retains many obsolete entries (`#~`) that document historical string evolution.

**Risks**
- High regression risk from placeholder/context mistakes (format specifiers, plurals, mnemonics).
- Observed likely semantic inconsistencies that merit QA:
  - Some “Switch to application N” entries appear translated like “Open a new instance…”.
  - “Break in %d second(s)” appears translated with “minute” wording.
  - Scattered wording/typo inconsistencies across very large surface area.
- Because file state is `partial/Translating`, coverage and consistency may be incomplete.
- Mixed domains (shell + subprojects) increase chance of inconsistent terminology.

**Study notes**
- Run strict PO validation (`msgfmt --check`) and targeted UI smoke tests in Persian locale.
- Audit all `%` placeholders and pluralized strings first (highest breakage impact).
- Perform terminology pass for repeated concepts (app/application, session/login, lock/unlock, screenshot/screencast).
- Review bidi/time-format strings carefully; these are subtle but user-visible in clocks, notifications, and calendar.

