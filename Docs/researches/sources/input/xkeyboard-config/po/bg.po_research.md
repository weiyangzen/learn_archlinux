# Research: sources/input/xkeyboard-config/po/bg.po

Source group: `group-022814-b006f8e8d0d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/xkeyboard-config/po/bg.po`

- Purpose: Bulgarian gettext catalog for `xkeyboard-config`; localizes keyboard model names, layout names, variant names, and XKB option descriptions from `rules/base.xml` and `rules/base.extras.xml`.
- Important symbols/configuration:
- `msgid`/`msgstr` pairs map upstream English UI labels to Bulgarian.
- Header metadata includes `Project-Id-Version: xkeyboard-config-2.46.99`, `POT-Creation-Date: 2026-02-04`, `PO-Revision-Date: 2026-02-06`, `Language: bg`, `charset=UTF-8`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
- Large translator comment block defines Bulgarian style rules: 3-letter layout indicators, handling collisions, variant suffix conventions, punctuation/quotes, use of non-breaking space (`U+00A0`) for fixed-width abbreviations.
- Keyboard indicator abbreviations are curated (examples: `en -> Анг`, `bg -> Бъл`, `ru -> Рск`) and are part of visible UX in layout switchers.
- Dependencies:
- Depends on stable source keys from `rules/base.xml` and `rules/base.extras.xml`; line references in comments (`#:`) tie entries to those XML rule files.
- Consumed through GNU gettext tooling in xkeyboard-config build/release flow and by downstream desktop/XKB consumers that display localized keyboard choices.
- Integration role:
- Acts as the Bulgarian localization layer for keyboard configuration UIs (layout/model/option pickers), including both standard and `base.extras` variants.
- Encodes project-specific linguistic policy in comments, helping maintain consistency across thousands of labels.
- Risks:
- High churn surface: upstream key additions/renames can create fuzzy/missing entries and silently degrade UX.
- Consistency risk due to file size and manual edits (terminology drift across similar options).
- A few visible potential translation defects in this snapshot suggest QA needs: e.g. `English (Dvorak, one-handed, right)` translated with “левичари” (left-handed), and `Shift does not cancel Num Lock...` translated as canceling Caps Lock.
- Use of non-breaking spaces in abbreviations is intentional but fragile if editors/formatters normalize whitespace.
- Study notes:
- This file is both data and policy: the top comment block is essential for understanding why abbreviations/word order look unusual.
- Best review strategy is automated checks for duplicate/contradictory variants plus targeted linguistic QA on modifier/behavior options (Caps/Shift/AltGr/NumLock), where mistranslations are most behavior-critical.


