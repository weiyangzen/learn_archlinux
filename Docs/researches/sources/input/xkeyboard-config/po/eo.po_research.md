# Research: sources/input/xkeyboard-config/po/eo.po

Source group: `group-022819-f496761efc81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/xkeyboard-config/po/eo.po`

**Purpose**
- Esperanto (`eo`) GNU gettext catalog for `xkeyboard-config`.
- Localizes human-readable XKB model/layout/variant/option names and keyboard indicators sourced from `rules/base.xml` and `rules/base.extras.xml`.

**Important symbols/configuration**
- Standard PO header metadata: project/version (`2.38.99`), language/team, charset UTF-8, plural rule (`nplurals=2; plural=(n != 1);`).
- Core mapping units are `msgid` (English source string) -> `msgstr` (Esperanto translation).
- Source references (`#: rules/base.xml:...`) tie each entry to upstream XML rule descriptions.
- Includes active entries plus many obsolete historical entries (`#~ msgid/...`) retained for translator context/history.

**Dependencies**
- gettext toolchain semantics (`.po` parsing/compilation behavior).
- Upstream string extraction from `rules/base.xml` / `rules/base.extras.xml`.
- Consumed by components that render XKB names/options in localized UI text.

**Integration role**
- Presentation-layer localization only: affects displayed labels/descriptions for keyboard models, layouts, toggles, and advanced options.
- Does not define key behavior itself; actual behavior remains in XKB rules/symbols.

**Risks**
- Translation drift if upstream `msgid` changes and catalog is not refreshed.
- Terminology inconsistency across thousands of entries (e.g., dead keys, layout toggles, legacy labels) can confuse users.
- PO syntax/encoding mistakes could cause parse failures or fallback to untranslated English.
- Obsolete entry accumulation can make maintenance harder and mask missing active translations.

**Study notes**
- Treat this file as data, not logic; review with i18n QA focus.
- Highest-value checks: untranslated/fuzzy/mismatched technical terms, consistency of modifier-key names, and correctness of security-sensitive option descriptions.
- For source-behavior tracing, follow the referenced XML entries rather than this PO file.

