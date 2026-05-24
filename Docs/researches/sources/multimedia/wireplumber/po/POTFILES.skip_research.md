# Research: sources/multimedia/wireplumber/po/POTFILES.skip

Source group: `group-026368-8c8e6feb8b3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/wireplumber/po/LINGUAS`
- **Purpose & integration:** Master language list used by gettext/meson to decide which `.po` catalogs are built/installed for WirePlumber.
- **Key symbols/config & deps:** Plain locale codes (`af`, `de_CH`, `sr@latin`, `zh_CN`, etc.); consumed by Meson i18n/gettext tooling.
- **Risks & study notes:** Locale list quality directly controls shipped translation coverage; verify each listed locale actually has a maintained `.po`.

### FILE: `sources/multimedia/wireplumber/po/POTFILES.in`
- **Purpose & integration:** Declares translatable source inputs for template extraction.
- **Key symbols/config & deps:** References `src/scripts/monitors/alsa.lua`, `bluez-midi.lua`, `libcamera/name-node.lua`, and `po/conf.pot`; used by gettext extraction.
- **Risks & study notes:** Missing files here means missing msgids in catalogs; keep aligned with real string-bearing sources after monitor script refactors.

### FILE: `sources/multimedia/wireplumber/po/POTFILES.skip`
- **Purpose & integration:** Explicit skip-list for files intentionally excluded from translation extraction.
- **Key symbols/config & deps:** Skips systemd service templates (`wireplumber*.service.in` in system/user scopes).
- **Risks & study notes:** Prevents accidental extraction noise from service unit templates; revisit only if service-facing text must become localized.

### FILE: `sources/multimedia/wireplumber/po/af.po`
- **Purpose & integration:** Afrikaans catalog for WirePlumber runtime labels (`Built-in Audio`, `Modem`) from ALSA monitor.
- **Key symbols/config & deps:** `Language: af`, plural rule `nplurals=2`; source refs `alsa.lua:222/224`.
- **Risks & study notes:** Very old revision metadata (2019) vs newer sources; likely partial/outdated relative to newer msgids (Loopback/BLE MIDI/settings schema).

### FILE: `sources/multimedia/wireplumber/po/as.po`
- **Purpose & integration:** Assamese translations for basic ALSA node/device labels.
- **Key symbols/config & deps:** `Language: as`, plural `n != 1`; refs to `alsa.lua`.
- **Risks & study notes:** Old revision (2012) and narrow string set suggest stale coverage; compare against current `conf.pot`.

### FILE: `sources/multimedia/wireplumber/po/be.po`
- **Purpose & integration:** Belarusian catalog covering ALSA + libcamera labels, including `Loopback`.
- **Key symbols/config & deps:** `Language: be`, 3-form plural rule; refs include `alsa.lua` and `libcamera.lua`.
- **Risks & study notes:** Better freshness (2023) than many locales; still check alignment with newer `name-node.lua` path and settings-schema msgids.

### FILE: `sources/multimedia/wireplumber/po/bg.po`
- **Purpose & integration:** Bulgarian catalog with broad coverage: ALSA split/loopback labels, BLE MIDI, camera labels, many `wireplumber.conf` settings strings.
- **Key symbols/config & deps:** Includes `lua-format` msgids (`Split %s`, `BLE MIDI %d`) and schema-key comment paths.
- **Risks & study notes:** Large surface area means higher regression risk on schema changes; prioritize format-string safety and key drift checks.

### FILE: `sources/multimedia/wireplumber/po/bn_IN.po`
- **Purpose & integration:** Bengali (India) translations for minimal ALSA labels.
- **Key symbols/config & deps:** `bn_IN` file name, but header `Language:` is empty; `alsa.lua` refs only.
- **Risks & study notes:** Empty language metadata can break tooling expectations; very old revisions imply low coverage.

### FILE: `sources/multimedia/wireplumber/po/ca.po`
- **Purpose & integration:** Catalan catalog for ALSA and libcamera built-in device labels.
- **Key symbols/config & deps:** Updated metadata (2022), refs to `alsa.lua` and `libcamera.lua`.
- **Risks & study notes:** Missing newer config-schema/bluez-midi strings in shown content; verify completeness against latest POT.

