# Research: sources/desktop/gnome-control-center/po/km.po

Source group: `group-010169-9b3007754591`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/po/km.po`

**Purpose**
- Khmer (`km`) localization catalog for GNOME Control Center UI text.
- Maps English source strings (`msgid`) to Khmer translations (`msgstr`) across many panels (background, network, power, printers, user-accounts, etc.).

**Important symbols / configuration**
- PO header metadata defines locale behavior and provenance:
  - `Language: km`
  - `Plural-Forms: nplurals=1; plural=0;` (Khmer uses single plural form here)
  - Historical generation/update fields (`POT-Creation-Date`, `PO-Revision-Date`, Launchpad export tags).
- Core PO constructs used heavily:
  - `msgctxt` for disambiguation (for example style/role-specific strings like `"background, style"` or `"Battery power"`).
  - `#, c-format` entries requiring exact placeholder preservation (`%d`, `%s`, `%i`, etc.).
  - Keyboard mnemonic markers (`_`) and markup-bearing strings (`<b>`, `%` tokens, escaped quotes).
  - Obsolete translations prefixed with `#~` retained at file end.

**Dependencies**
- GNU gettext toolchain (msgfmt/msgmerge semantics).
- GNOME source extraction from `.c`, `.ui`, `.desktop.in`, `.policy.in` references (`#:` lines).
- Runtime i18n loading in GNOME Control Center panels and shell.

**Integration role**
- Acts as the Khmer language layer consumed at runtime to render system settings UI, status/error messages, menu labels, and searchable desktop keywords.
- Source reference comments tie each translation to specific panels/components, helping maintainers sync translations with code churn.

**Risks**
- Staleness risk: header dates are 2012-era; likely drift from newer upstream strings.
- `fuzzy` entries indicate uncertain translations that may ship if not reviewed.
- Format/markup safety risk: mistranslating placeholders, mnemonic underscores, or XML/HTML-like tags can break UI behavior.
- Search keyword quality risk: desktop keyword strings should preserve delimiter conventions (`;`-separated) for shell search indexing.
- Large obsolete `#~` block can add maintenance noise and hide active gaps.

**Study notes**
- Prioritize QA on:
  - `fuzzy` entries.
  - `c-format` strings and pluralized messages.
  - Mnemonics/accelerators and keyword delimiter consistency.
- Compare active strings against current POT to identify missing/new entries and prune obsolete translations after merge.

