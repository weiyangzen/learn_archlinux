# Research: sources/desktop/gtk/po/as.po

Source group: `group-010628-7cc4b63c410b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/po/as.po`

**Purpose**
- Assamese (`as`) gettext catalog for GTK/GDK user-facing strings.
- Localizes runtime UI text, CLI help/options, accessibility action names, printing dialogs, file chooser flows, inspector UI, and error/status messages.

**Important symbols/configuration**
- PO header metadata:
  - `Language: as`
  - `Plural-Forms: nplurals=2; plural=(n!=1)`
  - `POT-Creation-Date` / `PO-Revision-Date` (2014-era snapshot)
- Uses contextual keys via `msgctxt` (for example: `keyboard label`, `Stock label`, `print operation status`, `Color name`), which disambiguate identical English `msgid`s.
- Contains formatter-sensitive entries:
  - C printf tokens: `%s`, `%d`, `%u`, `%p`, `%1$s`
  - time/date/strftime tokens: `%H:%M`, `%-I:%M %P`, `%Y`
  - control tokens that must stay exact: `calendar:MY`, `calendar:week_start:0`, `default:mm`, `default:LTR`.
- Includes many mnemonic-bearing labels using `_` (accelerators), plus obsolete entries marked `#~`.

**Dependencies**
- Consumed by gettext/libintl at build/runtime; tied to GTK source references (`gtk/*.c`, `gdk/*.c`, `modules/printbackends/*`, `resources/ui/*.ui.h`).
- Depends on locale rendering/input stack for Assamese script and digit behavior (`%d` vs `%Id` guidance in comments).

**Integration role**
- Core i18n asset for GTK desktop UX in Assamese across multiple subsystems:
  - input/accessibility labels
  - file chooser and places sidebar
  - printing backends/dialogs
  - inspector/dev tooling
  - legacy/deprecated GTK components.
- Breakage here directly affects end-user clarity, accessibility speech output, and correctness of dialog actions.

**Risks / quality flags**
- Several entries appear semantically risky or inconsistent:
  - Possible polarity inversion: “Do use the Wintab API [default]” translated with wording meaning “do not use”.
  - Multiple paper-size mappings look incorrect (`A10 -> A1`, `A6/A7/A8/A9 -> A1`, several `C* -> C5`), likely copy/paste defects.
  - Some strings remain English or partially untranslated (for example `GTK+ debugging flags to set`).
  - At least one mnemonic placeholder seems malformed (`Copy _Link Address` translation shows empty `(_ )`-style marker).
- Legacy age (2014) increases drift risk versus newer GTK strings/workflows.
- High placeholder density means translator edits can easily introduce runtime format/mnemonic bugs.

**Study notes**
- Prioritize validation passes for:
  - format specifier parity (`msgid` vs `msgstr`)
  - exact-token entries (`calendar:*`, `default:*`, strftime formats)
  - accelerator mnemonic uniqueness/correct `_` placement
  - `msgctxt`-specific consistency (same English token in different contexts).
- Audit obvious suspect clusters first: `paper_names_offsets.c`, command-line option descriptions, and printer/backend status strings.
- Treat `#~` obsolete messages as historical only; do not use for current behavior mapping.

