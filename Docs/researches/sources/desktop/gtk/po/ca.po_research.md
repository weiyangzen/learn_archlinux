# Research: sources/desktop/gtk/po/ca.po

Source group: `group-010638-2e78760d8196`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/po/ca.po`

- **Purpose**
  - Catalan (`ca`) gettext catalog for GTK/GDK/GSK and GTK tooling UI/error strings.
  - Localizes runtime messages across backends (X11/Wayland/Win32/macOS/Android), widgets, accessibility labels, print dialogs, inspector, and CLI tools.
  - Includes both active entries and obsolete historical entries (`#~`) for translation history.

- **Important symbols/configuration**
  - PO header defines localization contract: `Language: ca`, `Plural-Forms: nplurals=2; plural=n != 1;`, UTF-8 charset, generator (`Poedit 3.6`), and sync dates (`POT-Creation-Date`, `PO-Revision-Date`).
  - Core gettext structures used throughout: `msgid`, `msgstr`, `msgctxt`, `msgid_plural`, `msgstr[0/1]`, source refs (`#:`), format flags (`#, c-format`).
  - High-sensitivity format entries include positional and typed placeholders (`%s`, `%d`, `%u`, `%p`, `%zu`, `%1$s/%2$s`, `%d%%`).
  - Contains functional pseudo-strings that must stay exact-patterned, not free translation, e.g. `calendar:week_start:*`, `calendar:MY|YM`, `default:mm|default:inch`, time/strftime patterns.

- **Dependencies**
  - Depends on GNU gettext tooling/validation (`msgfmt`-style semantics), GTK source msgids, and locale behavior.
  - Semantically coupled to many C/UI files cited in references; translation correctness relies on code-side expected placeholders and contexts.
  - Uses accelerator conventions (`_Open`, `_Cancel`) and keyboard label contexts that interact with GTK shortcut rendering.

- **Integration role**
  - Loaded by GTK i18n at runtime to render Catalan UI text, diagnostics, tool output, accessibility role/action names, and print/backend dialogs.
  - Impacts both end-user UX and debuggability (error messages/tool CLI output) for Catalan environments.

- **Risks**
  - Placeholder mismatch risk in `c-format` messages can cause runtime formatting errors.
  - Accelerator key conflicts or misplaced underscores can break mnemonic UX.
  - Context-sensitive terms (`msgctxt`) may drift if reused inconsistently.
  - Directive-like strings (`calendar:*`, `default:mm`) can silently break behavior if translated incorrectly.
  - Very broad surface area increases regression risk when upstream msgids change.

- **Study notes**
  - Prioritize validation of `c-format`, plural forms, and accelerator uniqueness.
  - Audit context-heavy blocks: keyboard labels, accessibility roles/actions, printing options, and OpenType feature names.
  - Review obsolete (`#~`) entries to understand recent upstream churn and potential future reactivation.
  - Keep glossary consistency (top comments) since terminology is reused across many widgets/backends.

