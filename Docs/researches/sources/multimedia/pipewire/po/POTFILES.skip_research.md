# Research: sources/multimedia/pipewire/po/POTFILES.skip

Source group: `group-025539-f8bfa6f81f41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/pipewire/po/LINGUAS`
- **Purpose:** Declares which locale catalogs are built/installed for PipeWire i18n.
- **Important symbols/configuration:** One locale code per line (`af`, `ar`, `sr@latin`, `zh_CN`, `zh_TW`, etc.); this is effectively the allowlist for `po/*.po`.
- **Dependencies:** GNU gettext/meson translation pipeline consumes this list.
- **Integration role:** Controls translation coverage at build/package time.
- **Risks:** Missing locale here means its `.po` is ignored; stale locale codes can break packaging expectations.
- **Study notes:** Includes language/script variants (`sr` vs `sr@latin`) and regional variants (`pt` vs `pt_BR`).

## FILE: `sources/multimedia/pipewire/po/POTFILES.in`
- **Purpose:** Source file manifest for string extraction into the POT template.
- **Important symbols/configuration:** Paths across daemon, modules, tools, and SPA plugins.
- **Dependencies:** `xgettext`-style extraction tooling reads this list.
- **Integration role:** Defines translatable surface area.
- **Risks:** `src/tools/pw-cat.c` appears twice (duplicate extraction noise); omissions here silently drop strings from translation workflow.
- **Study notes:** Focuses on runtime/user-facing components (CLI help text, device/profile labels, module names).

## FILE: `sources/multimedia/pipewire/po/POTFILES.skip`
- **Purpose:** Explicitly excludes files from translation extraction.
- **Important symbols/configuration:** Skips systemd unit templates (`pipewire.service.in`, `pipewire-pulse.service.in`).
- **Dependencies:** Used by gettext extraction logic.
- **Integration role:** Prevents accidental localization of service-unit content.
- **Risks:** If user-facing text enters skipped files, it will remain untranslated.
- **Study notes:** Suggests maintainers consider these templates non-localizable infra text.

## FILE: `sources/multimedia/pipewire/po/af.po`
- **Purpose:** Afrikaans translation catalog.
- **Important symbols/configuration:** Header shows `POT-Creation-Date: 2021-04-18`, `PO-Revision-Date: 2019-01-09`, plural form `nplurals=2`.
- **Dependencies:** Bound to msgids from daemon/tools/ALSA/BlueZ components.
- **Integration role:** Provides localized UI/CLI/device labels where translated.
- **Risks:** Large number of empty `msgstr` and `#, fuzzy` markers; references older source paths (e.g., media-session), indicating drift.
- **Study notes:** Partial device-label coverage is good, but operational/help text is mostly untranslated.

## FILE: `sources/multimedia/pipewire/po/ar.po`
- **Purpose:** Arabic translation catalog.
- **Important symbols/configuration:** Modern header (`POT 2024-02-25`, `PO 2025-06-22`), Arabic plural rule (`nplurals=6`).
- **Dependencies:** Tracks newer BlueZ/CLI strings (BAP profiles, monitor flag, encoded/DSD modes).
- **Integration role:** High-coverage locale for current-ish string set.
- **Risks:** Some formatting/line-break oddities in long option help translations may affect readability.
- **Study notes:** Good indicator of newer upstream msgids compared to many older `.po` files.

## FILE: `sources/multimedia/pipewire/po/as.po`
- **Purpose:** Assamese translation catalog.
- **Important symbols/configuration:** Very old revision (`2012`) with newer POT date (`2021`), plural form `nplurals=2`.
- **Dependencies:** Same gettext msgid/msgstr workflow.
- **Integration role:** Partial localization; many strings fallback to English.
- **Risks:** Many empty/fuzzy entries; visible quality issues (copied/mismatched translations in some diagnostics).
- **Study notes:** Needs refresh pass before relying on it for UX quality.

## FILE: `sources/multimedia/pipewire/po/be.po`
- **Purpose:** Belarusian translation catalog.
- **Important symbols/configuration:** `PO-Revision-Date: 2023-03-11`, plural form `nplurals=3` (Slavic logic).
- **Dependencies:** Covers daemon/tools/ALSA/BlueZ strings from older template generation.
- **Integration role:** Strong coverage for the included msgid set.
- **Risks:** POT is older (`2021`), so newer features/options are likely missing.
- **Study notes:** Generally consistent and complete within its template generation era.

