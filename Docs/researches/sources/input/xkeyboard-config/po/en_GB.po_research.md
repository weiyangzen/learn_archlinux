# Research: sources/input/xkeyboard-config/po/en_GB.po

Source group: `group-022818-1da39436b38e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/xkeyboard-config/po/el.po`

- **Purpose**: Greek localization catalog for `xkeyboard-config`, translating XKB keyboard model/layout/option names shown in user-facing selectors.
- **Important symbols/config**:
  - Standard PO header metadata: `Project-Id-Version: xkeyboard-config 2.10.99`, `POT-Creation-Date: 2014-01-15`, `PO-Revision-Date: 2014-04-30`, `Language: el`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Core PO units: `msgid` (source English) -> `msgstr` (Greek).
  - Source references map to generated catalogs from `../rules/base.xml.in.h` and `../rules/base.extras.xml.in.h`.
  - Indicator tokens like `en`, `ru`, `gr`, etc. are intentionally preserved as identifiers.
  - Contains many `#~` obsolete entries at the end (historical strings kept for translator context).
- **Dependencies**:
  - GNU gettext PO tooling (`msgfmt`, `msgmerge`, validation).
  - Upstream XKB rule definitions in `rules/base.xml*` / `base.extras.xml*` that produce referenced msgids.
- **Integration role**:
  - Supplies Greek labels in desktop/system keyboard settings UIs that consume xkeyboard-config i18n catalogs.
  - Affects discoverability/usability of layout switching and advanced option configuration for Greek-language users.
- **Risks**:
  - Staleness risk: last revision is 2014; newer upstream layouts/options may be missing or inconsistent.
  - Terminology drift/inconsistency across a very large catalog can confuse users (especially technical options like dead-key/level chooser behaviors).
  - Obsolete entries may mislead maintainers during manual edits if not clearly separated from active strings.
- **Study notes**:
  - Prioritize diffing active msgids against current POT to identify untranslated additions.
  - Audit high-impact sections first: layout switching keys, compose/AltGr behavior, Caps Lock semantics.
  - Keep indicator abbreviations (`en`, `ru`, etc.) unchanged unless upstream semantics explicitly differ.

## FILE: `sources/input/xkeyboard-config/po/en_GB.po`

- **Purpose**: British English localization for `xkeyboard-config` (mostly identity translations with UK spelling/style adjustments).
- **Important symbols/config**:
  - Header indicates old template lineage: `POT-Creation-Date: 2005-09-04`, charset `ASCII`.
  - UK spelling normalization appears in several strings (`behaviour`, `capitalisation`).
  - Numerous `#, fuzzy` markers indicate uncertain/outdated mappings.
  - Multiple entries have empty `msgstr` (for example some country/layout names), and many `#~` obsolete historical entries.
- **Dependencies**:
  - Same gettext pipeline and upstream `rules/base.xml.in.h` sources.
  - Relies on periodic `msgmerge` against current POT to stay synchronized.
- **Integration role**:
  - Provides locale-specific wording for `en_GB` users in keyboard configuration interfaces.
  - Helps maintain consistency with UK terminology without changing functional option semantics.
- **Risks**:
  - Significant staleness and fuzzy coverage suggest partial/incomplete maintenance.
  - Outdated geopolitical or naming terms can persist if not refreshed.
  - Empty/fuzzy strings can degrade UX quality and create inconsistent wording across dialogs.
- **Study notes**:
  - Run a cleanup pass: resolve all `fuzzy`, fill empty `msgstr`, and drop/refresh obsolete entries after merge.
  - Rebase against a modern POT; this file appears much older than current xkeyboard-config catalogs.
  - Because source and target language are close, enforce a style guide (UK spelling, key-name capitalization, punctuation consistency) to avoid noisy diffs.

