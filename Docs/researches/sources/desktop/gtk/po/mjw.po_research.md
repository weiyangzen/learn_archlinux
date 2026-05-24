# Research: sources/desktop/gtk/po/mjw.po

Source group: `group-010678-b19f0c8c0497`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/po/mjw.po`

**Purpose**
- GNU gettext PO catalog for GTK in Karbi (`Language: mjw`).
- Localizes user-visible GTK/GDK/UI/tooling strings (dialogs, accessibility labels, file chooser, print stack, inspector, media/tool errors).

**Important Symbols / Configuration**
- Header metadata:
  - `Project-Id-Version: gtk master`
  - `POT-Creation-Date: 2019-08-04`
  - `PO-Revision-Date: 2019-08-04`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `Content-Type: text/plain; charset=UTF-8`
- Gettext structures used heavily:
  - `msgid` / `msgstr`
  - `msgctxt` (e.g. `keyboard label`, `Action name`, `paper size`)
  - plural entries with `msgid_plural` + `msgstr[0]`/`msgstr[1]`
  - `#, c-format` entries with runtime format placeholders (`%s`, `%d`, `%p`, `%lu`, etc.)
- Locale-control strings that must stay protocol-like (not free text): examples include `calendar:MY`, `calendar:week_start:0`, `default:mm`, `default:LTR`, `%d`-style date/time format tokens.

**Dependencies**
- Depends on gettext/msgfmt toolchain semantics and GTK i18n loading.
- Bound to GTK source message keys referenced in comments (`#: gtk/...`, `gdk/...`, `modules/...`).
- Interacts with runtime accelerator parsing (`_` mnemonics), key labels, and format-string substitution from C code.

**Integration Role**
- Acts as the `mjw` locale layer across almost all GTK subsystems: input/clipboard/DnD, dialogs, inspector, printing backends (CUPS/file/LPR/cloud), media, and CLI tools.
- Runtime behavior: if locale is `mjw`, GTK resolves matching `msgid` keys to this catalog; empty translations fall back to source language.

**Risks**
- Large number of empty `msgstr ""` entries -> mixed-language UI and incomplete localization.
- `c-format`/plural mistakes can cause runtime formatting errors or broken output.
- Mnemonic conflicts (`_X`) can create duplicate shortcuts in menus/dialogs.
- Special control entries (`calendar:*`, `default:*`, strftime patterns) are fragile; wrong values break behavior.
- Catalog age (2019) suggests drift risk against newer GTK strings.

**Study Notes**
- Validate with `msgfmt --check --statistics mjw.po` to catch format/plural issues early.
- Prioritize high-frequency UX domains first: file chooser, common buttons (`_Open`, `_Save`, `_Cancel`), error paths.
- Review context-sensitive keys (`msgctxt`) carefully; same English text can require different translations.
- Keep placeholders and ordering intact; only translate human-readable parts.

