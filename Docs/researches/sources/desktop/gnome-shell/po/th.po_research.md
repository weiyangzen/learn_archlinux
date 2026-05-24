# Research: sources/desktop/gnome-shell/po/th.po

Source group: `group-010294-d5bd4b2b8caa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-shell/po/th.po`

### Purpose
Thai gettext catalog for GNOME Shell and bundled subprojects (extensions app/tool, gvc). It localizes user-visible UI strings, notifications, dialogs, CLI help, and schema descriptions across JS/C/UI sources.

### Important symbols / configuration
- Header metadata defines catalog identity and workflow:
  - `Project-Id-Version`, bug URL, revision dates, translator/team.
  - `Language: th`, UTF-8 encoding.
  - `Plural-Forms: nplurals=1; plural=0;` (Thai has single plural form in this catalog).
- Core gettext entries:
  - `msgid` / `msgstr` pairs for translations.
  - `msgctxt` used to disambiguate identical English strings by context (e.g., `search-result`, `window-menu`, `title`, `button`).
  - Format flags like `javascript-format`, `c-format`, `no-c-format` indicate placeholder parsing rules.
- Source references (`#:`) map each string to originating files/lines in GNOME Shell code and XML/UI definitions.
- Obsolete history (`#~`) retains removed/old strings for translator reference.

### Dependencies
- GNU gettext toolchain and runtime message lookup.
- GNOME Shell i18n extraction/merge pipeline (POT -> PO -> MO).
- String consumers span JS UI modules, C binaries, GSettings schema docs, and extension tooling.

### Integration role
- Acts as the Thai locale binding layer for the entire shell experience.
- Bridges many components into one locale artifact, so one PO update can affect login flows, system menus, screenshots, networking prompts, extension management, and CLI output.

### Risks
- Placeholder mismatch risk (`%s`, `%d`, `%H:%M`, etc.) can break runtime formatting or produce malformed text.
- Context-sensitive strings without correct `msgctxt` handling may show incorrect translations.
- Terminology consistency risk across shell vs extension subprojects due to very broad scope.
- Stale translations possible if upstream `msgid` semantics changed but old `msgstr` remained valid syntactically.
- Obsolete entries can confuse maintenance if mistakenly revived.

### Study notes
- Prioritize QA on formatted strings and pluralized entries even with `nplurals=1`.
- Review high-impact flows first: auth dialogs, shutdown/restart, network/security warnings, extension errors.
- Check consistency of Thai UI terms for recurring concepts (`System`, `Extensions`, `Lock`, `Power`, etc.).
- When updating, verify flags (`javascript-format`/`c-format`) and keep punctuation/capitalization aligned with GNOME style.

