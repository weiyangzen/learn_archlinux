# Research: sources/multimedia/wireplumber/po/zh_CN.po

Source group: `group-026369-7411b190d4b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/wireplumber/po/tr.po`
- **Purpose:** Turkish gettext catalog for WirePlumber UI/policy strings, including monitor-script labels (`alsa.lua`, `bluez-midi.lua`, `libcamera/name-node.lua`) and many `wireplumber.conf` settings schema names/descriptions.
- **Important symbols/config:** Standard PO header fields (`Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Plural-Forms: nplurals=1; plural=0;`), plus `msgid`/`msgstr` mappings and `#, lua-format` markers for formatted strings like `Split %s` and `BLE MIDI %d`.
- **Dependencies:** Depends on upstream extraction from Lua monitor scripts and `wireplumber.conf` schema paths (e.g., `/wireplumber.settings.schema/...`). Runtime consumers are gettext/libintl and WirePlumber components that emit these msgids.
- **Integration role:** Localizes user-visible policy/setting text for Turkish users; also reflects which config keys are currently exposed in this branch.
- **Risks:** Translation accuracy drift for nuanced audio-policy terms; placeholder safety (`%s`, `%d`) must stay intact; header uses future-dated 2025 template relative to older locale files, so cross-locale consistency may be uneven.
- **Study notes:** Contains expanded modern schema coverage (Bluetooth autoswitch, route mute-on-disconnect, node stream defaults), useful as a “current strings” reference.

## `sources/multimedia/wireplumber/po/uk.po`
- **Purpose:** Ukrainian PO catalog for a smaller/older WirePlumber string set, mainly ALSA and libcamera built-in device labels.
- **Important symbols/config:** Header shows older lineage (`Project-Id-Version: pipewire`, `POT-Creation-Date: 2022-12-13`), Ukrainian plural rule (`nplurals=3`), and limited `msgid` coverage (`Loopback`, `Built-in Audio`, `Modem`, camera labels).
- **Dependencies:** Same gettext pipeline; references older script paths/line mappings (`src/scripts/monitors/libcamera.lua` rather than newer `libcamera/name-node.lua` in other files).
- **Integration role:** Provides baseline Ukrainian localization for core device naming but not the broader settings-schema text seen in newer locales.
- **Risks:** Likely incomplete versus current template; missing newer setting strings can lead to English fallback in UI. Path/line references suggest potential lag after script refactors.
- **Study notes:** Good indicator of historical string set and migration point between older and newer monitor script structure.

## `sources/multimedia/wireplumber/po/zh_CN.po`
- **Purpose:** Simplified Chinese PO catalog with broad, up-to-date coverage of monitor labels and extensive `wireplumber.conf` settings schema localization.
- **Important symbols/config:** Header timestamps are recent (`POT-Creation-Date: 2026-04-30`, `PO-Revision-Date: 2026-05-07`), `Plural-Forms: nplurals=1; plural=0;`, formatted strings (`Split %s`, `BLE MIDI %d`), and many schema keys including newer `bluetooth.profile-preference`.
- **Dependencies:** Extracted from Lua monitors and schema comments in `wireplumber.conf`; consumed by gettext at runtime.
- **Integration role:** Appears to track current upstream strings closely; can act as a completeness benchmark for other locales.
- **Risks:** Terminology consistency across long settings descriptions is hard to maintain; any mismatch in placeholders/quoted option names (`quality`/`latency`) can cause UX confusion.
- **Study notes:** Rich source for understanding current policy surface area (linking behavior, route muting, DSP/mono flags, default target/volume restoration semantics).

## `sources/multimedia/wireplumber/po/zh_TW.po`
- **Purpose:** Traditional Chinese (Taiwan) localization file with minimal translated entries in this excerpt.
- **Important symbols/config:** Very old metadata mix (`PO-Revision-Date: 2020-01-11` vs `POT-Creation-Date: 2022-04-09`), plural form set to single plural, and only a subset of ALSA labels translated (`Built-in Audio`, `Modem`).
- **Dependencies:** Same gettext dependency chain; references older `alsa.lua` extraction context and `config.rules` comment style.
- **Integration role:** Partial localization layer; likely falls back to English for most modern strings.
- **Risks:** Significant staleness/incompleteness relative to newer templates; untranslated or outdated strings can reduce usability and consistency for zh_TW users.
- **Study notes:** Useful as a gap-analysis target when planning l10n refresh; compare against `zh_CN.po`/`tr.po` for missing keys.

