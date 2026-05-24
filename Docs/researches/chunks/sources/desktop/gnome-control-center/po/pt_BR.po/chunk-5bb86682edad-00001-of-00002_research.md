### `sources/desktop/gnome-control-center/po/pt_BR.po` (chunk `00001/00002`)

**Purpose**
- Brazilian Portuguese (`pt_BR`) localization catalog for GNOME Control Center UI text.
- Maps English `msgid` strings to Portuguese `msgstr` across many panels (Apps, Network, Privacy, Power, Printers, System, etc.).

**Important symbols/configuration observed**
- Standard PO header metadata is present and current for this snapshot:
  - `Project-Id-Version: gnome-control-center`
  - `POT-Creation-Date: 2026-02-09`
  - `PO-Revision-Date: 2026-02-09`
  - `Language: pt_BR`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
- Damned Lies workflow metadata exists (`X-DL-*`, `X-DamnedLies-Scope: partial`, `X-DL-State: Translating`).
- Uses key gettext constructs:
  - `msgctxt` for disambiguation
  - `msgid_plural` + `msgstr[0]/[1]` for pluralization
  - `#, c-format` entries with runtime placeholders
  - Source references (`#:`) into `.blp`, `.ui`, `.c`, `.desktop.in`, `.xml.in`.

**Dependencies**
- Depends on GNU gettext tooling and GNOME build/i18n pipeline (`msgfmt`, domain loading at runtime).
- Text is coupled to source UI definitions and code paths in many modules (e.g., `panels/*`, `shell/*`).
- Must stay format-compatible with GTK/Adwaita markup and C formatting.

**Integration role**
- Central locale resource consumed by GNOME Settings when system language is `pt_BR`.
- Controls user-facing labels, dialogs, warnings, search keywords, accessibility/keyboard terminology, and policy/auth prompts.

**Risks / quality hotspots**
- Placeholder and markup safety: `%s/%d`, `<b>…</b>`, `<a href=…>`, XML entities (`&amp;`) must remain intact.
- Mnemonic markers (`_`) can conflict or be lost, affecting keyboard navigation.
- Terminology consistency risk across very broad domains (network/security/system/admin/privacy).
- Since this is chunked and marked `partial`, completeness cannot be validated from this segment alone.
- Chunk ends mid-entry, so final parse correctness depends on the next chunk.

**Study notes**
- This file is high-impact for UX correctness; translation regressions surface immediately across settings panels.
- Good review targets: plural rules, c-format validation, mnemonic collisions, and policy/security wording clarity.
- Use automated linting (`msgfmt --check`) and targeted UI smoke checks in high-risk panels (Network, Privacy, Users, Power).
