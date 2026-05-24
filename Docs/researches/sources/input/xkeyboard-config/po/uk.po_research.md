# Research: sources/input/xkeyboard-config/po/uk.po

Source group: `group-022843-e30e9a99fc55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/xkeyboard-config/po/uk.po`

**Purpose**
- Ukrainian gettext catalog for `xkeyboard-config` UI strings.
- Localizes keyboard model names, language/layout names, variant labels, and XKB option descriptions from `rules/base.xml` and `rules/base.extras.xml`.

**Important symbols/configuration**
- Standard PO structure: `msgid` (source English) -> `msgstr` (Ukrainian).
- Source mapping comments like `#: rules/base.xml:6943` tie each string to upstream rule definitions.
- Translator/context comments (`#.`) preserve meaning for short tokens (for example layout indicators like `uk`, `de`, `ru`).
- Header metadata is current and explicit:
  - `Project-Id-Version: xkeyboard-config-2.46.99`
  - `POT-Creation-Date: 2026-02-04`
  - `PO-Revision-Date: 2026-02-05`
  - `Plural-Forms: nplurals=3; ...` (Ukrainian plural logic)
- Contains obsolete history entries prefixed `#~` (kept for reference, ignored at runtime).

**Dependencies**
- Gettext tooling (`msgmerge`, `msgfmt`) for synchronization and validation.
- Upstream template and rule sources (`base.xml`, `base.extras.xml`) drive string lifecycle.
- Consumed by desktop/input-stack components that surface XKB names/options (via system locale data).

**Integration role**
- Provides end-user Ukrainian labels in keyboard/layout selectors and advanced XKB option UIs.
- Preserves non-translated technical identifiers where needed (`msgid "ru" -> msgstr "ru"`), while translating human-readable labels.

**Risks**
- High drift risk due to very large catalog and frequent upstream string churn.
- Terminology consistency risk (`dead keys`, level chooser wording, modifier semantics) can affect usability.
- A few entries appear typo-prone or potentially mismatched and merit QA review (for example model-name mismatches and occasional awkward phrasing).
- Obsolete `#~` block growth can hide past decisions and complicate maintenance reviews.

**Study notes**
- Run strict checks: `msgfmt --check --check-format`.
- Diff against newest POT before editing to avoid reintroducing removed strings.
- Review high-impact sections first: layout switching, modifier behavior, Caps Lock/Compose, keypad behavior.
- Keep indicator codes and hardware model IDs exact; prioritize semantic accuracy over literal translation for technical options.

