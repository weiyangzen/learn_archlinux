# Research: sources/multimedia/pipewire/po/id.po

Source group: `group-025540-03fd41d93e05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/po/eo.po`
- **Purpose:** Esperanto gettext catalog for PipeWire UI/CLI/device-profile strings.
- **Important symbols/config:** Standard PO header (`Language: eo`, `Plural-Forms: nplurals=2; plural=n != 1;`), many `c-format` and pluralized ALSA warning entries.
- **Dependencies:** Gettext/msgfmt pipeline; source string keys come from `src/daemon`, `src/tools`, `spa/plugins/alsa`, `spa/plugins/bluez5`.
- **Integration role:** Localizes daemon help, `pw-cat`/`pw-cli` help text, ALSA mixer labels, Bluetooth profile names.
- **Risks:** Many empty `msgstr` values (including diagnostics/help), so users will see English fallbacks; catalog is from older template era (2021).
- **Study notes:** Good baseline for older keyset; compare with newer locales (`fi`, `id`) to identify missing newer PipeWire/BlueZ strings.

## `sources/multimedia/pipewire/po/es.po`
- **Purpose:** Spanish localization catalog for the same core PipeWire strings.
- **Important symbols/config:** `Plural-Forms: nplurals=2; plural=n != 1;`, many `#, fuzzy` flags, several untranslated entries.
- **Dependencies:** Same gettext flow and source domains (daemon/tools/ALSA/BlueZ).
- **Integration role:** Provides Spanish labels for audio routes/profiles and runtime warnings.
- **Risks:** Fuzzy translations can be outdated or semantically weak; untranslated BlueZ profile strings reduce UX consistency.
- **Study notes:** Contains broad coverage but quality debt is visible in fuzzy markers and partial CLI/help coverage.

## `sources/multimedia/pipewire/po/fi.po`
- **Purpose:** Finnish localization with notably newer PipeWire coverage.
- **Important symbols/config:** Newer header dates (2024), expanded command help (`--properties`, `--monitor`, `--raw`, `--encoded`), and newer BlueZ BAP/HFP labels.
- **Dependencies:** Gettext plus newer source tree symbols (`module-fallback-sink`, `module-zeroconf-discover`, extended BlueZ device profiles).
- **Integration role:** High-coverage locale for modern PipeWire feature set.
- **Risks:** Low obvious translation risk; main risk is future drift as upstream strings evolve quickly.
- **Study notes:** Strong reference locale for updating older PO files due breadth and recency.

## `sources/multimedia/pipewire/po/fr.po`
- **Purpose:** French localization for older PipeWire keyset.
- **Important symbols/config:** 2021 template, plural rule `plural=n > 1;`, many `fuzzy` entries and some blank translations.
- **Dependencies:** Standard gettext + ALSA/BlueZ strings.
- **Integration role:** Covers major mixer/device labels but with partial freshness.
- **Risks:** Fuzzy/blank entries around newer profile names and diagnostics; likely mixed French/English runtime text.
- **Study notes:** Similar maturity pattern to `es.po`; prioritize defuzzy pass and untranslated BlueZ/CLI lines.

## `sources/multimedia/pipewire/po/gl.po`
- **Purpose:** Galician localization with mid-generation PipeWire coverage.
- **Important symbols/config:** 2022 metadata, includes tunnel/zeroconf/dummy-output strings and `--properties`; most entries translated.
- **Dependencies:** Gettext plus modules in `module-protocol-pulse`, `module-zeroconf-discover`, ALSA, BlueZ.
- **Integration role:** Good end-user localization across daemon, tools, network-discovered devices, and audio profiles.
- **Risks:** Still tied to older source snapshot (pre-latest feature additions in newer locales).
- **Study notes:** More complete than many 2021-era files; useful intermediate reference.

## `sources/multimedia/pipewire/po/gu.po`
- **Purpose:** Gujarati localization, largely legacy and partial.
- **Important symbols/config:** Very old revision date (2012) on a 2021 POT; many `fuzzy` and empty strings; `Language:` header appears empty.
- **Dependencies:** Same gettext and ALSA/BlueZ string domains.
- **Integration role:** Partial Gujarati coverage for core mixer labels; limited for help text and newer profile strings.
- **Risks:** High staleness, possible metadata issues (`Language` unset), many untranslated entries causing heavy English fallback.
- **Study notes:** Needs structural cleanup + retranslation pass before quality use.