### FILE: `sources/multimedia/wireplumber/po/conf.pot`
- **Purpose & integration:** Template POT for strings extracted from `wireplumber.conf` settings schema (names/descriptions).
- **Key symbols/config & deps:** Key pattern paths (`/wireplumber.settings.schema/.../(description|name)`), includes Bluetooth/device/linking/node/monitor settings.
- **Risks & study notes:** Central source for settings translation; any schema rename/value semantics change must regenerate this file.

### FILE: `sources/multimedia/wireplumber/po/cs.po`
- **Purpose & integration:** Czech translations for ALSA built-in/modem and libcamera front/back camera labels.
- **Key symbols/config & deps:** `Language: cs`, 3-form plural rule; `alsa.lua` + `libcamera.lua` refs.
- **Risks & study notes:** 2022-era snapshot; review for migration from `libcamera.lua` to `libcamera/name-node.lua` and settings-schema additions.

### FILE: `sources/multimedia/wireplumber/po/da.po`
- **Purpose & integration:** Danish minimal ALSA labels.
- **Key symbols/config & deps:** `Language: da`; only `Built-in Audio`/`Modem`.
- **Risks & study notes:** Old, very small catalog likely incomplete for modern WirePlumber strings.

### FILE: `sources/multimedia/wireplumber/po/de.po`
- **Purpose & integration:** German catalog with ALSA (`Loopback` included) and libcamera labels.
- **Key symbols/config & deps:** `Language: de`; refs at newer ALSA line numbers and `libcamera.lua`.
- **Risks & study notes:** Solid 2023 update, but still verify coverage for `conf.pot` settings and `name-node.lua` path updates.

### FILE: `sources/multimedia/wireplumber/po/de_CH.po`
- **Purpose & integration:** Swiss-German locale file with minimal ALSA labels.
- **Key symbols/config & deps:** File is `de_CH.po` but header `Language: de`; old metadata and limited msgids.
- **Risks & study notes:** Locale/header mismatch risk; likely fallback-equivalent to standard German with stale content.

### FILE: `sources/multimedia/wireplumber/po/el.po`
- **Purpose & integration:** Greek minimal ALSA translations.
- **Key symbols/config & deps:** `Language: el`; `alsa.lua` refs only.
- **Risks & study notes:** Very old revision date and narrow coverage indicate maintenance gap.

### FILE: `sources/multimedia/wireplumber/po/eo.po`
- **Purpose & integration:** Esperanto catalog for core ALSA labels.
- **Key symbols/config & deps:** `Language: eo`; `Modem` translation is empty in provided content.
- **Risks & study notes:** Incomplete msgstr indicates partial localization; fill missing entries and re-sync with current POT.

### FILE: `sources/multimedia/wireplumber/po/es.po`
- **Purpose & integration:** Spanish minimal ALSA label translations.
- **Key symbols/config & deps:** `Language: es`; only two msgids shown.
- **Risks & study notes:** Older dataset (2020/2022 POT) and small scope; likely lacking newer monitor/config schema strings.

### FILE: `sources/multimedia/wireplumber/po/fa.po`
- **Purpose & integration:** Persian catalog including ALSA loopback + libcamera labels.
- **Key symbols/config & deps:** `Language: fa`; refs include `alsa.lua` and `libcamera.lua`.
- **Risks & study notes:** Good relative recency (2023) but no shown settings-schema block; check for full parity with `conf.pot`.

### FILE: `sources/multimedia/wireplumber/po/fi.po`
- **Purpose & integration:** Finnish broad-coverage catalog: ALSA split/loopback, BLE MIDI, camera labels, many settings schema strings.
- **Key symbols/config & deps:** Uses `lua-format` entries and extensive `wireplumber.conf` schema key comments.
- **Risks & study notes:** High maintenance surface; validate format placeholders and keep synced when schema options evolve.

### FILE: `sources/multimedia/wireplumber/po/fr.po`
- **Purpose & integration:** French minimal ALSA labels.
- **Key symbols/config & deps:** `Language: fr`; old-style two-message content shown.
- **Risks & study notes:** Likely outdated/incomplete compared to modern msgid set.

### FILE: `sources/multimedia/wireplumber/po/gl.po`
- **Purpose & integration:** Galician minimal ALSA translations.
- **Key symbols/config & deps:** `Language: gl`; only built-in audio/modem.
- **Risks & study notes:** Old revision and narrow scope; likely missing later-added strings.

