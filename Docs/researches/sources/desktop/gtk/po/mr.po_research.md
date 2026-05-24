# Research: sources/desktop/gtk/po/mr.po

Source group: `group-010682-4a0cd4742222`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/mr.po`

- **Purpose**
  - Marathi (`mr`) gettext catalog for GTK/GDK user-facing strings: dialogs, menus, accessibility labels, file chooser, printing, inspector, input methods, and backend error/status messages.
  - Provides runtime localization for both toolkit widgets and GTK helper tools (`gtk-launch`, `updateiconcache`, print backends, etc.).

- **Important symbols / configuration**
  - PO header metadata defines locale and tooling:
    - `Language: mr`
    - `Plural-Forms: nplurals=2; plural=(n!=1);`
    - `POT-Creation-Date: 2014-09-19`, `PO-Revision-Date: 2014-09-20`
  - Uses `msgctxt` heavily for disambiguation (e.g., `keyboard label`, `Stock label`, `Action name`, `Color name`, `paper size`).
  - Includes pluralized entries with `msgid_plural` + indexed `msgstr[n]`.
  - Preserves UI mnemonics via underscore markers (`_Open`, `_Save`) and format placeholders (`%s`, `%d`, `%p`, `%Y`, etc.) that must remain structurally compatible.

- **Dependencies**
  - Consumed by gettext/libintl at build/runtime from GTK domains.
  - Coupled to source references across many modules (`gdk`, `gtk`, `modules/printbackends/*`, inspector UI headers).
  - Depends on stable placeholder semantics from upstream C/UI code (format strings, accelerator conventions, context keys).

- **Integration role**
  - Acts as the Marathi localization layer for a broad cross-section of GTK 3-era APIs and UI assets, including deprecated stock/action strings and newer UI resource header strings.
  - Supports platform-specific code paths (X11, Win32, CUPS/cloudprint/file/lpr/papi print backends) through translated diagnostics/options.

- **Risks / quality concerns**
  - Mixed legacy and newer punctuation/ellipsis forms (`...` vs `…`) can create UI inconsistency.
  - Some translations keep English tokens unchanged (common for key labels), which may be intentional but reduces localization depth.
  - Large catalog size and broad module spread increase risk of placeholder or mnemonic drift if upstream strings change.
  - Presence of obsolete entries (`#~`) and prior fuzzy history indicates maintenance burden and potential stale translations.

- **Study notes**
  - When reviewing/updating, verify:
    - Placeholder parity (`%` tokens, ordering like `%1$s`) and plural indexing correctness.
    - Mnemonic uniqueness/conflicts in the same dialog scope.
    - Context-sensitive terms (`msgctxt`) before reusing translations.
  - Pay attention to calendar/format control strings (`calendar:*`, `%d` vs `%Id`, `default:mm`, `default:LTR`) since incorrect values can break behavior, not just wording.

