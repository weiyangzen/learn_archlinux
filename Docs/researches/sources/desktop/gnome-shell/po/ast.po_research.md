# Research: sources/desktop/gnome-shell/po/ast.po

Source group: `group-010250-2b3d096a98c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-shell/po/ar.po`
- **Purpose**: Arabic gettext catalog for GNOME Shell UI/runtime strings (desktop files, GSettings schema descriptions, JS UI labels/dialogs, C-side errors).
- **Important symbols/config**:
  - Header: `Language: ar`, `Plural-Forms: nplurals=6; ...`, `POT-Creation-Date: 2019-03-18`.
  - Uses `msgctxt`, `msgid_plural` + `msgstr[0..5]`, and flags like `javascript-format`, `c-format`, `no-c-format`, `fuzzy`.
  - Includes many obsolete entries (`#~`) from older shell features.
- **Dependencies**:
  - Upstream source keys from `data/*.xml|*.desktop|*.gschema`, `js/**/*.js`, `src/**/*.c`, `subprojects/gvc/...`.
  - GNU gettext/msgfmt validation and GLib/strftime formatting compatibility.
- **Integration role**: Supplies Arabic text for shell chrome, auth/network/power dialogs, keyboard shortcuts, search action keywords, and schema help text.
- **Risks**:
  - Some untranslated entries have empty `msgstr` (notably several schema descriptions), causing English fallback.
  - `fuzzy` entries (e.g., “Switch to application N”) indicate low-confidence translations.
  - Placeholder/format risk (`%s`, `%d`, `%H∶%M`) and control-string constraints (`toggle-switch-*`, icon-name “do not translate” comments).
  - Apparent semantic inconsistencies exist (example: “Choose Session” rendered as wording meaning “close session”).
- **Study notes**:
  - Prioritize `msgfmt --check --check-format` and fuzzy cleanup.
  - Reconcile with current POT (file contains both modern and legacy/obsolete vocabulary).
  - Review critical UX paths first: login/auth, shutdown/restart, networking, accessibility.

### `sources/desktop/gnome-shell/po/as.po`
- **Purpose**: Assamese localization catalog for GNOME Shell.
- **Important symbols/config**:
  - Header: `Language: as`, `Plural-Forms: nplurals=2; plural=n != 1;`, `POT-Creation-Date: 2014-09-15`.
  - Heavy use of schema/help strings plus UI strings; includes `msgctxt`, plural blocks, format flags.
  - Contains obsolete (`#~`) historical strings/features.
- **Dependencies**:
  - Same GNOME Shell source domains (`data/`, `js/`, `src/`, `gvc`).
  - Gettext formatting correctness and GLib date/time token handling.
- **Integration role**: Localizes core shell surfaces (overview, message tray, network agent, end-session, telepathy/chat, settings labels).
- **Risks**:
  - Catalog age (2014) suggests likely drift vs newer shell code/terminology.
  - Potential terminology inconsistencies/semantic drift in some command labels (needs native QA).
  - Format-token correctness is critical across many date/time and `%s/%d` messages.
- **Study notes**:
  - Run merge/update against latest POT, then review removed/renamed components (e.g., older tray/telepathy-heavy paths).
  - Validate context-sensitive strings (`msgctxt`) and action verbs in destructive/system actions.
  - Keep terminology glossary for network/auth/power terms to reduce inconsistency.

### `sources/desktop/gnome-shell/po/ast.po`
- **Purpose**: Asturian translation catalog for an older GNOME Shell snapshot.
- **Important symbols/config**:
  - Header timestamps from 2011; `Plural-Forms: nplurals=2; plural=n != 1;`.
  - Strong presence of legacy keys around screencast pipeline and older shell components (`userMenu`, `telepathyClient`, early network/menu model).
  - Includes formatting flags (`c-format`, `no-c-format`) and many date/time format strings.
- **Dependencies**:
  - Gettext toolchain plus historical GNOME Shell module layout (`js/ui/...` older file structure).
  - Correct handling of placeholders and locale date/time formats.
- **Integration role**: Provides Asturian UI text for legacy shell flows: session/login, network, bluetooth pairing, telepathy notifications, power/menu actions.
- **Risks**:
  - Very old catalog likely mismatched with modern GNOME Shell message IDs.
  - Legacy-only strings can inflate maintenance burden and obscure active coverage.
  - High chance of format or behavior regressions if reused without re-sync.
- **Study notes**:
  - Treat as historical baseline; rebase with `msgmerge` before quality work.
  - Audit active vs obsolete string domains to focus effort on currently shipped surfaces.
  - Recheck all `%` format strings and translated command labels after merge.

