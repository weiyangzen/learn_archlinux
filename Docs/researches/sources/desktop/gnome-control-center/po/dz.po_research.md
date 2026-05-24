# Research: sources/desktop/gnome-control-center/po/dz.po

Source group: `group-010164-6993b62e6cc6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-control-center/po/dz.po`

### Purpose
Dzongkha (`dz`) gettext catalog for GNOME Control Center. It localizes UI strings, dialog text, errors, command-line help, and schema descriptions across many capplets (appearance, keyboard, mouse, sound, network, display, etc.).

### Important symbols/configuration
- Header metadata:
  - `Project-Id-Version`, creation/revision dates, translator/team, charset UTF-8.
  - `Plural-Forms: nplurals=2; plural=(n!=1);` defines plural rule behavior.
- Core localization units:
  - `msgid` / `msgstr` pairs.
  - `msgid_plural` with `msgstr[0]`, `msgstr[1]`.
- Format/control markers that must stay structurally valid:
  - `#, c-format` entries with `%s`, `%d`, etc.
  - UI mnemonics via `_` in labels.
  - Markup-bearing strings (`<b>`, `<span ...>`) and escaped newlines.
- Large `#~` obsolete block at end preserves old/removed translations.

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and GNOME i18n build flow.
- Source code and UI definition files referenced by comments (`#: ...`) from C, Glade, desktop/schema templates.
- Runtime gettext lookup from `gnome-control-center` domain for locale `dz`.

### Integration role
This file is the Dzongkha language layer for control-center UX. It is consumed at build/install time into compiled message catalogs and used at runtime to render localized labels, warnings, and settings descriptions across the control-center modules.

### Risks
- Placeholder drift risk (`%s/%d`, plural forms) can cause runtime formatting issues.
- Mnemonic collisions or misplaced `_` can hurt keyboard navigation.
- Markup mismatch (`<b>...</b>`, spans) can break UI rendering.
- Some translations appear old (2008 metadata; legacy GNOME components in strings), so semantic staleness is likely versus newer UI behavior.
- Very broad file scope increases regression blast radius from small edits.

### Study notes
- Prioritize validation with `msgfmt --check-format` and plural/mnemonic review.
- Audit `c-format` and markup strings first, then high-frequency capplets (appearance/keyboard/mouse/sound).
- Treat `#~` entries as historical; active quality work should target non-obsolete entries only.

