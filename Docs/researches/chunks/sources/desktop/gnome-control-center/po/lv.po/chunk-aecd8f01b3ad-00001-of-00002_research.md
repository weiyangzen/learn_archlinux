## `sources/desktop/gnome-control-center/po/lv.po` (chunk 1/2)

**Purpose**
- Latvian (`lv`) gettext catalog for GNOME Control Center UI.
- Maps English source strings (`msgid`) to Latvian translations (`msgstr`) across many panels (Apps, Network, Privacy, Power, Printers, System, etc.).

**Important symbols / configuration**
- Standard PO header metadata: project id, bug URL, translator/team, revision dates.
- `Plural-Forms: nplurals=3; plural=(n%10==1 && n%100!=11 ? 0 : n != 0 ? 1 : 2);`
  - Critical for Latvian plural selection (`msgstr[0..2]`).
- Source references (`#:`) point to exact C/UI files and line numbers in `panels/*`.
- Context-aware entries use `msgctxt` (e.g., security/status/rotation meanings).
- Prior-string markers (`#|`) show updated strings and potential migration history.

**Dependencies**
- GNU gettext PO/MO toolchain and GNOME i18n build flow.
- Tight coupling to GNOME Control Center source strings; any `msgid` change invalidates old mapping until refreshed.
- Depends on UI schema/desktop files (`*.ui`, `*.desktop.in`, C sources) that consume these translations.

**Integration role**
- Runtime localization layer for GNOME Settings in Latvian.
- Covers both visible UI labels and search keywords in desktop entries (semicolon-terminated term lists), affecting discoverability in shell search.

**Risks observed in this chunk**
- Semantic mismatches likely present (example patterns in chunk suggest opposite/incorrect meaning on some entries), which can mislead users.
- Inconsistent punctuation/capitalization/style across similar controls may reduce UX coherence.
- Search-keyword strings include mixed localized + English terms; useful for discoverability but easy to break if semicolon rules are violated.
- Because this is only chunk 1/2, validation is incomplete for whole-file consistency.

**Study notes**
- Validate high-impact domains first: security/privacy/power/network prompts.
- Run `msgfmt --check` and PO QA (plural/context checks).
- Grep for suspicious translated antonyms around changed strings (`#|`) and recently updated entries.
- Pay extra attention to:
  - pluralized counters (`%u/%d` + `msgid_plural`)
  - format placeholders (`%s`, `%d`, `%1$s`)
  - context-specific duplicates (`None`, `Disabled`, `Search`, etc.).
