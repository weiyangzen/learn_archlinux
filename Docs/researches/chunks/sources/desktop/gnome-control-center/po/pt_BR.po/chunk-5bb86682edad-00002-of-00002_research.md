## File: `sources/desktop/gnome-control-center/po/pt_BR.po` (chunk `5bb86682edad-00002-of-00002`)

### Purpose
Portuguese (Brazil) gettext catalog for GNOME Control Center UI and runtime messages, covering major panels in this chunk: Users, Universal Access, Wacom, Wellbeing, WWAN, and shell/app metadata.

### Important symbols and configuration
- Core gettext units: `msgid`/`msgstr`, plus `msgctxt` for disambiguation and `msgid_plural` plural forms.
- Formatting-sensitive entries marked `#, c-format` (must preserve placeholders like `%s`, `%u`, `%d` and ordering like `%1$u`).
- Keyboard accelerators embedded with `_` in labels (for mnemonic shortcuts).
- Translator constraints embedded in comments, especially search-term lists requiring semicolon-delimited tokens.
- Contains active and obsolete (`#~`) strings; obsolete entries are historical and not used at runtime.

### Dependencies
- Depends on gettext toolchain (`msgfmt`, `msgmerge`) and locale loading by GNOME/GLib.
- Bound to source references in C and Blueprint UI files (`*.c`, `*.blp`, desktop files, GSettings schema XML).
- Runtime consumers include panel UIs and error/reporting paths (fingerprint, password policy, SIM unlock, modem state, accessibility controls).

### Integration role
- Provides localized strings compiled into translation binaries (`.mo`) for `pt_BR`.
- Connects UX text to multiple subsystems: authentication/account management, accessibility features, tablet input, wellbeing metrics, mobile networking, and shell-level menus/CLI/help.
- Includes panel search keywords, directly affecting discoverability in Settings search.

### Risks
- Placeholder mismatch risk in `c-format` strings can break runtime messages.
- Mnemonic collisions or misplaced `_` can degrade keyboard accessibility.
- Inconsistent terminology across same feature (e.g., “registrar/registro”, “login/início de sessão”) can confuse users.
- Search keyword quality risk (token spacing/punctuation) can reduce search hit accuracy.
- Obsolete entries may hide drift between current UI copy and translator memory.

### Study notes
- This chunk is a high-signal map of user-facing surface area and failure states (device errors, policy failures, lock/auth flows).
- Good review hotspots: plural forms, `%` placeholders, accelerator uniqueness, and search-term translator comments.
- The WWAN and Wellbeing sections are especially dense with state/status strings, indicating frequent edge-case and error-path localization needs.
