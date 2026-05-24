# Research: sources/input/xkeyboard-config/po/fur.po

Source group: `group-022824-7cc9b375e8e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/xkeyboard-config/po/fur.po`

**Purpose**
- Friulian (`fur`) gettext catalog for `xkeyboard-config`, translating keyboard model/layout/option names from `rules/base.xml` and `rules/base.extras.xml` into UI-facing Friulian strings.
- Enables localized display text in desktop keyboard settings tools that consume XKB rule descriptions.

**Important symbols/configuration**
- Standard PO header metadata is present: project version `xkeyboard-config-2.45.99`, `POT-Creation-Date: 2025-09-20`, `PO-Revision-Date: 2025-10-02`, `Language: fur`, UTF-8 encoding, plural rule `nplurals=2; plural=(n != 1);`.
- Core units are `msgid` (source English text) and `msgstr` (Friulian translation), with source references like `#: rules/base.xml:...`.
- Contains both active translations and many obsolete entries (`#~ msgid/#~ msgstr`) retained for history/backward diffing.

**Dependencies**
- Upstream message keys come from XKB rules XML (`rules/base.xml`, `rules/base.extras.xml`).
- Uses GNU gettext PO format/tooling (e.g., Poedit/HaiPO per headers).
- Downstream consumers are localization-aware components in X11/XKB stacks and DE keyboard configuration UIs.

**Integration role**
- Acts as a language pack layer: no behavior changes to keyboard logic, only localized labels/options.
- Must stay synchronized with template (`.pot`) updates so newly added/renamed XKB options appear correctly in Friulian UIs.

**Risks / quality findings**
- High-volume manual translation file; risk of semantic drift and copy/paste mistakes.
- A few likely translation mismatches visible in this excerpt:
  - `Avatime` and `Ga` entries appear translated as unrelated French text.
  - `English (US, alt. intl.)` appears translated as `Inglese (UK, alt. intl.)`.
  - `Kurdish (Turkey, F)` appears translated as `Curde (Iran, F)`.
  - `Dell Precision M laptop` appears mapped to `M65`, potentially over-specific.
- Obsolete block is very large; can increase review noise and hide real regressions.

**Study notes**
- For research/review runs, focus on:
  - Consistency checks for country/language qualifiers (`US` vs `UK`, `Turkey` vs `Iran`, etc.).
  - Terminology consistency for keyboard concepts (`dead keys`, `Compose`, levels/modifiers).
  - Diffing active vs obsolete strings to detect accidental regressions after template refreshes.
- This file is data-only localization; correctness is primarily linguistic and referential, not algorithmic.

