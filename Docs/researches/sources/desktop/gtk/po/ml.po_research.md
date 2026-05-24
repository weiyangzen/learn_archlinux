# Research: sources/desktop/gtk/po/ml.po

Source group: `group-010680-ea1503cfd3c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/ml.po`

**Purpose**
- Malayalam (`Language: ml`) gettext catalog for GTK UI/runtime strings, including core GTK widgets, accessibility labels, file chooser, print stack, inspector tooling, and backend error messages.
- Maps English `msgid` to Malayalam `msgstr`, with contextual translations via `msgctxt` (for keyboard labels, action names, print options, etc.).

**Important Symbols / Configuration**
- Header metadata drives gettext behavior:
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - UTF-8 encoding and project/version timestamps.
- Rich use of:
  - `msgctxt` to disambiguate same English text in different UI contexts.
  - `c-format` markers for printf-style placeholders (`%s`, `%d`, `%u`, etc.).
  - `msgid_plural` with indexed `msgstr[0]`, `msgstr[1]`.
- Contains many `#, fuzzy` entries and many empty `msgstr ""` entries (untranslated).

**Dependencies**
- Depends on GTK source string extraction (from many C/UI files referenced by `#:` comments).
- Consumed by gettext tooling (`msgfmt`, PO editors like Poedit) and GTK locale-loading at runtime.
- Quality depends on format-string parity and plural rule correctness with upstream POT updates.

**Integration Role**
- User-facing localization layer across desktop UX paths:
  - Input/accessibility actions
  - Dialog/button labels
  - File chooser and places sidebar
  - Printing backends (CUPS, file, cloud, test)
  - GTK Inspector/debug UI
- Acts as a stability boundary: incorrect translation here can break UI clarity or formatted output even when core code is correct.

**Risks**
- `fuzzy`/missing translations cause fallback to English and mixed-language UI.
- Placeholder mismatch risk in `c-format` strings (runtime formatting issues if `%` tokens diverge).
- Context-sensitive strings (`msgctxt`) can be mistranslated if treated as generic text.
- Keyboard label strings and accelerator mnemonics (`_`) require strict preservation semantics.
- Unicode typography changes (curly quotes, ellipsis, en-dash, multiplication sign) may be inconsistent with legacy translations.

**Study Notes**
- Prioritize auditing:
  - `fuzzy` entries
  - empty `msgstr`
  - all `c-format` entries
  - pluralized strings
- Validate with gettext checks (`msgfmt --check`) and GTK UI smoke tests in Malayalam locale.
- For future updates, diff against new POT revisions and re-verify context-heavy domains first (file chooser, printing, inspector).

