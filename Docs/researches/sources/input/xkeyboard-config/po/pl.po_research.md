# Research: sources/input/xkeyboard-config/po/pl.po

Source group: `group-022834-cf1ea9a3e0d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/xkeyboard-config/po/pl.po`

**Purpose**
- Polish gettext catalog for `xkeyboard-config` UI strings.
- Translates keyboard model names, layout names, variant names, and XKB option descriptions sourced from `rules/base.xml` and `rules/base.extras.xml`.

**Important symbols / configuration**
- Standard PO header metadata is present (`Project-Id-Version: 2.46.99`, `POT-Creation-Date: 2026-02-04`, `PO-Revision-Date: 2026-02-05`, translator/team, UTF-8).
- Core structure is `msgid` (English source) -> `msgstr` (Polish translation), with source references like `#: rules/base.xml:...`.
- Includes both:
  - Human-readable names (`"Polish (Dvorak)"`, `"Caps Lock behavior"`).
  - Short layout indicators (`"pl"`, `"ru"`, `"ar"`, etc.), typically preserved literally.

**Dependencies**
- Depends on upstream source strings from `rules/base.xml` and `rules/base.extras.xml`; line annotations map each translation to those XML rule entries.
- Consumed via gettext-compatible tooling/runtime in XKB/X11 desktop keyboard-layout selection paths.

**Integration role**
- Localization layer only: affects labels shown in keyboard configuration UIs and option pickers.
- Does not define keyboard behavior directly; behavior remains in XKB rules/symbols, while this file controls Polish display text.

**Risks / quality concerns**
- Translation accuracy and consistency risks are visible in this snapshot:
  - Typos/orthography inconsistencies (`glawisze`, `lwewy`, `Pozion`, `nastepny`).
  - Occasional punctuation/parenthesis issues (example appears truncated: `"... tifinagh fonetyczny"`).
  - Mixed terminology/casing (`Kazaski` vs `Kazachski`; `AZ` uppercase for indicator where others are lowercase).
  - Some phrasing awkwardness that may reduce clarity in UI option descriptions.
- If `msgid` changes upstream, stale entries can silently degrade coverage unless catalog is merged/validated regularly.

**Study notes**
- Treat this file as data, not logic: review via gettext workflow (`msgmerge`, `msgfmt --check`) and diff against upstream POT.
- Prioritize QA on high-impact areas: layout-switching options, modifier remaps, Caps Lock behaviors, and locale indicators.
- Useful audit strategy: consistency pass for transliteration terms, keyboard key naming conventions (`CapsLock`/`Caps Lock`), and punctuation normalization.