### FILE: `sources/multimedia/wireplumber/po/gu.po`
- **Purpose & integration:** Gujarati minimal ALSA translations.
- **Key symbols/config & deps:** Header `Language:` empty; `Built-in Audio`/`Modem` only.
- **Risks & study notes:** Empty language metadata + very old revision suggest tooling and completeness risks.

### FILE: `sources/multimedia/wireplumber/po/he.po`
- **Purpose & integration:** Hebrew catalog with ALSA loopback and libcamera labels.
- **Key symbols/config & deps:** `Language: he`; refs include `alsa.lua` and `libcamera.lua`.
- **Risks & study notes:** Moderately recent (2023) but shown excerpt lacks settings-schema coverage; check against `conf.pot`.

### FILE: `sources/multimedia/wireplumber/po/hi.po`
- **Purpose & integration:** Hindi catalog for ALSA and camera built-in labels.
- **Key symbols/config & deps:** Compact file with direct msgids (fewer translator comments than others).
- **Risks & study notes:** Limited scope suggests incomplete localization for newer schema and BLE MIDI strings.

### FILE: `sources/multimedia/wireplumber/po/hr.po`
- **Purpose & integration:** Croatian minimal ALSA labels.
- **Key symbols/config & deps:** `Language: hr`; plural rule for Croatian present.
- **Risks & study notes:** Older revision and only basic msgids; likely incomplete.

### FILE: `sources/multimedia/wireplumber/po/hu.po`
- **Purpose & integration:** Hungarian catalog for ALSA + libcamera built-in labels.
- **Key symbols/config & deps:** `Language: hu`; includes 2022 metadata and standard plural rule.
- **Risks & study notes:** Not showing schema/BLE MIDI translations; verify full coverage and header line-wrap integrity.

### FILE: `sources/multimedia/wireplumber/po/id.po`
- **Purpose & integration:** Indonesian catalog with ALSA loopback + BLE MIDI + camera labels.
- **Key symbols/config & deps:** Uses `lua-format` BLE MIDI placeholder; refs updated to `libcamera/name-node.lua`.
- **Risks & study notes:** Good modern structure; still verify consistency with settings-schema strings from `conf.pot`.

### FILE: `sources/multimedia/wireplumber/po/it.po`
- **Purpose & integration:** Italian minimal ALSA labels.
- **Key symbols/config & deps:** `Language: it`; only built-in/modem shown.
- **Risks & study notes:** Header has malformed language-team text and old revision; modernization likely needed.

### FILE: `sources/multimedia/wireplumber/po/ja.po`
- **Purpose & integration:** Japanese minimal ALSA labels.
- **Key symbols/config & deps:** `Language: ja`; plural form fixed to single plural category.
- **Risks & study notes:** Very old revision (2016) and narrow msgid coverage suggest stale localization.

### FILE: `sources/multimedia/wireplumber/po/ka.po`
- **Purpose & integration:** Georgian catalog with ALSA + camera + extensive settings schema translations.
- **Key symbols/config & deps:** Includes many `wireplumber.conf` key-path comments and standard plural rule.
- **Risks & study notes:** Broad catalog needs ongoing sync; watch translated terminology consistency and typo-level quality in long descriptions.

### FILE: `sources/multimedia/wireplumber/po/kk.po`
- **Purpose & integration:** Kazakh broad-coverage catalog: ALSA split/loopback, BLE MIDI, camera, settings schema.
- **Key symbols/config & deps:** `lua-format` entries and many schema-path comments from `wireplumber.conf`.
- **Risks & study notes:** High churn area; confirm placeholder fidelity and that `Plural-Forms: nplurals=1` aligns with project expectations.

### FILE: `sources/multimedia/wireplumber/po/kn.po`
- **Purpose & integration:** Kannada minimal ALSA labels.
- **Key symbols/config & deps:** `Language: kn`; only core msgids present.
- **Risks & study notes:** Stale and partial; likely missing most modern UI/config strings.

### FILE: `sources/multimedia/wireplumber/po/ko.po`
- **Purpose & integration:** Korean minimal ALSA labels.
- **Key symbols/config & deps:** `Language: ko`; single plural form; two msgids.
- **Risks & study notes:** Old revision and trailing spaces in msgstr can cause style noise; coverage appears minimal.

