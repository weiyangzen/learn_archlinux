# Research: sources/input/xkeyboard-config/po/crh.po

Source group: `group-022815-adbe543b346b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/xkeyboard-config/po/ca.po`

- **Purpose**: Catalan localization catalog for `xkeyboard-config`; maps XKB layout/model/option display strings (`msgid`) to Catalan (`msgstr`) used in keyboard setup UIs.
- **Important symbols/config**: Modern PO header is well-formed (`Project-Id-Version: 2.46.99`, `POT-Creation-Date: 2026-02-04`, `PO-Revision-Date: 2026-02-05`, `Language: ca`, `Plural-Forms: nplurals=2; plural=n != 1;`, UTF-8).
- **String scope**: Very broad coverage across `rules/base.xml` and `rules/base.extras.xml`: hardware models, language/layout names, variant labels, switching shortcuts, modifier behavior, Compose/Caps/Alt/Win semantics, keypad/currency/compat options.
- **Dependencies**: Depends on gettext PO tooling and upstream extraction from XKB rule XML files; line references tie entries to those XML sources.
- **Integration role**: Feeds localized labels in desktop environment keyboard selectors and XKB-related config frontends; does not alter key behavior, only user-facing text.
- **Risks**: Large catalog increases drift risk when upstream rule names change; terminology consistency issues can appear across thousands of entries; one translator comment is informal/profane (in comment only), which is a QA/process smell.
- **Quality signal**: Recent revision date and current project version suggest active maintenance and likely high completeness.
- **Study notes**: Treat this as a canonical “current-style” xkeyboard-config PO: direct `rules/base.xml:*` references, extensive extras coverage, and modern metadata fields.

## FILE: `sources/input/xkeyboard-config/po/crh.po`

- **Purpose**: Crimean Tatar localization for xkeyboard-config keyboard labels/options, analogous to other locale PO files.
- **Important symbols/config**: Header is old (`Project-Id-Version: 1.8`, `POT-Creation-Date: 2010-01-16`, `PO-Revision-Date: 2010-04-06`), UTF-8 present, but modern metadata is sparse (no explicit `Language`/`Plural-Forms` shown).
- **String scope**: Covers many keyboard models/options/languages, but references legacy extraction units like `../rules/base.xml.in.h` and `base.extras.xml.in.h`, indicating an older build/extraction pipeline.
- **Dependencies**: Depends on historical intltool/gettext-generated header fragments from XKB rules rather than current direct XML reference style.
- **Integration role**: Provides localized UI labels where this locale is enabled; operationally same role as other PO files but likely for older release branches.
- **Risks**: High staleness risk versus current upstream catalogs; possible missing newer options/layouts; contains at least one `#, fuzzy` entry and many `#~` obsolete entries; mixed Turkish/Crimean Tatar phrasing may reduce consistency.
- **Quality signal**: Translator/reviewer inline comments (`# tüklü`, etc.) indicate manual curation history but also suggest uneven normalization.
- **Study notes**: Good example of a **legacy PO snapshot**; if modernizing, expect rebase/merge work against current POT, metadata refresh, fuzzy cleanup, and terminology harmonization.

