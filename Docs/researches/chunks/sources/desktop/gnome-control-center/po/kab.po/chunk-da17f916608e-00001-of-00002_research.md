## `sources/desktop/gnome-control-center/po/kab.po` (chunk `00001/00002`)

### Purpose
Kabyle (`kab`) localization catalog for GNOME Control Center (Settings), mapping English UI strings (`msgid`) to Kabyle translations (`msgstr`) across many panels (Applications, Network, Privacy, System, Accessibility, etc.).

### Important symbols/configuration
- PO header metadata includes:
  - `POT-Creation-Date: 2026-04-29`
  - `PO-Revision-Date: 2026-04-29`
  - `Language: kab`
  - `Plural-Forms: nplurals=2; plural=n>1;`
  - `X-DL-*` fields indicating GNOME Damned Lies workflow/state.
- Uses standard gettext constructs:
  - `msgctxt` for disambiguation.
  - `msgid_plural` + indexed `msgstr[0/1]` for plurals.
  - `#, c-format` entries requiring placeholder safety.
  - `#, fuzzy` markers indicating potentially stale translations.
- Source references (`#:`) point to `.blp`, `.ui`, `.c`, `.desktop.in`, policy files, showing full UI surface coverage.

### Dependencies
- GNU gettext toolchain at build/runtime.
- GNOME Control Center source string extraction templates (`.pot`).
- GNOME localization pipeline (Damned Lies metadata suggests upstream integration).

### Integration role
- Provides end-user Kabyle UI text in GNOME Settings.
- Influences labels, dialogs, warnings, accessibility text, and policy/auth prompts.
- Tightly coupled to source string IDs and formatting semantics from C/UI files.

### Risks observed in this chunk
- Multiple untranslated entries (`msgstr ""`) remain.
- Some `fuzzy` entries may be outdated after source changes.
- High risk of runtime/UI issues if placeholders/markup are mishandled:
  - `%s`, `%d`, `%u`, `%1$s` etc.
  - Inline markup (`<b>…</b>`, links) and mnemonic underscores (`_`).
- Plural correctness depends on strict adherence to Kabyle plural rule.
- This is a very large catalog; merge conflicts and drift are likely.

### Study notes
- Treat this chunk as a partial file view (not complete catalog).
- Prioritize QA on:
  - untranslated + fuzzy entries,
  - `c-format` and markup-bearing strings,
  - mnemonics collisions in same dialogs.
- Useful validation commands (when executing later): `msgfmt --check`, `msgattrib` filters for fuzzy/untranslated counts.