### FILE: `sources/multimedia/wireplumber/po/lt.po`
- **Purpose & integration:** Lithuanian minimal ALSA labels.
- **Key symbols/config & deps:** `Language: lt`; 3-form plural rule.
- **Risks & study notes:** Old revision and limited scope; likely missing many current msgids.

### FILE: `sources/multimedia/wireplumber/po/meson.build`
- **Purpose & integration:** Build-system logic for localization generation and gettext setup.
- **Key symbols/config & deps:** Imports `i18n` and `python`; optional `spa-json-dump`; conditional `custom_target('conf.pot')`; `i18n.gettext()` with bug-report address and keyword args.
- **Risks & study notes:** `conf.pot` generation is gated on both Python and `spa-json-dump`; absent tools silently reduce extracted config strings.

### FILE: `sources/multimedia/wireplumber/po/ml.po`
- **Purpose & integration:** Malayalam minimal ALSA labels.
- **Key symbols/config & deps:** Header fields partly empty (`Last-Translator`, `Language`).
- **Risks & study notes:** Metadata incompleteness and age suggest weak maintenance and potential tooling warnings.

### FILE: `sources/multimedia/wireplumber/po/mr.po`
- **Purpose & integration:** Marathi minimal ALSA labels.
- **Key symbols/config & deps:** `Language: mr`; two core msgids.
- **Risks & study notes:** Very old revision, likely outdated relative to current monitor/settings strings.

### FILE: `sources/multimedia/wireplumber/po/my.po`
- **Purpose & integration:** Burmese minimal ALSA labels.
- **Key symbols/config & deps:** `Language: my`; single plural form; two msgids.
- **Risks & study notes:** Limited coverage; unusual rendering in one translation string may need encoding/orthography review.

### FILE: `sources/multimedia/wireplumber/po/nl.po`
- **Purpose & integration:** Dutch minimal ALSA translations.
- **Key symbols/config & deps:** `Language: nl`; header has empty `Content-Transfer-Encoding`.
- **Risks & study notes:** Metadata issue plus narrow scope; likely incomplete for modern catalogs.

### FILE: `sources/multimedia/wireplumber/po/nn.po`
- **Purpose & integration:** Norwegian Nynorsk minimal ALSA labels.
- **Key symbols/config & deps:** `Language: nn`; standard 2-form plural rule.
- **Risks & study notes:** Old and small dataset; check for missing loopback/BLE MIDI/settings strings.

### FILE: `sources/multimedia/wireplumber/po/oc.po`
- **Purpose & integration:** Occitan catalog with ALSA loopback + BLE MIDI + camera labels.
- **Key symbols/config & deps:** Modern refs (`libcamera/name-node.lua`) and `lua-format` entry.
- **Risks & study notes:** No shown settings-schema block; confirm coverage parity with richer locales.

### FILE: `sources/multimedia/wireplumber/po/or.po`
- **Purpose & integration:** Odia minimal ALSA labels.
- **Key symbols/config & deps:** `Language: or`; header contains many blank lines/noise.
- **Risks & study notes:** Header cleanliness and very old revision are maintenance risks; coverage is minimal.

### FILE: `sources/multimedia/wireplumber/po/pa.po`
- **Purpose & integration:** Punjabi minimal ALSA labels.
- **Key symbols/config & deps:** Header `Language:` empty; plural form line missing trailing semicolon.
- **Risks & study notes:** Metadata syntax/emptiness can impact tooling; translations likely stale and partial.

### FILE: `sources/multimedia/wireplumber/po/pl.po`
- **Purpose & integration:** Polish catalog with ALSA loopback + BLE MIDI + camera labels.
- **Key symbols/config & deps:** Uses JSON-conf rule wording in comments and modern `name-node.lua` refs.
- **Risks & study notes:** Good 2024 freshness; still verify settings-schema strings availability since not shown in excerpt.

### FILE: `sources/multimedia/wireplumber/po/pt.po`
- **Purpose & integration:** Portuguese minimal ALSA labels.
- **Key symbols/config & deps:** `Language: pt`; classic two-msgid subset.
- **Risks & study notes:** Old snapshot and limited strings imply incomplete translation set for recent features.

