# Research: sources/desktop/gnome-control-center/po/mg.po

Source group: `group-010172-9e375c59f8bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/desktop/gnome-control-center/po/mg.po](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/po/mg.po)

**Purpose**
- Malagasy (`mg`) gettext catalog for GNOME Control Center UI strings (legacy GNOME 2 era).
- Localizes labels, dialogs, errors, accessibility prompts, schema descriptions, and desktop entry text across many control-center modules.

**Important symbols / configuration**
- PO header metadata defines locale behavior:
  - `Language: mg`
  - `Content-Type: text/plain; charset=UTF-8`
  - `Plural-Forms: nplurals=2; plural=n>1;`
- Core PO structures used heavily:
  - `msgid`/`msgstr` pairs
  - plural entries via `msgid_plural` + `msgstr[0|1]`
  - flags like `#, c-format` and `#, fuzzy`
- Many strings preserve UI semantics requiring exact syntax:
  - printf placeholders (`%s`, `%d`, `%u`)
  - mnemonic markers (`_File`, `_Open`, etc.)
  - inline markup (`<b>`, `<small>`, `<span ...>`), escaped quotes, and multiline strings.

**Dependencies**
- Consumed by gettext/libintl at runtime or build-time MO compilation.
- Coupled to source strings from many components (`capplets/*`, `gnome-settings-daemon/*`, `schemas/*`, `typing-break/*`, `vfs-methods/*`).
- Depends on stable upstream `msgid` keys; any source-string drift invalidates translations.

**Integration role**
- Central i18n layer for Malagasy across control-center modules.
- Bridges UI definitions from C, Glade, desktop files, and schema descriptors into one locale catalog.
- Affects user-visible behavior clarity for settings, warnings, and accessibility workflows.

**Risks**
- `fuzzy` entries indicate potentially unreviewed/approximate translations.
- Placeholder/mnemonic/markup mismatches can cause runtime format errors or broken UI labels.
- Old domain vocabulary (Bonobo, XFree, GNOME 2 stack) suggests historical strings that may be stale if reused in newer contexts.
- Inconsistent wording across modules can reduce UX coherence.

**Study notes**
- Validate with `msgfmt --check` to catch format/plural/markup issues.
- Prioritize reviewing `fuzzy` entries and accelerator underscores for collisions.
- If modernizing, compare against current upstream POT before editing to avoid translating obsolete strings.


