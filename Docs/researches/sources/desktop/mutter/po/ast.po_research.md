# Research: sources/desktop/mutter/po/ast.po

Source group: `group-011580-1be8e5dd8632`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/po/as.po` (Assamese locale)

- **Purpose**
  - GNU gettext PO catalog for Assamese (`Language: as`) translations of Mutter UI strings, keybinding labels, schema descriptions, runtime errors, and theme-parser diagnostics.
  - Covers both user-facing UI text and deep technical error messages from compositor/window/theme subsystems.

- **Important symbols / configuration**
  - PO header metadata: `Project-Id-Version: as`, `POT-Creation-Date: 2014-08-18`, `Plural-Forms: nplurals=2; plural=(n!=1)`.
  - `msgid`/`msgstr` pairs map source English strings to Assamese.
  - Source references (`#:`) point to modules like:
    - `data/50-mutter-*.xml.in.h` (keybindings/categories)
    - `org.gnome.mutter*.gschema.xml.in.h` (settings descriptions)
    - `src/ui/theme*.c` and `theme-parser.c` (theme parsing/validation errors)
    - core/backend files (`main.c`, `screen.c`, `delete.c`, etc.).
  - Contains many obsolete entries (`#~ msgid`) from older Metacity/Mutter eras.

- **Dependencies**
  - gettext toolchain (`xgettext/msgfmt`) and Mutter build i18n integration.
  - String extraction from C/XML/gschema sources; runtime locale loading via `LC_MESSAGES`.

- **Integration role**
  - Supplies Assamese text at runtime for desktop shell/window-manager behaviors (workspace switching, window actions, dialogs, errors).
  - Acts as a compatibility/history layer by retaining removed strings as obsolete entries.

- **Risks**
  - Catalog age (2014) suggests potential drift vs current source strings.
  - Mixed legacy/obsolete entries increase maintenance noise and review difficulty.
  - High-volume technical diagnostics are error-prone to keep semantically precise across updates.

- **Study notes**
  - Prioritize active (non-`#~`) entries when auditing coverage.
  - Cross-check schema/keybinding strings first; they are highly user-visible.
  - Treat `theme-parser` and compositor errors as terminology-sensitive translations.

---

## `sources/desktop/mutter/po/ast.po` (Asturian locale)

- **Purpose**
  - Asturian PO catalog (`Language: ast`) for an older Mutter/Metacity string set, including core WM errors, keybindings, menu labels, theme engine messages, and theme-viewer UI.

- **Important symbols / configuration**
  - Header shows older baseline: `Project-Id-Version: metacity`, `POT-Creation-Date: 2010-03-27`, `Plural-Forms: nplurals=2; plural=n != 1;`.
  - Includes many references to legacy paths/APIs:
    - `src/mutter.schemas.in.h` (GConf-era schemas)
    - `src/core/prefs.c` with `GConf key` diagnostics
    - `src/ui/theme-viewer.c` demo/test UI strings.
  - Multiple `#, fuzzy` entries indicate uncertain or outdated translations.
  - Obsolete block (`#~`) is large, preserving historical strings and deprecated behaviors.

- **Dependencies**
  - gettext PO compilation and Mutter’s locale loading.
  - Legacy schema/config vocabulary from GConf/Metacity generation (visible in source strings).

- **Integration role**
  - Provides Asturian localization for window management actions, menus, keybinding descriptions, and debugging/error output.
  - Historical bridge for older Mutter/Metacity code paths and migration context.

- **Risks**
  - Old template/version means likely mismatch with modern Mutter message IDs.
  - `fuzzy` entries reduce translation certainty and may degrade UX quality.
  - Legacy terminology (GConf/compositor plugin wording) may no longer match current architecture.

- **Study notes**
  - Audit `fuzzy` and untranslated/near-duplicate variants first.
  - Separate still-active strings from historical `#~` before any quality pass.
  - For modernization research, map GConf-era strings to current GSettings/Wayland-era equivalents where possible.