## `sources/multimedia/pipewire/po/he.po`
- **Purpose:** Hebrew localization for 2021-era keyset.
- **Important symbols/config:** `Plural-Forms: nplurals=2; plural=(n != 1);`, many translated ALSA labels, but several blank entries remain.
- **Dependencies:** Gettext, ALSA/BlueZ source strings.
- **Integration role:** Supplies RTL locale for mixer/device labels and part of diagnostics.
- **Risks:** Incomplete help/diagnostic/profile translations; possible mixed-language UI.
- **Study notes:** Better than legacy 2012 locales, but still incomplete for full runtime consistency.

## `sources/multimedia/pipewire/po/hi.po`
- **Purpose:** Hindi localization, legacy and only partially maintained.
- **Important symbols/config:** 2012 revision with many trailing blank header lines; numerous `fuzzy` entries and untranslated strings.
- **Dependencies:** Standard gettext + daemon/tools/ALSA/BlueZ keys.
- **Integration role:** Provides partial Hindi labels, mostly around ALSA mixer terms.
- **Risks:** High translation drift and incomplete coverage, especially CLI help and BlueZ profile strings.
- **Study notes:** Similar remediation priority as `gu.po`: metadata hygiene + fuzzy cleanup + missing strings.

## `sources/multimedia/pipewire/po/hr.po`
- **Purpose:** Croatian localization with broader, newer feature coverage.
- **Important symbols/config:** 2022 template, Croatian 3-form plural rule, includes tunnel/zeroconf/dummy-output and newer BlueZ BAP/HFP strings.
- **Dependencies:** Gettext plus extended module set in newer PipeWire.
- **Integration role:** Strong, near-complete localization across tools/modules/profiles.
- **Risks:** Low immediate risk; keep synced as upstream adds new keys.
- **Study notes:** Good quality reference for Slavic pluralized warning messages.

## `sources/multimedia/pipewire/po/hu.po`
- **Purpose:** Hungarian localization with similarly modern coverage.
- **Important symbols/config:** 2022 metadata, consistent translated CLI/module/profile strings, plural rule `n != 1`.
- **Dependencies:** Gettext + modern PipeWire modules and BlueZ profiles.
- **Integration role:** High-coverage end-user localization including diagnostics and profile naming.
- **Risks:** Minor risk of term inconsistency in long help text wrapping; otherwise solid.
- **Study notes:** Strong reference file for complete, well-maintained PO structure.

## `sources/multimedia/pipewire/po/id.po`
- **Purpose:** Indonesian localization with very recent maintenance.
- **Important symbols/config:** 2024 revision, plural rule single-form (`nplurals=1`), includes latest-ish CLI/options and BAP/HFP profile strings.
- **Dependencies:** Gettext + newer source symbols (`--encoded`, monitor mode, BAP profiles).
- **Integration role:** Comprehensive localization across daemon/tools/network discovery/ALSA/BlueZ.
- **Risks:** Low; watch for terminology consistency (“dummy”, “stream”, technical borrowings).
- **Study notes:** One of the best “current” references for modern key coverage.

## `sources/multimedia/pipewire/po/it.po`
- **Purpose:** Italian localization for older 2021 keyset, mostly translated.
- **Important symbols/config:** Good ALSA/BlueZ coverage; some empty strings and at least one untranslated entry (`Mono Chat + 7.1 Surround`).
- **Dependencies:** Gettext + daemon/tools/ALSA/BlueZ domains.
- **Integration role:** Strong UI translation for mixer/device labels; weaker for some help/profile additions.
- **Risks:** Header appears malformed around `Language-Team` concatenation, which may affect metadata tooling; some missing strings remain.
- **Study notes:** Functional for users, but metadata/header cleanup and completion pass recommended.

## `sources/multimedia/pipewire/po/ja.po`
- **Purpose:** Japanese localization, largely older and partially stale.
- **Important symbols/config:** 2016 revision against 2021 template; many untranslated/fuzzy entries; malformed `(invalid)` translation and duplicated `Plural-Forms:` token in header.
- **Dependencies:** Gettext + daemon/tools/ALSA/BlueZ keys.
- **Integration role:** Covers many core mixer labels but weak on newer CLI/profile/help text.
- **Risks:** Metadata/translation quality issues (header oddities, fuzzy strings, blanks) can reduce correctness and maintainability.
- **Study notes:** Needs focused QA: header normalization, fuzzy resolution, and update from newer templates/locales.

