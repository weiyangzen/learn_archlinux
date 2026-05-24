# Research: sources/input/fcitx5/po/fcitx5.pot

Source group: `group-022553-987af75a4b82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/fcitx5/po/es.po`
- **Purpose**: Spanish gettext catalog for Fcitx 5 UI/config/diagnostic strings.
- **Important symbols/config**:
  - Header metadata (`Language: es`, `Plural-Forms: nplurals=2; plural=(n != 1);`).
  - Extensive `msgid` coverage across keyboard, UI theme, Wayland/X11, modules, and diagnose scripts.
  - Format-sensitive entries (`c++-format`, `sh-format`, `sh-printf-format`) and `msgctxt "Key name"` blocks.
- **Dependencies**: Generated from source references (C++ headers/cpp, `.conf.in`, shell scripts), maintained via gettext workflow (`xgettext/msgmerge/msgfmt`) and Transifex team metadata.
- **Integration role**: Compiled `.mo` localization used at runtime when locale is Spanish.
- **Risks**:
  - Very low completion in provided slice (most `msgstr` empty), so runtime likely falls back to English.
  - `POT-Creation-Date` (`2026-05-10`) lags template file date (`2026-05-20`), indicating probable drift.
  - Presence of fuzzy/obsolete entries suggests cleanup debt.
- **Study notes**:
  - Prioritize filling high-visibility strings (settings, tray menu, diagnostics).
  - Validate placeholders/format flags with strict `msgfmt --check-format`.
  - Run merge/sync against latest POT before translation pass.

### FILE: `sources/input/fcitx5/po/fcitx5.pot`
- **Purpose**: Canonical translation template (source of truth for all locale `.po` files).
- **Important symbols/config**:
  - No target-language `msgstr` content; only extractable `msgid`.
  - Rich source mapping comments (`#: path:line`) across core, UI, frontends, modules, and scripts.
  - Context and format markers (`msgctxt "Key name"`, `c++-format`, `sh-format`, `sh-printf-format`).
  - Header shows `POT-Creation-Date: 2026-05-20 20:24+0000`.
- **Dependencies**: Gettext extraction from Fcitx source tree; downstream locale catalogs rely on this for `msgmerge`.
- **Integration role**: Baseline used by translators and CI/l10n tooling to keep language files synchronized.
- **Risks**:
  - Template churn can invalidate or obsolete locale translations quickly.
  - Any msgid/context change breaks translation reuse.
  - Format-string entries are high-risk for runtime formatting errors if translated incorrectly downstream.
- **Study notes**:
  - Treat this file as schema: translation QA should diff locale files against it regularly.
  - Consider automated checks for untranslated/fuzzy/placeholder mismatches per locale.

### FILE: `sources/input/fcitx5/po/fr.po`
- **Purpose**: French localization catalog for Fcitx 5.
- **Important symbols/config**:
  - Metadata includes French plural rule (`nplurals=3; ...`) and translator lineage.
  - Largely populated translations across major modules.
  - Uses same format/context-sensitive entries as template (`c++-format`, shell formats, `msgctxt` key names).
  - `POT-Creation-Date` matches template date (`2026-05-20`), suggesting better sync than `es.po`.
- **Dependencies**: Same gettext/transifex pipeline and source references as other locale files.
- **Integration role**: Primary runtime UI language resource for `fr` locale users.
- **Risks**:
  - Some entries remain untranslated (`msgstr ""`) in the provided content.
  - Potential quality inconsistencies/typos and semantic drift in certain key-name translations can hurt UX consistency.
  - Format-string safety still needs strict validation.
- **Study notes**:
  - Run QA for untranslated + fuzzy + placeholder checks.
  - Prioritize consistency review for terminology in key names, diagnostics, and settings labels.
  - Re-run merge from POT before final proofreading to avoid stale segments.