### FILE: `sources/multimedia/wireplumber/po/pt_BR.po`
- **Purpose & integration:** Brazilian Portuguese catalog with ALSA loopback, BLE MIDI, and camera labels.
- **Key symbols/config & deps:** Modern metadata (2024), `lua-format` BLE MIDI, `name-node.lua` refs.
- **Risks & study notes:** Does not show `wireplumber.conf` schema block; check if conf strings are untranslated/missing.

### FILE: `sources/multimedia/wireplumber/po/ro.po`
- **Purpose & integration:** Romanian minimal ALSA labels.
- **Key symbols/config & deps:** `Language: ro`; plural rule for Romanian included.
- **Risks & study notes:** Limited string coverage and early revision suggest missing newer msgids.

### FILE: `sources/multimedia/wireplumber/po/ru.po`
- **Purpose & integration:** Russian catalog for ALSA loopback and libcamera labels.
- **Key symbols/config & deps:** `Language: ru`; modernized comments include VM overrides.
- **Risks & study notes:** No shown settings-schema coverage; compare with `conf.pot` to detect gaps.

### FILE: `sources/multimedia/wireplumber/po/si.po`
- **Purpose & integration:** Sinhala catalog scaffold with core ALSA msgids.
- **Key symbols/config & deps:** Placeholder metadata (`PO-Revision-Date: YEAR...`, auto translator), empty msgstr entries.
- **Risks & study notes:** Effectively untranslated; should be treated as bootstrap locale requiring full translation pass.

### FILE: `sources/multimedia/wireplumber/po/sk.po`
- **Purpose & integration:** Slovak catalog for ALSA + libcamera built-in labels.
- **Key symbols/config & deps:** `Language: sk`; plural forms defined; 2022 revision.
- **Risks & study notes:** Missing shown schema/BLE MIDI entries; verify completeness against current POT files.

### FILE: `sources/multimedia/wireplumber/po/sl.po`
- **Purpose & integration:** Slovenian broad-coverage catalog: ALSA split/loopback, BLE MIDI, camera labels, and extensive settings schema.
- **Key symbols/config & deps:** Modern metadata (2025), `lua-format` entries, many `wireplumber.conf` schema key paths.
- **Risks & study notes:** Large translation surface; keep synchronized with schema key additions and monitor terminology consistency.

### FILE: `sources/multimedia/wireplumber/po/sr.po`
- **Purpose & integration:** Serbian (Cyrillic) broad-coverage catalog for ALSA/bluez-midi/libcamera plus settings schema.
- **Key symbols/config & deps:** `lua-format` strings and large `wireplumber.conf` settings block.
- **Risks & study notes:** Recent updates (2026) are strong, but script/config churn can quickly desync long catalogs; placeholder safety remains important.

### FILE: `sources/multimedia/wireplumber/po/sr@latin.po`
- **Purpose & integration:** Serbian Latin-script counterpart to `sr.po` with similarly broad coverage.
- **Key symbols/config & deps:** Same msgid set pattern (ALSA split/loopback, BLE MIDI, camera, settings schema).
- **Risks & study notes:** High duplication maintenance with `sr.po`; ensure both variants stay aligned when msgids change.

### FILE: `sources/multimedia/wireplumber/po/sv.po`
- **Purpose & integration:** Swedish broad-coverage catalog including ALSA split/loopback, BLE MIDI, camera, and settings schema.
- **Key symbols/config & deps:** Modern metadata (2026), `lua-format` entries, extensive `wireplumber.conf` translations.
- **Risks & study notes:** Good maintenance recency; still validate for schema drift and placeholder correctness.

### FILE: `sources/multimedia/wireplumber/po/ta.po`
- **Purpose & integration:** Tamil minimal ALSA labels.
- **Key symbols/config & deps:** `Language: ta`; plural-forms line includes escaped `\\n` and header noise.
- **Risks & study notes:** Header formatting anomalies + old revision can cause parser/tooling issues; coverage remains minimal.

### FILE: `sources/multimedia/wireplumber/po/te.po`
- **Purpose & integration:** Telugu minimal ALSA labels.
- **Key symbols/config & deps:** `Language: te`; only basic built-in/modem entries shown.
- **Risks & study notes:** Old, sparse catalog with header noise; likely missing most modern translatable strings.

