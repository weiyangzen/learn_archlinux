# Research: sources/input/xkeyboard-config/po/fa.po

Source group: `group-022821-e7dfea5a4a98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/xkeyboard-config/po/fa.po`

**Purpose**
- Persian (`fa`) gettext catalog for `xkeyboard-config`, localizing keyboard model names, layout names, language indicators, and XKB option descriptions exposed by desktop/system keyboard settings.
- Maps `msgid` strings originating from `rules/base.xml` and `rules/base.extras.xml` into Persian `msgstr`.

**Important symbols / configuration**
- PO header metadata is populated:
  - `Project-Id-Version: xkeyboard-config-2.44.99`
  - `POT-Creation-Date: 2025-05-27`
  - `PO-Revision-Date: 2025-06-29`
  - `Language: fa`, `charset=UTF-8`, `X-Generator: Poedit 3.6`
- Plural rule declared: `nplurals=2; plural=(n==0 || n==1);`
- Source references (`#:`) tightly couple entries to `rules/base.xml` + `rules/base.extras.xml` line anchors.
- Contains active translations, untranslated entries (`msgstr ""`), and obsolete entries (`#~ msgid ...`).

**Dependencies**
- GNU gettext PO tooling (`msgfmt`, `msgmerge`, editors like Poedit).
- Upstream `xkeyboard-config` XML rule files as msgid source of truth.
- Consumers: XKB selection UIs in desktop environments/installers that load compiled translations.

**Integration role**
- Localization layer only; does not change keymaps, symbols, or XKB behavior.
- Affects discoverability/usability for Persian-speaking users when selecting layouts/options.
- Empty translations fall back to source English in most gettext consumers, creating mixed-language UI.

**Risks / quality concerns**
- Large untranslated surface remains (many `msgstr ""` entries), especially across layout/language names.
- Terminology consistency risk across technical terms (e.g., modifier keys, Compose, level chooser wording).
- Typographic/lexical issues are visible in some translated strings (likely typos/inconsistencies), which can reduce clarity.
- Line-number references in comments are non-semantic and drift as upstream XML changes; ongoing merge maintenance needed.
- Plural-forms correctness should be periodically validated against project/locale policy (even if this catalog is mostly non-plural UI labels).

**Study notes**
- Prioritize reviewing high-impact UI clusters first:
  - Layout switching options
  - Modifier/Caps/Compose behaviors
  - Compatibility/security-related options
- Use glossary enforcement for recurring terms (`Ctrl/Alt/Shift`, `Compose`, `level`, `layout`, `legacy`).
- Run standard PO QA in future passes:
  - Untranslated/fuzzy checks
  - Placeholder/markup integrity (`&lt; &gt;`, punctuation)
  - Consistency diffs against neighboring locale files.

