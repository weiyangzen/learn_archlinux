# Research: sources/multimedia/pipewire/po/pipewire.pot

Source group: `group-025542-34dfc0ec5b9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/po/pa.po` (Punjabi)
- **Purpose:** Punjabi localization catalog for PipeWire UI/CLI/device-profile strings.
- **Important symbols/config:** Standard gettext header (`Project-Id-Version`, `POT-Creation-Date`, `Plural-Forms: nplurals=2`), many `#, fuzzy` entries, many empty `msgstr`.
- **Dependencies:** Generated from source refs in `src/*` and `spa/plugins/*`; consumed via gettext at runtime.
- **Integration role:** Localizes daemon help, `pw-cat`/`pw-cli` help, ALSA profile labels, BlueZ profile names.
- **Risks:** Very stale (`PO-Revision-Date: 2012`) vs newer template era; high untranslated/fuzzy rate; likely user-facing English fallback and mistranslations.
- **Study notes:** Good candidate for sync/rebase against current `.pot` before translation work.

## `sources/multimedia/pipewire/po/pipewire.pot`
- **Purpose:** Canonical translation template (source-of-truth `msgid`s) for all language `.po` files.
- **Important symbols/config:** Placeholder metadata, no real `msgstr`, includes current option/help strings and device profile vocabulary (A2DP/BAP/HFP, ALSA labels, tunnel strings).
- **Dependencies:** Built from code extraction (`xgettext`-style pipeline) from daemon, modules, tools, ALSA/BlueZ plugins.
- **Integration role:** Baseline used by translators and merge tools (`msgmerge`) to update locale catalogs.
- **Risks:** If translators don’t regularly merge from this file, localized docs/CLI drift quickly.
- **Study notes:** Use as diff anchor to assess locale completeness and feature coverage.

## `sources/multimedia/pipewire/po/pl.po` (Polish)
- **Purpose:** Polish localization, apparently actively maintained.
- **Important symbols/config:** `POT-Creation-Date: 2025-09-13`, `PO-Revision-Date: 2025-09-13`; plural form with 3 categories; broad coverage including newer CLI flags/modes and BlueZ additions.
- **Dependencies:** Same gettext/runtime path; aligned to newer source line numbers.
- **Integration role:** Near-complete user-facing Polish experience for CLI/help/device naming.
- **Risks:** Low relative risk; mainly regression risk when upstream adds new strings.
- **Study notes:** Strong reference locale for other Slavic translations and terminology consistency.

## `sources/multimedia/pipewire/po/pt.po` (Portuguese)
- **Purpose:** European Portuguese localization.
- **Important symbols/config:** `POT-Creation-Date: 2021-11-17`, `PO-Revision-Date: 2022-03-30`; plural form `nplurals=2`; includes some obsolete `#~` entries.
- **Dependencies:** Bound to older extraction set and older line mappings.
- **Integration role:** Provides broad translation coverage for older command/module vocabulary.
- **Risks:** Likely missing newer options/features (post-2021); obsolete entries indicate drift.
- **Study notes:** Needs merge with current `.pot` and cleanup of obsolete/fuzzy items.

## `sources/multimedia/pipewire/po/pt_BR.po` (Brazilian Portuguese)
- **Purpose:** pt_BR localization for PipeWire.
- **Important symbols/config:** `POT-Creation-Date: 2022-09-30`, but `PO-Revision-Date: 2022-01-25` (metadata mismatch); plural form `nplurals=2`.
- **Dependencies:** gettext + upstream refs; includes BAP/HFP strings from that generation.
- **Integration role:** Main Brazilian Portuguese UX text for CLI/device profiles.
- **Risks:** Date mismatch suggests stale or partially merged state; may miss later strings and contain wording inconsistencies.
- **Study notes:** Run `msgmerge` + QA pass for metadata correctness and new-string coverage.

## `sources/multimedia/pipewire/po/ro.po` (Romanian)
- **Purpose:** Romanian localization.
- **Important symbols/config:** Based on 2021 template; revision 2022; plural rule with 3 forms.
- **Dependencies:** gettext pipeline; older source references.
- **Integration role:** Delivers substantial Romanian translations for CLI and ALSA/BlueZ labels.
- **Risks:** Aging catalog; likely lacks newer PipeWire features/options introduced after 2021.
- **Study notes:** Mostly translated for its era; prioritize update to latest template.

## `sources/multimedia/pipewire/po/ru.po` (Russian)
- **Purpose:** Russian localization.
- **Important symbols/config:** `POT-Creation-Date: 2023-05-28`, `PO-Revision-Date: 2023-11-28`; plural rule with 3 forms; wide coverage including BAP strings.
- **Dependencies:** gettext runtime and extracted refs from daemon/tools/plugins.
- **Integration role:** Strong RU coverage across CLI help and profile naming.
- **Risks:** Some mixed/untranslated technical fragments in help text indicate quality hotspots; still may lag latest 2025/2026 options.
- **Study notes:** Good mid-recent catalog; targeted QA on command-help blocks recommended.

## `sources/multimedia/pipewire/po/si.po` (Sinhala)
- **Purpose:** Sinhala locale scaffold.
- **Important symbols/config:** Autogenerated header (`Last-Translator: Automatically generated`), nearly all `msgstr` empty.
- **Dependencies:** Template-derived; no substantive human translation yet.
- **Integration role:** Currently functions mostly as placeholder, causing fallback to source English.
- **Risks:** Effectively untranslated locale; poor localized UX.
- **Study notes:** High-priority candidate for initial translation pass; start with high-visibility CLI/help strings.

## `sources/multimedia/pipewire/po/sk.po` (Slovak)
- **Purpose:** Slovak localization, partially translated.
- **Important symbols/config:** `PO-Revision-Date: 2020-11-25`, `POT-Creation-Date: 2021-04-18`; multiple `#, fuzzy` and many empty plural/error messages.
- **Dependencies:** Older extraction, gettext runtime.
- **Integration role:** Provides partial Slovak UI/device naming; some critical CLI/help still untranslated.
- **Risks:** Stale + fuzzy/empty entries can degrade consistency and leave untranslated output.
- **Study notes:** Needs refresh against current template and focused completion of error/plural strings.

## `sources/multimedia/pipewire/po/sl.po` (Slovenian)
- **Purpose:** Slovenian localization, very recent and extensive.
- **Important symbols/config:** `POT-Creation-Date: 2026-02-09`, revision 2026; plural rule with 4 forms; includes newest `pw-cat` capability-list strings and modern BlueZ entries.
- **Dependencies:** Closely tracks latest source refs.
- **Integration role:** High-coverage modern locale, including advanced CLI option descriptions.
- **Risks:** Minor QA risks from formatting/terminology inconsistencies in long help blocks.
- **Study notes:** Useful “latest-generation” reference for newly introduced strings and option semantics.

## `sources/multimedia/pipewire/po/sr.po` (Serbian)
- **Purpose:** Serbian localization, recently updated.
- **Important symbols/config:** `POT-Creation-Date: 2026-04-09`, revision 2026; plural rule with 3 forms; includes latest options (monitor capture, auto A2DP preference, Bluetooth handsfree naming).
- **Dependencies:** Current gettext extraction set from daemon/tools/plugins.
- **Integration role:** Comprehensive Serbian localization for contemporary PipeWire feature set.
- **Risks:** As with any fresh large update, risk is translation consistency in technical terminology across new strings.
- **Study notes:** High-value current locale; good comparator against `sl.po` for newest upstream message additions.