## FILE: `sources/multimedia/pipewire/po/bg.po`
- **Purpose:** Bulgarian translation catalog.
- **Important symbols/configuration:** Header near PipeWire 1.0 timeframe (`POT 2022`, `PO 2023`), plural form `nplurals=2`.
- **Dependencies:** Includes newer items like BAP and HFP variants.
- **Integration role:** Broad localization for mid/newer msgid set.
- **Risks:** Apparent string anomalies/typos (e.g., trailing `<` in a couple of translations) suggest QA gaps.
- **Study notes:** Good coverage but worth syntax/QA lint before release packaging.

## FILE: `sources/multimedia/pipewire/po/bn_IN.po`
- **Purpose:** Bengali (India) translation catalog.
- **Important symbols/configuration:** Old revision (`2012`), `Language:` header appears empty, many fuzzy entries.
- **Dependencies:** Standard gettext catalog behavior.
- **Integration role:** Limited practical localization due to untranslated/low-quality areas.
- **Risks:** Significant staleness and placeholder-like/mismatched translations.
- **Study notes:** High-priority candidate for translation maintenance if locale quality matters.

## FILE: `sources/multimedia/pipewire/po/ca.po`
- **Purpose:** Catalan translation catalog (actively maintained by Softcatalà).
- **Important symbols/configuration:** Very recent POT (`2025-07-20`), extensive option/profile coverage (raw/sysEx, BAP, ASHA, monitor, context properties).
- **Dependencies:** Tracks contemporary PipeWire features and BlueZ profile strings.
- **Integration role:** One of the most complete and up-to-date locale files in this group.
- **Risks:** `PO-Revision-Date` predates `POT-Creation-Date` (potential unmerged template updates); at least one obvious semantic mismatch (`Bass Boost` text).
- **Study notes:** Best reference locale for current feature vocabulary, but still requires spot QA.

## FILE: `sources/multimedia/pipewire/po/cs.po`
- **Purpose:** Czech translation catalog.
- **Important symbols/configuration:** `POT 2022`, `PO 2022`, plural form `nplurals=3`.
- **Dependencies:** Includes modern BlueZ/BAP strings and expanded CLI options for that era.
- **Integration role:** High coverage and generally consistent style.
- **Risks:** Not latest template generation; may miss newest msgids after 2022.
- **Study notes:** Solid baseline locale for Central-European pluralization and terminology.

## FILE: `sources/multimedia/pipewire/po/da.po`
- **Purpose:** Danish translation catalog.
- **Important symbols/configuration:** `POT 2021`, `PO 2021`, plural form `nplurals=2`.
- **Dependencies:** Older msgid set (pre-later feature additions).
- **Integration role:** Good completeness for that snapshot.
- **Risks:** Staleness vs newer source strings; minor wording/typo quality issues visible in some entries.
- **Study notes:** Functionally usable but not representative of latest PipeWire feature text.

## FILE: `sources/multimedia/pipewire/po/de.po`
- **Purpose:** German translation catalog (actively maintained).
- **Important symbols/configuration:** `POT/PO 2024-09-27`, includes newer daemon verbosity/property flags and modern BlueZ profiles.
- **Dependencies:** Closely aligned to contemporary source references.
- **Integration role:** High-quality, high-coverage major locale.
- **Risks:** Minor wording consistency issues possible in long diagnostics/plurals; contains one obsolete commented msgid at end (normal cleanup artifact).
- **Study notes:** Strong candidate as reference for current CLI/device-string completeness.

## FILE: `sources/multimedia/pipewire/po/de_CH.po`
- **Purpose:** Swiss German variant catalog.
- **Important symbols/configuration:** Very old (`PO 2012`, `POT 2021`), many untranslated and `fuzzy` entries; header `Language: de` (not clearly variant-specific).
- **Dependencies:** Standard gettext handling, but sparse coverage.
- **Integration role:** Currently behaves mostly as fallback-to-English with partial German strings.
- **Risks:** High staleness, inconsistent quality, variant metadata ambiguity.
- **Study notes:** Needs substantial refresh or possible deprecation/merge strategy.

## FILE: `sources/multimedia/pipewire/po/el.po`
- **Purpose:** Greek translation catalog.
- **Important symbols/configuration:** Very old revision (`2014`) with newer POT date (`2021`), many fuzzy/untranslated entries.
- **Dependencies:** gettext plural form `nplurals=2`; tied to older source-era msgids.
- **Integration role:** Partial localization only.
- **Risks:** Significant drift and mistranslation risk in diagnostics/help text; untranslated modern features.
- **Study notes:** Maintenance debt is high; prioritize header update + fuzzy cleanup + sync with current POT.

