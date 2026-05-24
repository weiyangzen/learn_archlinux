# Research: sources/input/xkeyboard-config/po/he.po

Source group: `group-022826-b6a8605f558d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/xkeyboard-config/po/he.po`

**Purpose**
- Hebrew (`he`) gettext catalog for `xkeyboard-config`, translating keyboard model names, layout names, language labels, indicators, and XKB option descriptions used in configuration UIs.
- Maps English source strings (`msgid`) from `rules/base.xml` and `rules/base.extras.xml` to Hebrew display strings (`msgstr`).

**Important symbols / configuration**
- Standard PO header metadata is present: project version (`2.46.99`), `POT-Creation-Date` (`2026-02-04`), `PO-Revision-Date` (`2026-02-08`), translator/team, UTF-8 encoding.
- Plural logic is explicitly defined for Hebrew:  
  `nplurals=4; plural=(n == 1) ? 0 : ((n == 2) ? 1 : ((n > 10 && n % 10 == 0) ? 2 : 3));`
- Uses source references (`#: rules/base.xml:...`) to bind each translation to upstream XKB rule entries.
- Includes active entries plus obsolete history entries (`#~ ...`), with some marked `#, fuzzy` in the obsolete block.

**Dependencies**
- Directly depends on source string stability in `rules/base.xml` and `rules/base.extras.xml`.
- Consumed through gettext tooling/runtime in components that surface XKB names/options (desktop keyboard settings, setup tools, etc.).
- Editing workflow/tooling implied by metadata: Poedit (`X-Generator: Poedit 3.8`).

**Integration role**
- Acts as the Hebrew localization layer for the XKB ruleset vocabulary.
- Ensures end users selecting keyboard models/layouts/options see localized labels instead of English defaults.
- Particularly important for discoverability of advanced options (Compose key position, Caps Lock behavior, level choosers, numeric keypad behavior, compatibility flags).

**Risks**
- Very high-volume catalog: easy to introduce inconsistencies in transliteration/style across thousands of strings.
- Indicator tokens are localized too (e.g., short codes like `en`, `ru`, `ar` mapped to Hebrew abbreviations), which can create ambiguity/collision risk in compact UI contexts.
- Obsolete/fuzzy historical entries may confuse maintainers during review if not clearly separated from active strings.
- Terminology precision matters for technical options; small wording errors can mislead users configuring modifiers/layout switching.

**Study notes**
- For audits, prioritize:  
  1) option/action strings (layout switching, modifier remaps, Compose/Caps behavior),  
  2) short indicator labels,  
  3) consistency of brand/model transliterations.
- Treat `msgid` as the authoritative key; only active non-`#~` entries affect runtime.
- When upstream `base.xml`/`base.extras.xml` changes, this file needs msgmerge/update and targeted QA on newly added/changed option descriptions.

