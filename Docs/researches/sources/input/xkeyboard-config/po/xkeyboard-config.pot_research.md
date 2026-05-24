# Research: sources/input/xkeyboard-config/po/xkeyboard-config.pot

Source group: `group-022844-7eb9eb65742f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/xkeyboard-config/po/vi.po`
- **Purpose**: Vietnamese localization catalog for `xkeyboard-config` UI strings (keyboard models, layouts, variant names, option labels) extracted from `rules/base*.xml`.
- **Important symbols/config**
  - PO header is dated **2017-01-12**, `Project-Id-Version: xkeyboard-config 2.19.99`.
  - `Language: vi`, UTF-8, `Plural-Forms: nplurals=1; plural=0;`.
  - Source references use older paths like `../rules/base.xml.in.h` and `base.extras.xml.in.h`.
  - Contains active entries plus `#~` obsolete translations at end.
  - Translator comments include “don’t translate” hints for brand/model names.
- **Dependencies**
  - Depends on upstream msgid set generated from XKB rules XML.
  - Consumed by gettext tooling (`msgmerge`/`msgfmt`) in localization pipeline.
- **Integration role**
  - Provides Vietnamese display text in keyboard selection/configuration UIs that read xkeyboard-config translations.
- **Risks / gaps observed**
  - **Staleness risk**: file reflects 2017 template era; likely out of sync with current template.
  - **String drift risk**: many msgids in newer templates are renamed/normalized (e.g., `alt.`/`intl.` forms), so exact-match lookup may fail and fall back to English.
  - **Quality inconsistency**: visible typos/inconsistent transliteration/casing in some entries; this can reduce UX clarity even when technically valid.
  - Some technical tokens may be over-translated in places where stable terminology is usually preferred.
- **Study notes**
  - Prioritize `msgmerge` against current POT, then review changed/obsolete entries.
  - Audit “indicator” codes (`en`, `ru`, `vi`, etc.) and hardware/model names to ensure intentional non-translation.
  - Run QA checks (`msgfmt --check`) plus targeted linguistic review for high-frequency options (layout switching, modifier behavior, Caps/Alt/Win).

### `sources/input/xkeyboard-config/po/xkeyboard-config.pot`
- **Purpose**: Master gettext template (untranslated) for all localizable strings in current `xkeyboard-config` rules.
- **Important symbols/config**
  - Header shows `POT-Creation-Date: 2026-05-14 23:13+0000`.
  - Marked `#, fuzzy` (template scaffold metadata).
  - References point directly to `rules/base.xml` and `rules/base.extras.xml` with line numbers.
  - Very broad coverage: hardware models, language/layout names, variants, and behavioral options (layout switching, 3rd/5th level selectors, Caps/Alt/Win behavior, keypad behavior, compatibility/security options).
- **Dependencies**
  - Generated from XML rule sources; serves as canonical input for per-language `.po` files.
  - Drives translator synchronization via `msgmerge`.
- **Integration role**
  - Source-of-truth for localization keys; any downstream locale completeness/accuracy depends on this file.
- **Risks / gaps observed**
  - Large, fast-evolving keyset means high translation churn and frequent invalidation of old msgids.
  - Abbreviation/style normalization (e.g., `alt.`, `intl.`, “no dead keys”) can create many near-duplicate semantic strings, increasing translator error risk.
  - Security-sensitive option labels are present (“Allow breaking grabs...”), so mistranslation could mislead users about impact.
- **Study notes**
  - Treat this POT as authoritative for current cycle; older `.po` files should be considered potentially partial.
  - Diff POT versions to identify renamed vs genuinely new strings before translator workload estimation.
  - For research runs, cluster entries by domain (models/layouts/options) to prioritize review and regression checks.

