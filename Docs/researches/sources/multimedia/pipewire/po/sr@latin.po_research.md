# Research: sources/multimedia/pipewire/po/sr@latin.po

Source group: `group-025543-b9d458e7dcc9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/pipewire/po/sr@latin.po`
- **Purpose:** Serbian (Latin script) localization for PipeWire CLI help, device/profile labels, and ALSA/BlueZ runtime messages.
- **Important symbols/config:** `Plural-Forms` has 3-form Serbian logic; metadata is current (`POT-Creation-Date: 2026-04-09`, `PO-Revision-Date: 2026-04-11`); broad coverage of `pw-cat`, `pw-cli`, ALSA ACP, BlueZ A2DP/BAP/ASHA strings.
- **Dependencies:** GNU gettext workflow (`msgid/msgstr`, `msgid_plural/msgstr[n]`), plus source string extraction from PipeWire C files.
- **Integration role:** Feeds localized strings shown by PipeWire tools and audio profile/device naming in desktop/session UIs.
- **Risks:** Some terminology/style inconsistencies (loanwords/transliterations, mixed register) could reduce UX consistency; placeholder-heavy strings require strict format parity checks.
- **Study notes:** This file appears actively maintained and tracks recent feature strings (BAP, ASHA, MIDI clip, SysEx-related help text).

## FILE: `sources/multimedia/pipewire/po/sv.po`
- **Purpose:** Swedish localization of core PipeWire user-facing text.
- **Important symbols/config:** Includes translator glossary comments (useful for terminology consistency); `Plural-Forms: nplurals=2; plural=n != 1;`; revision is recent (2026-02-22).
- **Dependencies:** gettext + PipeWire source references across daemon/tools/ALSA/BlueZ.
- **Integration role:** Swedish strings for command help, audio endpoint names, and diagnostic warnings.
- **Risks:** Minor translation gaps/quality nits remain (e.g., one `Show version` left English in `pw-cli` block); possible lag versus newer msgids introduced after this POT cut.
- **Study notes:** Overall high completeness and quality; glossary at top is a strong maintenance aid.

## FILE: `sources/multimedia/pipewire/po/ta.po`
- **Purpose:** Tamil localization file for PipeWire.
- **Important symbols/config:** Very old translator/revision metadata (`PO-Revision-Date: 2012`), POT from 2021; many `msgstr ""` entries and many `#, fuzzy` markers; header contains unusual extra blank lines and escaped newline artifacts.
- **Dependencies:** gettext pipeline and historic source paths (`src/examples/media-session/...`) indicating older extraction era.
- **Integration role:** Intended to provide Tamil UI/CLI/runtime strings, but currently only partial.
- **Risks:** High risk of incomplete localization (English fallback), stale/obsolete mappings, and fuzzy entries leaking low-quality translations.
- **Study notes:** Needs full `msgmerge` against current POT, fuzzy triage, and completion pass for modern BlueZ/CLI options.

## FILE: `sources/multimedia/pipewire/po/te.po`
- **Purpose:** Telugu localization file for PipeWire.
- **Important symbols/config:** Same aging pattern as `ta.po` (`PO-Revision-Date: 2012`, POT 2021), many untranslated/fuzzy entries.
- **Dependencies:** gettext + older source references (including legacy media-session paths).
- **Integration role:** Should localize Telugu command/device/profile strings but appears only partially usable.
- **Risks:** High functional l10n gaps, stale terminology, and potential mismatch with current source msgids.
- **Study notes:** Prioritize modernization: sync with latest POT, resolve fuzzy strings, validate placeholders/plurals after merge.

## FILE: `sources/multimedia/pipewire/po/tr.po`
- **Purpose:** Turkish localization for PipeWire.
- **Important symbols/config:** Current metadata (`POT-Creation-Date: 2025-10-24`, same-day revision); Turkish plural rule `nplurals=1`.
- **Dependencies:** gettext + current PipeWire msgids (daemon/tools/ALSA/BlueZ including BAP/ASHA).
- **Integration role:** Provides near-complete Turkish UX across CLI help, routing/device labels, and ALSA diagnostics.
- **Risks:** Low structural risk; mainly terminology consistency checks across technical audio terms.
- **Study notes:** This is one of the stronger, up-to-date locale files in the set.

## FILE: `sources/multimedia/pipewire/po/uk.po`
- **Purpose:** Ukrainian localization for PipeWire.
- **Important symbols/config:** Older snapshot (`POT-Creation-Date: 2023-02-06`); 3-form Slavic plural expression; contains older msgid variants (e.g., tunnel format `%s/%s`).
- **Dependencies:** gettext with older source line mappings and mixed-era msgids.
- **Integration role:** Ukrainian strings for CLI, profile naming, and runtime warnings.
- **Risks:** Drift from modern upstream strings/options; partial feature coverage likely missing for post-2023 additions.
- **Study notes:** File quality is decent but version age suggests a refresh cycle is needed.

## FILE: `sources/multimedia/pipewire/po/zh_CN.po`
- **Purpose:** Simplified Chinese localization for PipeWire.
- **Important symbols/config:** Very recent (`POT-Creation-Date: 2026-04-08`, revision 2026-04-09); plural rule `nplurals=1`; broad modern coverage including BAP/ASHA and advanced `pw-cat` options.
- **Dependencies:** gettext + current PipeWire source references.
- **Integration role:** Main zh_CN user-visible localization for CLI help, devices/profiles, and warnings.
- **Risks:** At least one probable translation omission in `pw-cli` help (`-r, --remote` line present in `msgid` but absent in `msgstr`); minor phrasing typos in diagnostics.
- **Study notes:** Overall strong and current; targeted QA should focus on help-text completeness and wording polish.

## FILE: `sources/multimedia/pipewire/po/zh_TW.po`
- **Purpose:** Traditional Chinese (Taiwan) localization for PipeWire.
- **Important symbols/config:** Current 2026 metadata; plural rule `nplurals=1`; complete coverage of modern options and BlueZ profiles.
- **Dependencies:** gettext + PipeWire source msgids.
- **Integration role:** zh_TW localization for command help, endpoint naming, and ALSA/BlueZ diagnostics.
- **Risks:** Low completeness risk; some repeated wording typos (e.g., likely “很能” vs “很可能”) in ALSA warning translations.
- **Study notes:** High-coverage file; a focused linguistic proofread would likely close remaining quality gaps.

