# Research: sources/desktop/gtk/po/or.po

Source group: `group-010690-abf20046f611`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/po/or.po`

**Purpose**
- Oriya (`or`) localization catalog for GTK/GDK strings (UI labels, CLI help, errors, accessibility text, printing/file chooser text, paper sizes, input methods, etc.).
- Maps upstream `msgid` English strings to Oriya `msgstr` for runtime i18n via gettext.

**Important symbols / configuration**
- PO header metadata is present and meaningful:
  - `Language: or`
  - `Plural-Forms: nplurals=2; plural=(n!=1);`
  - `POT-Creation-Date: 2013-03-13`
  - `PO-Revision-Date: 2013-03-15`
- Uses `msgctxt` heavily (`keyboard label`, `Action name`, `Stock label`, `print operation status`, etc.) to disambiguate identical English source strings by UI context.
- Includes pluralized entries via `msgid`/`msgid_plural` with `msgstr[0]`, `msgstr[1]`.
- Contains many mnemonic/accelerator markers (`_` in labels), format placeholders (`%s`, `%d`, `%H:%M`, `%Y`), and locale control directives (e.g., `calendar:MY`, `calendar:week_start:0`, `default:mm`, `default:LTR`).
- Has obsolete/legacy translations (`#~ ...`) and at least one fuzzy-marked legacy entry.

**Dependencies**
- Depends on gettext toolchain and GTK runtime localization loading.
- Bound to GTK source references noted in comments (`#: ../gtk/...`, `../gdk/...`, `../modules/...`), so msgid drift in upstream code affects validity.
- Correct behavior depends on preserving printf/strftime specifiers and accelerator semantics expected by GTK widgets/dialogs.

**Integration role**
- Acts as the Oriya language resource for a broad GTK surface area:
  - Core toolkit UI
  - Accessibility actions
  - File chooser / recent files
  - Printing backends (CUPS, file, lpr, test, papi)
  - Input methods and keyboard labels
- Likely compiled into `.mo` and loaded according to locale at runtime.

**Risks**
- Potential placeholder mismatch risk in translated strings with `%` formats if edited incorrectly.
- Mnemonic collisions or misplaced `_` can degrade keyboard navigation/accessibility.
- Some terms appear inconsistent/possibly awkward in domain-specific contexts (technical printer/color/backend terminology); quality may vary across old entries.
- Obsolete blocks (`#~`) indicate historical carryover; if not maintained, can confuse reviewers during updates.
- Very old catalog vintage (2013) suggests possible coverage gaps against newer GTK msgids.

**Study notes**
- When reviewing/updating, prioritize:
  - `msgctxt`-sensitive strings
  - Plural entries
  - Formatter-bearing strings (`%s`, `%d`, time/date formats)
  - Mnemonic-bearing labels (`_...`)
- Validate with `msgfmt --check` (format and syntax) and ideally UI spot checks for accelerators and truncation.
- Keep locale directives (`calendar:*`, `default:mm`, digit format msgctxt entries) exactly conformant to expected token formats; incorrect tokens break behavior rather than just wording.

