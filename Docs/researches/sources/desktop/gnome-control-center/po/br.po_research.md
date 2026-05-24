# Research: sources/desktop/gnome-control-center/po/br.po

Source group: `group-010160-48f6a233718f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/po/br.po`

**Purpose**
- Breton (`br`) gettext catalog for GNOME Control Center UI text.
- Maps English source strings (`msgid`) to Breton translations (`msgstr`) across many panels (background, network, printers, privacy, users, etc.).
- Includes translator metadata and revision headers for localization tracking.

**Important symbols/configuration**
- PO header fields define locale behavior and catalog metadata:
  - `Language: br`
  - `Content-Type: text/plain; charset=UTF-8`
  - `Plural-Forms: nplurals=2; plural=n > 1;`
- Core PO constructs used heavily:
  - `msgid` / `msgstr` translation pairs
  - `msgctxt` for disambiguation (same English text in different UI contexts)
  - `#, c-format` markers for format-string safety
  - `#, fuzzy` markers for uncertain/outdated translations
  - `#~` obsolete entries retained for history
- Source references (`#:`) map each string to specific GNOME source/UI files.

**Dependencies**
- GNU gettext toolchain (`msgfmt`, merge/update flows) and PO parsing rules.
- Upstream GNOME Control Center message templates (`.pot`) and referenced C/UI sources.
- Runtime locale loading in GNOME desktop environment.

**Integration role**
- Acts as one locale pack input in the i18n build pipeline.
- UI panels consume these translations at runtime via gettext domain lookup.
- Because references span almost all settings panels, this file is a cross-cutting localization asset for the whole app.

**Risks**
- Many untranslated entries (`msgstr ""`) indicate incomplete localization coverage.
- `fuzzy` entries can ship semantically incorrect or stale text if not reviewed.
- Format/placeholder and accelerator risks:
  - `%s`, `%d`, plural forms, and `c-format` strings must preserve placeholders.
  - `_` mnemonic markers must remain valid and non-conflicting in translated UI.
- Context-sensitive terms (`msgctxt`) can regress if merged incorrectly.
- Old metadata dates suggest potential drift from newer upstream strings.

**Study notes**
- Prioritize audit of: empty `msgstr`, `fuzzy`, and `c-format` entries.
- Validate plural handling against Breton grammar (`n > 1`) in pluralized messages.
- Run gettext QA checks (`msgfmt --check`) during updates.
- Review obsolete `#~` strings only as migration hints; they are not active translations.

