# Research: sources/multimedia/alsa-utils/po/sk.po

Source group: `group-023236-a251ca839ec3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-utils/po/ka.po` (Georgian)

- **Purpose:** Georgian gettext catalog for `alsa-utils` user-facing strings across `alsamixer`, `aplay/arecord`, `aconnect`, `aseqnet`, and `speaker-test`.
- **Important symbols/configuration:** Standard PO header (`Language: ka`, `Plural-Forms: nplurals=2; plural=(n != 1);`), many `#, c-format` entries, and translator-width-constrained tokens (`"O"`, `"M"`, `"L"`, `"R"`, `"CAPTURE"`).
- **Dependencies:** GNU gettext toolchain (`xgettext/msgmerge/msgfmt`), ALSA utilities’ `gettext()` calls, locale setup at runtime.
- **Integration role:** Loaded when locale is Georgian; provides CLI help, runtime errors, and TUI labels/hints in `alsa-utils`.
- **Risks:**  
  - Header quality issues (`Language-Team: Georgian <(nothing)>`) suggest weak metadata hygiene.  
  - Several likely typos/inconsistencies in translated diagnostics; could reduce operator clarity.  
  - Single-character/status translations and mnemonic-like strings (e.g., `&` in `"All"`) can break UI expectations if width/semantics differ.
- **Study notes:** Validate with `msgfmt --check-format`; compare against current POT for drift; specifically audit short constrained strings and keybinding/help text consistency.

## `sources/multimedia/alsa-utils/po/ko.po` (Korean)

- **Purpose:** Korean localization catalog for core ALSA utility programs and their TUI/CLI text.
- **Important symbols/configuration:** Header sets `Language: ko`, `Plural-Forms: nplurals=1; plural=0;`, revision date 2023-05-25; extensive `c-format` coverage.
- **Dependencies:** Same gettext/locale pipeline; relies on source `msgid` stability for correct lookup.
- **Integration role:** Korean runtime text for command usage, parameter errors, mixer UI labels, sequencer/network tool messages, and speaker-test output.
- **Risks:**  
  - Metadata inconsistency: top comment says “Basque translation”, indicating file lineage/copy artifacts.  
  - POT/base snapshot appears older than other locales (older line mappings/options), so missing/new strings are likely.  
  - Some wording/terminology appears awkward or machine-like; potential usability issues for troubleshooting.
- **Study notes:** Rebase with latest POT via `msgmerge`; run untranslated/fuzzy checks; perform targeted terminology review (`capture`, `period`, `buffer`, `xrun`, sequencer terms).

## `sources/multimedia/alsa-utils/po/sk.po` (Slovak)

- **Purpose:** Slovak translation catalog for ALSA command-line and mixer interfaces.
- **Important symbols/configuration:** Header includes `Language: sk`; no explicit plural rule shown in snippet (worth verifying); contains `c-format` and translator-constrained short tokens.
- **Dependencies:** gettext catalog compilation/loading plus ALSA utility message domains.
- **Integration role:** Supplies Slovak UI/help/error text for `alsamixer`, `aplay`, sequencer tools, and `speaker-test`.
- **Risks:**  
  - Mixed-language artifacts appear in `aseqnet` section (`Server-Modus`, `Client-Modus` in German), indicating translation contamination.  
  - Terminology/capitalization style varies; may impact consistency in operator-facing diagnostics.  
  - As with other locales, placeholder correctness and short-label width are critical.
- **Study notes:** Prioritize cleanup of mixed-language entries; enforce glossary consistency; run `msgfmt --check-format` and stale-string diff against current upstream POT.

