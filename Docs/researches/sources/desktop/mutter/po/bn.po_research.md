# Research: sources/desktop/mutter/po/bn.po

Source group: `group-011583-8d16bb23fa61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/po/bn.po`

- **Purpose**: Bengali (`bn`) gettext catalog for legacy Metacity/Mutter UI strings. It localizes runtime messages, menu labels, keybinding descriptions, theme/parser errors, session handling, and diagnostics shown by window-manager components.
- **Important symbols/configuration**:  
  - PO header metadata (`Project-Id-Version: METACITY 2`, locale `Language: bn`, charset UTF-8, revision/translator fields).  
  - `msgid`/`msgstr` pairs, many marked `#, c-format` (must preserve `%s`, `%d`, `%g`, etc.).  
  - Keyboard accelerator markers (`_`) in menu strings and schema text.  
  - `#, fuzzy` flags indicate uncertain/stale translations needing review.
- **Dependencies**: Standard GNU gettext pipeline (`xgettext`/POT extraction, PO merge, `msgfmt` compilation to MO). Content depends on source string stability across referenced C files (`main.c`, `prefs.c`, `theme-parser.c`, `theme.c`, etc.).
- **Integration role**: Feeds localized UI/error text at runtime when Bengali locale is active; also affects settings/help text exposed via schema-related strings. Broad source references show this catalog spans CLI tools, WM interactions, theming, keybindings, and session restore paths.
- **Risks**:  
  - Placeholder or accelerator mismatches can break formatting or shortcuts.  
  - Old terminology/grammar quality issues (historical Metacity-era translation) may reduce usability.  
  - Fuzzy entries may ship semi-unvalidated text.  
  - Any msgid drift upstream causes untranslated/fallback English strings until PO sync.
- **Study notes**:  
  - Validate with `msgfmt --check-format` and fuzzy review passes.  
  - Prioritize high-impact domains: keybinding help, fatal/error diagnostics, and menu actions.  
  - Cross-check consistency for repeated technical terms (workspace, maximize, focus, theme parser errors).

