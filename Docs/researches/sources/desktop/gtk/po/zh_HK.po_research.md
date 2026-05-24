# Research: sources/desktop/gtk/po/zh_HK.po

Source group: `group-010712-bb51e6da9560`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/zh_HK.po`

### Purpose
Traditional Chinese (Hong Kong) gettext catalog for GTK (header shows `gtk+ 3.3.11`, PO revision 2014-09-14). It localizes user-facing strings across GDK/GTK core, accessibility, file chooser, print stack, inspector, input methods, and utility tools.

### Important Symbols / Configuration
- PO metadata in header:
  - `Language: zh_HK`
  - `Plural-Forms: nplurals=1; plural=0;` (single plural form rule)
  - `X-Project-Style: gnome`
- Uses standard gettext entries:
  - `msgid` / `msgstr`
  - `msgctxt` for disambiguation (e.g., `keyboard label`, `Stock label`, `print operation status`)
  - `msgid_plural` with `msgstr[0]` according to plural rule
- Includes many accelerator-marked labels using `_` (mnemonics), and many `c-format` strings with positional placeholders (`%1$s`, `%2$d`, etc.).

### Dependencies
- Consumed by gettext/libintl at runtime/build time.
- Tied to source references from many GTK modules (`gdk/*`, `gtk/*`, `modules/printbackends/*`, inspector UI headers, deprecated widgets).
- Depends on locale selection (`zh_HK`) and correct msgctxt/msgid matching in compiled `.mo` output.

### Integration Role
- Provides locale layer for nearly all desktop interaction surfaces:
  - Core app/window options, error messages, keyboard labels
  - Accessibility action names/descriptions
  - File chooser, places sidebar, recent files
  - Printing dialogs/backends (CUPS/cloud/file/LPR/PAPI/test)
  - GTK Inspector and developer tooling
- Acts as a cross-cutting UX artifact rather than feature logic; translation quality directly affects clarity and accessibility.

### Risks
- Placeholder/format mismatch risk in `c-format` entries could cause runtime formatting issues.
- Mnemonic collisions or missing `_` handling can degrade keyboard accessibility.
- Terminology inconsistency (mix of “打印/列印”, “啟動/起動”, etc.) may create UX inconsistency.
- Old catalog vintage (2014) may lag newer GTK strings/features; untranslated/fuzzy drift likely in newer source baselines.
- Some translations appear semantically awkward/possibly incorrect in context (needs QA by native reviewers).

### Study Notes
- Prioritize auditing:
  - `c-format` entries (placeholder count/order/type)
  - `msgctxt`-sensitive duplicates (same English string, different context)
  - accelerator uniqueness in the same dialog/menu scope
- For modernization, compare against newer upstream zh_HK/zh_TW catalogs and run `msgfmt --check` plus UI-level mnemonic/accessibility review.
- Large coverage suggests this file is high leverage for perceived desktop quality but low risk to core program control flow.

