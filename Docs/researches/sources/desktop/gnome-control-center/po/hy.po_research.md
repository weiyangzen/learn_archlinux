# Research: sources/desktop/gnome-control-center/po/hy.po

Source group: `group-010168-ede5abc590fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/po/hy.po`

- **Purpose**: Armenian (`hy`) gettext catalog for GNOME Control Center UI text (panels, dialogs, errors, `.desktop` metadata, accessibility, typing-break, font viewer, display/network/keyboard/mouse modules).
- **Important symbols/configuration**:
  - PO header metadata: `Project-Id-Version`, revision/translator info, charset UTF-8.
  - Plural rule: `Plural-Forms: nplurals=2; plural=n > 1;` (critical for Armenian plural handling).
  - Translation units use `msgid`/`msgstr`, plus plural blocks (`msgid_plural`, `msgstr[0..1]`).
  - Includes format-sensitive flags like `#, c-format` and `#, no-c-format`.
  - UI mnemonic markers (`_`) and inline markup (for example `<b>...</b>`, `<span ...>`) are present and must be preserved.
- **Dependencies**:
  - GNU gettext tooling (`msgfmt`, PO merge/update workflow).
  - String extraction from many GNOME Control Center sources (`.c`, `.ui`, `.desktop.in.in`, `.schemas.in.h`, policy files).
  - Runtime locale loading by GNOME i18n stack.
- **Integration role**:
  - Acts as the localization layer for Armenian users; compiled to `.mo` and loaded at runtime to render translated labels/messages across the control-center shell and panels.
  - Cross-cuts multiple subsystems (display RANDR flows, keybindings, accessibility, proxy settings, font tools), so translation quality directly affects broad UX.
- **Risks**:
  - **Aging catalog** (2010 timestamps) likely diverges from modern GNOME strings and terminology.
  - Potential placeholder/mnemonic breakage if `%s`, `%d`, `_`, or markup are altered incorrectly.
  - Some translations appear stylistically inconsistent/awkward, which can reduce clarity.
  - Legacy references (GConf-era strings, old app names) indicate technical drift and possible dead/obsolete entries.
- **Study notes**:
  - Validate with `msgfmt --check` to catch format/plural/markup errors.
  - Review accelerator collisions in Armenian UI (duplicate `_` mnemonics in same dialog).
  - Triage obsolete vs active entries before reuse in newer branches.
  - For refactoring, prioritize high-impact dialogs (keyboard shortcuts, display config, proxy, universal access) where mistranslation can cause user misconfiguration.

