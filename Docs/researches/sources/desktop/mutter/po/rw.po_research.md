# Research: sources/desktop/mutter/po/rw.po

Source group: `group-011611-90722a22a3c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/po/rw.po`

**Purpose**
- Kinyarwanda gettext catalog for Metacity-era window-manager strings (UI labels, errors, keybinding/schema help text, theme parser diagnostics, session/X11/runtime messages).
- Localizes text emitted from many modules referenced in `#:` comments (`theme-parser.c`, `theme.c`, `prefs.c`, `menu.c`, `session.c`, `xprops.c`, etc.).

**Important symbols/configuration**
- PO header indicates old baseline: `Project-Id-Version: metacity 2.12`, `POT-Creation-Date: 2005-09-19`, `Language: rw`.
- Heavy use of `#, fuzzy` markers: many entries are provisional and may be low-confidence.
- Includes many format-sensitive strings (`%s`, `%d`, `%g`, `%ld`) and accelerator-marked menu labels (`_Close`, `Mi_nimize`, etc.).
- Contains GConf schema/help text (`metacity.schemas.in.h`) for behavior options and keybindings.

**Dependencies**
- GNU gettext PO pipeline (`msgid`/`msgstr`, merge with POT at build/release time).
- Upstream source string stability from referenced C files.
- GNOME/Metacity config vocabulary (GConf keys, workspace/keybinding semantics).

**Integration role**
- Acts as locale resource consumed at runtime when `LANG=rw` (or compatible locale), affecting shell/window-manager menus, dialogs, warnings, and parser errors.

**Risks**
- Very high translation debt: many fuzzy entries and multiple empty/partial translations.
- Placeholder or accelerator mismatch risk (`%` specifiers / `_` mnemonics) can cause broken output or poor UX.
- Terminology inconsistency likely, especially in long technical schema descriptions.
- Catalog appears very old vs modern Mutter codepaths, so drift/staleness is probable.

**Study notes**
- Prioritize `msgfmt --check --check-format` and fuzzy-count triage.
- Audit critical runtime/error strings first (crash/session/theme parse paths).
- Compare with newer locale files (e.g., `si.po`) to identify feature-surface growth and missing rw coverage.

---

## `sources/desktop/mutter/po/si.po`

**Purpose**
- Sinhala gettext catalog for a newer Metacity snapshot (2007), covering window management UI, diagnostics, schema descriptions, and theme/viewer tooling text.

**Important symbols/configuration**
- Header: `POT-Creation-Date: 2007-08-17`, `Language: si`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
- Contains translator guidance comments for menu strings (“Translate same as libwnck”).
- Expanded feature surface vs older catalogs: compositing manager, focus policies, raise-on-click behavior, directional screen-edge move commands, app-window cycling bindings.
- Many strings still untranslated (`msgstr ""`), though core UI labels have Sinhala translations.

**Dependencies**
- Gettext tooling and PO merge workflow.
- Upstream string set from Metacity modules (`keybindings`, `prefs`, `theme-parser`, `theme`, `window-props`, etc.).
- Correct handling of format placeholders and keyboard mnemonics in localized text.

**Integration role**
- Provides Sinhala locale text for menu actions, dialogs, config descriptions, and detailed diagnostics in window-manager and theme tooling contexts.

**Risks**
- Partial localization: untranslated schema/help text leaves mixed-language UX.
- Placeholder integrity risk across many `c-format` messages.
- Accelerator collisions/awkward mnemonics possible in translated menu items.
- Long technical strings increase chance of stale semantics after upstream changes.

**Study notes**
- Validate with `msgfmt --check-format`; then measure untranslated/fuzzy rates.
- Focus first on high-visibility strings (`menu.c`, `frames.c`, `metacity-dialog.c`) and safety-critical diagnostics.
- Keep terminology consistent across workspace/focus/keybinding vocabulary before bulk completion.

