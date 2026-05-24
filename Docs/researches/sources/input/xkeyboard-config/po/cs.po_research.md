# Research: sources/input/xkeyboard-config/po/cs.po

Source group: `group-022816-c4f939cfc145`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/xkeyboard-config/po/cs.po`

- **Purpose**
  - Czech gettext catalog for `xkeyboard-config`; localizes keyboard model/layout/variant names and XKB option descriptions from `rules/base.xml` and `rules/base.extras.xml`.
  - Drives user-visible strings in tools/settings panels that consume XKB rule metadata.

- **Important symbols/configuration**
  - Standard PO header fields are present (`Project-Id-Version: 2.46.99`, `POT-Creation-Date: 2026-02-04`, `PO-Revision-Date: 2026-02-05`, `Language: cs`, Czech plural rule).
  - `msgid`/`msgstr` pairs cover:
    - Keyboard hardware models.
    - Language/layout names and variants.
    - XKB behavior options (layout switch keys, Caps/Alt/Win behavior, Compose position, keypad behavior, compatibility toggles, etc.).
  - Translator comments define terminology policy (e.g., grammatical gender conventions, lexical sources, specific non-translations like “Sun Type”).
  - Contains `#~` obsolete entries, useful as historical translation memory but not active at runtime.

- **Dependencies**
  - Upstream string sources: `rules/base.xml`, `rules/base.extras.xml`.
  - GNU gettext toolchain (`msgmerge`, `msgfmt`) for update/compile/validation.
  - Consumers: XKB-aware desktop/system config UIs using locale `cs`.

- **Integration role**
  - Acts as a localization layer between XKB rule definitions and Czech end users.
  - Must stay synchronized with evolving XML rule strings across xkeyboard-config releases to avoid English fallback or stale wording.

- **Risks / quality flags (from provided content)**
  - Potential semantic mismatches that merit review:
    - `Generic 86-key PC` → `89klávesové`.
    - `Czech (QWERTZ, Windows)` translated as `QWERTY`.
    - `German (E2)` translated as `E3`.
    - `Portuguese (Brazil, no dead keys)` translated with “s mrtvými klávesami”.
    - `Turkish (intl., with dead keys)` translated with “bez mrtvých kláves”.
    - `aplII` translated as `apIII`.
  - Minor formatting/consistency risks:
    - At least one likely missing closing parenthesis in a translated label.
    - Mixed capitalization/transliteration style across some proper names/codes (may be intentional, but should be style-checked).
  - Large catalog size increases regression risk during msgid churn.

- **Study notes**
  - Prioritize validation of option strings where a negation/technical qualifier exists (`with/without`, key-level numbers, swapped keys).
  - Keep hardware brand/model tokens stable unless localization policy explicitly allows adaptation.
  - Run automated PO QA (`msgfmt --check`) plus targeted terminology diff checks between releases.

