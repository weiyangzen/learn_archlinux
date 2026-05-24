# Research: sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/ml.po

Source group: `group-010112-5d2e7abbf5d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/mk.po`
- **Purpose:** Macedonian (`mk`) gettext catalog for timezone labels used by GNOME Control Center’s Date & Time panel.
- **Important symbols/config:** Standard PO header (`Project-Id-Version: timezones`, `POT-Creation-Date: 2010-08-16`), `msgid` values tied to `timezones.h` keys, heavy use of `#, fuzzy`, plus obsolete `#~` entries.
- **Dependencies:** Generated/consumed through gettext tooling and the upstream `timezones.h` template list (IANA timezone IDs + helper comments).
- **Integration role:** Supplies localized timezone names/descriptions at runtime; missing/invalid entries fall back to source English.
- **Risks observed:** Very stale metadata (`PO-Revision-Date: 2004`), many untranslated comment strings (`msgstr ""`), many fuzzy mappings, and some clearly wrong fuzzy carryovers (example: “Aleutian Islands” mapped to an Australia string).
- **Study notes:** High-priority candidate for refresh: clear fuzzies, fill empty descriptive strings, and re-sync against current timezone template/aliases.

## FILE: `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/ml.po`
- **Purpose:** Malayalam timezone localization catalog for the same GNOME Date & Time timezone list.
- **Important symbols/config:** PO header shows 2010 revision; includes plural form rule; broad coverage of both canonical IDs and alias IDs (`Asia/Kolkata` + `Asia/Calcutta`, etc.), plus descriptive comment translations.
- **Dependencies:** gettext PO pipeline + `timezones.h` extraction source.
- **Integration role:** Provides Malayalam display names in timezone selection UI, including regional disambiguation strings (“most locations”, province/region notes).
- **Risks observed:** Header quality issues (`Language:` empty, `Language-Team` placeholder-like), and likely aging against modern tzdb naming/political updates even if coverage is high.
- **Study notes:** Functionally much more complete than `mk.po`; main maintenance need is metadata cleanup + drift check against latest timezone template.

## FILE: `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/mr.po`
- **Purpose:** Marathi (`mr`) translation catalog for timezone IDs and disambiguation text.
- **Important symbols/config:** PO metadata includes active translator history (2006–2010), plural rule, near-complete `msgid`/`msgstr` population including comment labels.
- **Dependencies:** gettext + shared `timezones.h` source list.
- **Integration role:** Feeds Marathi timezone names/descriptions in GNOME datetime UI; supports both modern and legacy timezone aliases.
- **Risks observed:** Mostly complete, but contains quality anomalies (direction mismatches in some translations, typo/noise like double slashes or stray spacing, occasional odd token artifacts such as `(_B)` in a timezone label).
- **Study notes:** Better baseline than `mk.po`; recommended pass is QA-focused (consistency/typo audit) rather than wholesale missing-translation work.

