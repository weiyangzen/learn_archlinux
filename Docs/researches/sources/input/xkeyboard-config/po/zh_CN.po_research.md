# Research: sources/input/xkeyboard-config/po/zh_CN.po

Source group: `group-022845-872ca1cebab3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/xkeyboard-config/po/zh_CN.po`

**Purpose**
- Simplified Chinese gettext catalog for `xkeyboard-config`.
- Localizes keyboard model names, layout names, language labels, and XKB option descriptions shown in UI layers that consume XKB metadata.

**Important symbols / configuration**
- Standard PO header fields are present: `Project-Id-Version: 2.46.99`, `POT-Creation-Date: 2026-02-04`, `PO-Revision-Date: 2026-02-06`, `Language: zh_CN`, `Plural-Forms: nplurals=1; plural=0;`.
- Source references (`#: rules/base.xml:...`, `rules/base.extras.xml:...`) map each `msgid` back to XKB rule XML.
- Translator policy comments at file top are significant and operational:
  - Keep brand/model naming consistent for UI sorting/discoverability.
  - Prefer minimal translation for hardware model strings.
  - Follow key-name terminology conventions (explicit guidance for arrow/space/menu key wording).
- Contains active entries plus obsolete history (`#~ ...`) and fuzzy-marked legacy translations.

**Dependencies**
- Gettext toolchain and PO editors (header shows `Poedit 3.8`).
- Upstream XKB rule definitions in `rules/base.xml` and `rules/base.extras.xml`.
- Build/release pipeline that compiles/installs locale catalogs for downstream desktop/input configuration tools.

**Integration role**
- Acts as localization layer between upstream English XKB identifiers and Chinese UI presentation.
- Critical for keyboard selection UX, especially in long model/layout lists where naming consistency affects lookup and sort behavior.

**Risks**
- Terminology drift and inconsistency across thousands of entries can degrade UX.
- Some entries in the provided content appear potentially inconsistent or typo-prone (examples worth audit):
  - `Hewlett-Packard Omnibook XE3 GF` → translated as `XE3 CF`.
  - `Polish (legacy)` → translated as `瑞士语（传统）`.
  - `Bosnian (US, with Bosnian digraphs)` → translated with `罗马尼亚二重字`.
- Obsolete/fuzzy blocks can reintroduce outdated wording if reused without review.
- Mixed strategy (translated brand names vs untranslated models) needs strict consistency enforcement to avoid duplicate-like list entries.

**Study notes**
- Treat this file as a high-volume terminology dataset, not prose translation.
- For future research/QA, prioritize:
  - Consistency checks by prefix group (brand/language families).
  - Mismatch scans where `msgid` tokens (model codes, locale names) are altered unexpectedly in `msgstr`.
  - Validation of key-option phrasing against the top-of-file translator rules.

