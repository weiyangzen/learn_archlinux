# Research: sources/desktop/mutter/po/mg.po

Source group: `group-011601-58d7f7c371de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/po/mg.po`

**Purpose**
- Malagasy (`mg`) gettext catalog for Metacity-era UI/CLI strings bundled under Mutter sources.
- Localizes runtime messages, menu labels, keybinding/schema descriptions, and extensive error diagnostics (especially theme parsing and session/config parsing).

**Important Symbols / Configuration**
- PO header metadata: `Project-Id-Version: METACITY`, `Language: mg`, `Content-Type: UTF-8`, revision/translator fields.
- Core gettext units: `msgid` (source English) and `msgstr` (Malagasy translation).
- Source references (`#:`) map strings back to C files (for example `theme-parser.c`, `prefs.c`, `screen.c`, `window.c`), useful for tracing behavior.
- One entry is marked `#, fuzzy` (`"Move Titlebar On_screen"`), signaling potentially unreviewed translation quality.

**Dependencies**
- Depends on GNU gettext tooling and PO->MO compilation in build/install pipelines.
- Coupled to string extraction from many Metacity components (`main.c`, `menu.c`, `metacity.schemas.in.h`, `theme*.c`, etc.); msgid changes upstream can invalidate translations.
- Encodes GConf-era schema/help text, indicating dependency on legacy configuration vocabulary.

**Integration Role**
- Supplies Malagasy localization for user-facing window manager UX: window menus, workspace actions, keybinding help, dialog warnings, and diagnostics.
- Also localizes developer/admin-facing logs and parser errors, affecting troubleshooting output in localized environments.

**Risks**
- Staleness risk: metadata dates (2006) and legacy Metacity/GConf wording suggest outdated terminology vs modern Mutter/GSettings behavior.
- Large volume of highly similar keybinding strings increases copy/paste mismatch risk.
- `fuzzy` entries and translation drift can cause ambiguous UI text or misleading troubleshooting messages.
- If msgids changed without catalog refresh, fallback to English may produce mixed-language UX.

**Study Notes**
- For localization maintenance, prioritize: `fuzzy` entries, schema/keybinding blocks, and parser/error strings that directly impact supportability.
- Validate with `msgfmt --check` and compare against current POT to identify obsolete/missing entries.
- Cross-read with referenced source files when semantics are subtle (focus modes, workspace movement, theme parser constraints).

