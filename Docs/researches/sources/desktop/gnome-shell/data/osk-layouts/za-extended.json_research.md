# Research: sources/desktop/gnome-shell/data/osk-layouts/za-extended.json

Source group: `group-010217-9c468a67d5e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/gnome-shell/data/osk-layouts/uk.json](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/data/osk-layouts/uk.json)
- **Purpose:** UK English (`locale: en-GB`) GNOME Shell on-screen keyboard (OSK) layout.
- **Important symbols/configuration:** 4 levels (`default`, `shift`, `opt`, `opt+shift`) with modes `default`/`latched`/`locked`; uses `action` keys (`levelSwitch`, `delete`, `emoji`, `languageMenu`, `hide`), `iconName`, `keyval` (`0xff0d` Enter), sizing via `width`, row alignment via `leftOffset`.
- **Dependencies:** Consumed by GNOME Shell OSK layout loader; depends on action names/icon IDs and X keyvals being recognized.
- **Integration role:** Locale-targeted baseline typing layout with long-press diacritics and symbol pages.
- **Risks:** Layout schema is strict; wrong key names/types can break rendering. Many shared blocks with other layouts imply copy-drift risk.
- **Study notes:** Very close to `us.json`; meaningful delta is locale/name and symbol/currency ordering choices (e.g., `£` prominence).

### [sources/desktop/gnome-shell/data/osk-layouts/url.json](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/data/osk-layouts/url.json)
- **Purpose:** Specialized OSK “URL keymap” for URL/text-entry contexts.
- **Important symbols/configuration:** Same 4-level scaffold, but bottom row is URL-oriented (`"www."`, `":"`, `"/"`, space); no `emoji` key on main row; uses `start` for row offset instead of `leftOffset`.
- **Dependencies:** Same GNOME OSK schema/actions/icons/keyvals; additionally relies on caller selecting this map by name/context (no `locale` field present).
- **Integration role:** Speeds URL typing without switching to symbol pages.
- **Risks:** `start` vs `leftOffset` inconsistency may be parser-sensitive; missing `locale` means selection must be explicit.
- **Study notes:** Mostly cloned from generic Latin layout; only a small bottom-row customization, so regression checks should focus there.

### [sources/desktop/gnome-shell/data/osk-layouts/us-extended.json](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/data/osk-layouts/us-extended.json)
- **Purpose:** Extended US English OSK (`locale: en`) with desktop-style control/navigation keys.
- **Important symbols/configuration:** Adds `Tab` (`0xff09`), modifiers (`Ctrl` `0xffe3`, `Alt` `0xffe9`), arrow keys (`0xff51`/`52`/`53`/`54`), caps-lock-style level switch icon, wider functional keys.
- **Dependencies:** Requires OSK engine support for `modifier` action semantics and navigation keyvals in addition to basic character insertion.
- **Integration role:** Better for terminal/editor workflows where navigation/modifier chords matter.
- **Risks:** Modifier state handling can be error-prone; extended variant duplicates most of base US map, increasing maintenance drift.
- **Study notes:** Compare against `us.json` to isolate functional deltas (not character coverage) when testing.

### [sources/desktop/gnome-shell/data/osk-layouts/us.json](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/data/osk-layouts/us.json)
- **Purpose:** Standard US English OSK (`locale: en`), simpler than extended variant.
- **Important symbols/configuration:** Same 4-level structure and common action set; no Tab/modifier/arrow keys; balanced mobile-style bottom row (`?123`, emoji, space, language, hide).
- **Dependencies:** Standard GNOME OSK JSON schema/actions/icons/keyvals.
- **Integration role:** Default lightweight US text-entry keyboard.
- **Risks:** High overlap with UK/ZA-style files invites silent divergence; punctuation long-press lists include repeated alternatives (easy to desync).
- **Study notes:** Treat as canonical “non-extended Latin” baseline for diffs.

### [sources/desktop/gnome-shell/data/osk-layouts/vn.json](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/data/osk-layouts/vn.json)
- **Purpose:** Vietnamese OSK (`locale: vi`) with rich tone/diacritic support.
- **Important symbols/configuration:** Extensive long-press variants for `a/e/i/o/u/y`, `ă/â/ê/ô/ơ/ư`, and `đ`; mirrored uppercase variants in `shift`; opt page includes `₫`.
- **Dependencies:** Same OSK schema/action handling; relies on Unicode rendering/input correctness for many precomposed Vietnamese characters.
- **Integration role:** Enables direct Vietnamese character entry without external IME-only workflow.
- **Risks:** Very long candidate lists may affect usability/order expectations; any normalization mismatch could produce wrong graphemes.
- **Study notes:** Validation should prioritize tone-mark completeness and case-pair parity between default/shift levels.

### [sources/desktop/gnome-shell/data/osk-layouts/za-extended.json](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/data/osk-layouts/za-extended.json)
- **Purpose:** Extended Afrikaans OSK (`locale: af`) with desktop control/navigation keys.
- **Important symbols/configuration:** Same extended control surface pattern as `us-extended` (Tab, Ctrl/Alt, arrows, caps-lock switch), plus Afrikaans/European diacritic long-press sets.
- **Dependencies:** GNOME OSK support for modifiers/navigation + Unicode character insertion.
- **Integration role:** Power-user Afrikaans layout for editing/navigation-heavy contexts.
- **Risks:** Same-locale overlap with `za.json` and identical display name (“Afrikaans”) may require strict ID-based selection to avoid ambiguity.
- **Study notes:** Functionally “za + extended controls”; useful candidate for template-based generation to reduce duplication.

### [sources/desktop/gnome-shell/data/osk-layouts/za.json](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/data/osk-layouts/za.json)
- **Purpose:** Standard Afrikaans OSK (`locale: af`) without extended control keys.
- **Important symbols/configuration:** 4-level base layout with Afrikaans-centric long-press accents; standard action row (`?123`, emoji, language, hide).
- **Dependencies:** Standard GNOME OSK JSON schema/actions/icons/keyvals.
- **Integration role:** Mobile-style/default Afrikaans keyboard profile.
- **Risks:** Shares locale/name with `za-extended`, so downstream selection logic must not rely on locale/name alone.
- **Study notes:** Character sets largely align with `za-extended`; primary difference is presence/absence of control-navigation key layer.

