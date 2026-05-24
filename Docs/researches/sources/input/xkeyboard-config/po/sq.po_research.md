# Research: sources/input/xkeyboard-config/po/sq.po

Source group: `group-022840-2a1ca61eb7aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/xkeyboard-config/po/sq.po`

- **Purpose**: Albanian (`sq`) gettext catalog for `xkeyboard-config`, translating keyboard model/layout/option labels sourced from `rules/base.xml` and `rules/base.extras.xml`.
- **Important configuration**:
  - PO metadata tracks upstream/template state (`Project-Id-Version: 2.46.99`, `POT-Creation-Date: 2026-02-04`, `PO-Revision-Date: 2026-02-13`).
  - Plural handling is explicitly set: `nplurals=2; plural=(n != 1);`.
  - UTF-8 content, Poedit-managed (`X-Generator: Poedit 3.2.2`).
- **Important symbols/structure**:
  - Standard PO pairs: `msgid` (English source string) -> `msgstr` (Albanian translation).
  - `#:` references bind each string to exact XML source locations, enabling traceability during upstream sync.
  - Includes both human labels (e.g., layout names) and short indicators/codes (`"sq"`, `"fr"`, `"ru"`), where code-like values must remain stable.
- **Dependencies**:
  - Depends on upstream `xkeyboard-config` XML rule strings staying aligned with this catalog.
  - Consumed by gettext tooling (`msgfmt`/package build pipelines) and downstream keyboard selector UIs in desktop/system settings.
- **Integration role**:
  - Provides localized display text for keyboard selection and option menus (layout switching, modifier behavior, keypad behavior, compose key, compatibility options, etc.).
- **Risks / quality concerns visible in this file**:
  - Multiple untranslated entries with empty `msgstr` (e.g., `CloGaelach`, `Pannonian Rusyn`, several Hyper/ZWJ/ZWNJ/security-option lines), causing fallback to English.
  - Some likely typos/inconsistencies in translated text (examples visible: `Latop`, `Djathtass`, `Sicilian1e`) that may reduce UI polish/searchability.
  - Terminology consistency risk across very large option sets (same technical term rendered differently in different sections).
  - High churn surface: this file mirrors thousands of upstream labels, so drift is likely whenever `base.xml`/`base.extras.xml` change.
- **Study notes**:
  - Treat short identifiers and technical token strings as non-translatable unless explicitly intended.
  - Prioritize QA on currently empty `msgstr` and typo normalization first; then run validation (`msgfmt --check`) to catch format/syntax issues.
  - Keep translations semantically precise for modifier/key behavior strings, since subtle wording affects user configuration decisions.

