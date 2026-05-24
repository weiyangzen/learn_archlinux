# Research: sources/desktop/mutter/po/dz.po

Source group: `group-011587-f9e3a19c78af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/po/dz.po`

**Purpose**
- Dzongkha (`dz`) gettext catalog for Metacity/Mutter-facing UI and error strings.
- Localizes window-manager UI text, keybinding/schema descriptions, diagnostics, theme parser errors, and theme viewer strings.

**Important symbols / configuration**
- PO header metadata:
  - `Project-Id-Version: metacity.HEAD.dz`
  - `Language: dz`
  - `Content-Type: text/plain; charset=utf-8`
  - `Plural-Forms: nplurals=2; plural=(n!=1);`
- Uses standard PO units: `msgid` (source) and `msgstr` (translation).
- Contains many `#, c-format` entries, so placeholders like `%s`, `%d`, `%g`, `%lu`, `%lx` must remain structurally valid.
- Source references (`#:`) map strings to C/XML/schema files under `src/` (for traceability during extraction/update).

**Dependencies**
- GNU gettext toolchain (`xgettext/msgfmt/msgmerge`) and runtime locale loading.
- Upstream message IDs from Metacity/Mutter sources; exact `msgid` text is the lookup key.
- UI consumers include menu/keybinding labels, schema help text, runtime warnings/errors, theme parser, and theme viewer.

**Integration role**
- Part of i18n resource set: compiled to binary `.mo` and loaded when locale is Dzongkha.
- Bridges low-level WM internals (theme parser/session/X11 diagnostics) and user-visible localization.
- Helps keep translated accelerator labels and workspace/menu actions consistent with desktop behavior.

**Risks**
- Very old catalog metadata (2007-era) suggests potential drift from current code/message IDs.
- Large volume of repetitive keybinding/schema text increases chance of partial staleness or fuzzy mismatch.
- `c-format` or accelerator marker mistakes can cause runtime formatting/UI issues.
- Translation consistency risk across related modules (Metacity-era naming inside Mutter tree).

**Study notes**
- Prioritize validation with `msgfmt --check` to catch format-specifier errors.
- Compare against current POT/updated catalogs to measure obsolete/missing/fuzzy coverage.
- Spot-check high-impact areas: keybindings, error dialogs, theme parsing errors, and menu accelerators.
- Treat this file as legacy-compatibility-heavy localization data, not executable logic.

