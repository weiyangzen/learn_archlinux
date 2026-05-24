## CHUNK: `sources/desktop/gnome-control-center/po/ml.po` (bytes `262144-439803`)

### Purpose
This chunk is part of the Malayalam (`ml`) gettext catalog for GNOME Control Center. It maps UI source strings (`msgid`) to localized strings (`msgstr`) for multiple panels, especially:
- User Accounts (`um-*` sources)
- Wacom tablet settings
- Control Center shell/app metadata and CLI/help text

### Important symbols/configuration
- `msgctxt`: disambiguates identical English strings by context (for example account type, login history labels, shortcut window sections).
- `#, c-format`: marks strings with format placeholders (`%s`, `%d`) that must stay structurally consistent in translation.
- `#, fuzzy`: translation needs review; current `msgstr` may be outdated after source text changes (notably punctuation/style updates like curly quotes, ellipsis).
- `#~`: obsolete/deprecated entries retained for history; not active in current runtime catalogs.
- Translator comments indicate formatting constraints and semantics for placeholders.

### Dependencies
- Depends on GNU gettext toolchain (`msgfmt`, PO parsing rules).
- References many upstream source files in `../panels/...` and `../shell/...`; these code paths consume these strings at runtime.
- UI behavior depends on consistent placeholder and context handling across C/GTK components.

### Integration role
This file is a localization interface layer between GNOME Control Center code and Malayalam UI output. During build/release, it is compiled into binary message catalogs and loaded when `ml` locale is active.

### Risks
- Multiple untranslated entries (`msgstr ""`) visible in active content.
- `fuzzy` entries can ship stale meanings.
- `c-format` mismatch risk can cause runtime formatting issues.
- Presence of corrupted-looking leading bytes in this chunk suggests possible encoding/artifact issues worth validating.
- Large `#~` legacy block increases maintenance noise and review difficulty.

### Study notes
Focus review on:
1. Active `fuzzy` + empty `msgstr` entries.
2. Placeholder fidelity in all `c-format` messages.
3. Context-sensitive strings (`msgctxt`) for correctness.
4. Encoding/normalization consistency (quotes/ellipsis variants, possible mojibake).
