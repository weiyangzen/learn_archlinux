## `sources/desktop/gnome-control-center/po/id.po` (chunk 1/2)

### Purpose
Indonesian (`id`) gettext catalog for `gnome-control-center` (GNOME Settings). It localizes UI text across many panels (Apps, Network, Power, Privacy, Users, etc.) by mapping English `msgid` to Indonesian `msgstr`.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: gnome-control-center gnome-49`
  - `POT-Creation-Date: 2026-01-05`
  - `PO-Revision-Date: 2026-01-15`
  - `Language: id`
  - `Plural-Forms: nplurals=1; plural=0;`
- Translation structures used heavily:
  - `msgid` / `msgstr`
  - `msgid_plural` with `msgstr[0]` (single plural rule for Indonesian)
  - `msgctxt` for disambiguation (e.g., security/state/keyboard contexts)
- Source references (`#:`) point to `.blp`, `.ui`, `.c`, `.desktop.in`, `.xml.in` files, showing broad coverage of UI and desktop metadata.
- Mnemonic markers (`_`) and markup strings (`<b>`, `<a href=...>`) appear throughout.

### Dependencies
- GNU gettext toolchain (`msgfmt`, `xgettext`, merge/update flow).
- GNOME control center runtime that loads locale catalogs by domain.
- String consumers across GTK/Libadwaita UI definitions and C code (format strings, placeholders, plural handling).

### Integration role
This file is a localization boundary between core code/UI resources and Indonesian end users. It affects:
- Settings panel labels, toggles, dialogs, errors, policy prompts.
- Keyboard shortcut names and accessibility text.
- Security/privacy wording and network/authentication flows.
- Search keywords in `.desktop` entries (discoverability in shell search).

### Risks observed in this chunk
- High regression surface: one PO file touches many modules.
- Placeholder/markup safety risk (`%s`, `%d`, `%u`, HTML-like tags) if mismatched.
- Mnemonic collisions or missing `_` can break/alter keyboard access behavior.
- Terminology consistency risk across domains (security, networking, admin flows).
- Some visible likely typo/quality issues in translations (string-level QA needed).
- Chunk is partial (ends mid-entry), so full-file consistency cannot be concluded here.

### Study notes
- Validate with strict checks: `msgfmt --check --check-format`.
- Audit for:
  - format specifier parity,
  - intact markup/tags,
  - mnemonic uniqueness in same dialog scope,
  - consistent technical terms (e.g., “secure boot”, “sandbox”, “hotspot”).
- Because this spans critical UX/security text, prioritize review of auth, encryption, permissions, and destructive-action dialogs first.
