# Research: sources/desktop/gnome-control-center/po/mjw.po

Source group: `group-010173-d0c173947eec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-control-center/po/mjw.po`

### Purpose
Karbi (`Language: mjw`) gettext catalog for GNOME Control Center UI strings.  
It maps upstream `msgid` English strings to `msgstr` Karbi translations used across most settings panels (applications, network, power, users, printers, accessibility, etc.).

### Important symbols / configuration
- Header metadata defines catalog behavior:
  - `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`
  - `Language: mjw`
  - `Plural-Forms: nplurals=2; plural=(n!= 1);`
- Standard gettext constructs are heavily used:
  - `msgid` / `msgstr`
  - plural entries: `msgid_plural` + `msgstr[0]`, `msgstr[1]`
  - context disambiguation: `msgctxt` (for ambiguous terms like “Search”, “None”, “Low”, etc.)
  - `#, c-format` entries requiring format placeholder preservation (`%s`, `%d`, etc.)
- Source references (`#:`) tie each string to specific C/UI files for GNOME panels.

### Dependencies
- GNU gettext tooling (`msgfmt`, `xgettext`, merge/update flow with POT templates).
- GNOME Control Center source/UI IDs referenced in comments.
- Runtime locale loading in GNOME session for `mjw`.

### Integration role
This file is a localization boundary artifact: translators can update UI text without touching panel code.  
During build/release, it compiles into MO data consumed by GNOME Settings at runtime, enabling Karbi UI coverage across the app.

### Risks
- Many `msgstr ""` are still untranslated, so users will see fallback English in large parts of UI.
- Mixed translation style: some strings are localized, others left as English loan words, which may reduce consistency.
- Placeholder/markup sensitivity:
  - `%` format tokens, accelerators (`_`), and markup (`<a href=...>`) must be preserved exactly.
- Plural entries include some empty translations; this can produce awkward/incorrect runtime grammar.
- Obsolete (`#~`) entries exist; they are harmless but can distract maintenance unless periodically cleaned.

### Study notes
- Prioritize untranslated security/privacy/account/network flows first (highest user-impact and risk).
- Validate with `msgfmt --check` to catch format/plural/accelerator issues.
- Build a glossary for repeated terms (`Settings`, `Privacy`, `Search`, `Lock`, `Profile`, `Connected`) to enforce consistency.
- Review context-heavy strings (`msgctxt`) before translating to avoid wrong term reuse across panels.

