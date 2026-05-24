# Research: sources/desktop/gnome-shell/data/osk-layouts/de-extended.json

Source group: `group-010213-592ade9a445b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/data/osk-layouts/am.json`
- **Purpose:** Armenian on-screen keyboard layout (`locale: hy`, `name: Armenian`) for GNOME Shell OSK.
- **Important symbols/config:** Four levels: `default`, `shift` (latched), `opt`, `opt+shift` (locked). Includes Armenian letters, punctuation (`։`, `՝`, `՞`, `՜`), and long-press variants (for example `ե/և`, `Ե/ԵՒ`).
- **Dependencies:** GNOME OSK layout schema fields (`levels`, `rows`, `strings`, `action`, `keyval`, `iconName`, sizing keys).
- **Integration role:** Supplies locale-specific key map and actions (`delete`, `enter`, `levelSwitch`, `emoji`, `languageMenu`, `hide`) consumed by shell keyboard renderer.
- **Risks:** Correctness of Armenian variant forms and punctuation lists is hard to verify from file alone; any typo directly affects typing UX.
- **Study notes:** Good reference for non-Latin script + locale punctuation integration within shared OSK schema.

## `sources/desktop/gnome-shell/data/osk-layouts/ara.json`
- **Purpose:** Arabic OSK layout (`locale: ar`) with Arabic letters, Arabic-Indic digits, and Arabic punctuation.
- **Important symbols/config:** Levels `default`, `opt`, `opt+shift`; heavy long-press alternates (`ا` variants, `ك/گ/ک`, ligatures like `لا`); Arabic punctuation (`،`, `؟`, `؛`) and combining marks in symbol layers.
- **Dependencies:** Same GNOME OSK schema plus icon assets and keyvals (`enter`/`delete`).
- **Integration role:** Provides RTL script entry and region-flexible Arabic character variants via popovers.
- **Risks:** Mixed punctuation/Latin symbols and bracket ordering can be fragile in RTL contexts; duplicate `ء` appears in multiple keys (likely intentional but easy to regress).
- **Study notes:** Strong example of script-specific enrichment beyond base alphabet.

## `sources/desktop/gnome-shell/data/osk-layouts/at-extended.json`
- **Purpose:** Extended Austrian German layout (`locale: de-AT`) with desktop-like control/navigation keys.
- **Important symbols/config:** Adds `Tab`, `Ctrl`, `Alt`, arrow keys (`go-*` icons with keyvals), caps-lock style switch (`osk-caps-lock-symbolic`), plus standard `opt` and `opt+shift`.
- **Dependencies:** Standard schema plus keyvals for modifiers/navigation.
- **Integration role:** “Full-feature” OSK profile for users needing more than text entry.
- **Risks:** More non-character keys increases chance of action/keyval mapping mistakes and inconsistent behavior across shells/apps.
- **Study notes:** Compare directly with `at.json` to understand “extended vs compact” pattern.

## `sources/desktop/gnome-shell/data/osk-layouts/at.json`
- **Purpose:** Compact Austrian German (`locale: de-AT`) text-focused layout.
- **Important symbols/config:** `default/shift/opt/opt+shift`; no `Tab/Ctrl/Alt/arrows`; QWERTZ letter arrangement and accented long-press sets.
- **Dependencies:** Core OSK schema and standard action keys.
- **Integration role:** Baseline Austrian profile for touch typing without desktop-navigation extras.
- **Risks:** Divergence risk versus `at-extended.json` (symbol sets and punctuation should stay aligned unless intentional).
- **Study notes:** Minimal regional delta mostly in locale/name and Latin variants.

## `sources/desktop/gnome-shell/data/osk-layouts/be.json`
- **Purpose:** Dutch (Belgium) layout (`locale: nl-BE`) with AZERTY-style ordering.
- **Important symbols/config:** Starts with `a z e r t y`; includes accented Latin alternates and digraph `ĳ` variants; standard symbol layers.
- **Dependencies:** Shared OSK JSON schema and icon/action names.
- **Integration role:** Regional Latin layout variant supporting Belgian Dutch typing conventions.
- **Risks:** Filename `be.json` can be confused with Belarusian locale code `be` used in `by.json`; mapping logic must rely on `locale`, not filename.
- **Study notes:** Useful case for filename/locale mismatch handling.

## `sources/desktop/gnome-shell/data/osk-layouts/bg.json`
- **Purpose:** Bulgarian Cyrillic layout (`locale: bg`).
- **Important symbols/config:** Cyrillic letters in `default/shift`; includes `ѝ/Ѝ`; shared `opt`/`opt+shift` symbol blocks.
- **Dependencies:** Same OSK schema and symbolic icons.
- **Integration role:** Bulgarian script input with standard GNOME layer-switch behavior.
- **Risks:** Shift-row geometry differs from default (fewer punctuation keys shown), so UX consistency depends on intended design.
- **Study notes:** Good example of Cyrillic mapping with mostly shared symbol layers.

## `sources/desktop/gnome-shell/data/osk-layouts/by.json`
- **Purpose:** Belarusian layout (name “Belarusian”, `locale: be`) using Cyrillic with Belarusian letters (`ў`, `і`).
- **Important symbols/config:** Four levels with Cyrillic default/shift and common symbol layers; `ь` long-press includes `ъ`.
- **Dependencies:** Standard OSK schema.
- **Integration role:** Locale-specific Cyrillic support where locale code differs from filename (`by.json` vs `locale: be`).
- **Risks:** Locale/file naming mismatch can cause incorrect lookup if code assumes filename == locale.
- **Study notes:** Important fixture for testing locale resolution robustness.

## `sources/desktop/gnome-shell/data/osk-layouts/ca.json`
- **Purpose:** French Canada layout (`locale: fr-CA`) with accented Latin coverage.
- **Important symbols/config:** Standard 4-layer template; notable `%` entries embedded in several long-press lists on vowels.
- **Dependencies:** Shared schema/actions/icons.
- **Integration role:** Regional Francophone keyboard with extended accented options.
- **Risks:** `%` appearing in alphabetic popovers may be intentional shortcut or data anomaly; worth validation against upstream expectations.
- **Study notes:** Flag for manual QA of long-press candidate curation.

## `sources/desktop/gnome-shell/data/osk-layouts/ch+fr.json`
- **Purpose:** Swiss French layout (`locale: fr-CH`).
- **Important symbols/config:** QWERTZ-style Latin layout; standard `default/shift/opt/opt+shift`; accented variants similar to Germanic Swiss files.
- **Dependencies:** Common GNOME OSK schema.
- **Integration role:** Francophone Swiss locale mapping, likely paired with other Swiss variants.
- **Risks:** Very high structural similarity to `ch.json` can lead to accidental drift or redundant maintenance.
- **Study notes:** Candidate for template-driven generation to reduce duplication.

## `sources/desktop/gnome-shell/data/osk-layouts/ch.json`
- **Purpose:** Swiss German layout (`locale: de-CH`).
- **Important symbols/config:** Nearly identical structure/content to `ch+fr.json` except locale/name metadata.
- **Dependencies:** Same schema and icon/action conventions.
- **Integration role:** German-speaking Swiss locale target.
- **Risks:** Duplicate-heavy file set raises copy/paste regression risk when updating one variant.
- **Study notes:** Compare with `ch+fr.json` to identify what is truly locale-specific vs shared.

## `sources/desktop/gnome-shell/data/osk-layouts/cz.json`
- **Purpose:** Czech layout (`locale: cs`) with diacritics central to Czech orthography.
- **Important symbols/config:** Long-press includes `ě ř ť ž ů č ň ď ý` etc. across letters; standard symbol layers.
- **Dependencies:** Same OSK schema.
- **Integration role:** Czech language typing support with rich diacritic access on base Latin keys.
- **Risks:** Diacritic completeness/order in popovers is UX-critical and easy to break with manual edits.
- **Study notes:** Good reference for Slavic Latin-script locale modeling.

## `sources/desktop/gnome-shell/data/osk-layouts/de-extended.json`
- **Purpose:** Extended German layout (`locale: de`) with desktop control/navigation additions.
- **Important symbols/config:** Adds `Tab`, `Ctrl`, `Alt`, arrows, caps-lock switch key; wider delete/enter keys; otherwise parallels `de.json` content.
- **Dependencies:** OSK schema plus modifier/navigation keyvals.
- **Integration role:** Advanced German profile for mixed text/navigation workflows.
- **Risks:** Keeping parity with `de.json` letter/symbol sets requires disciplined sync.
- **Study notes:** Mirrors `at-extended.json` pattern almost exactly.

## `sources/desktop/gnome-shell/data/osk-layouts/de.json`
- **Purpose:** Standard German layout (`locale: de`) in compact touch form.
- **Important symbols/config:** QWERTZ mapping, umlaut/ß alternates, shared `opt` and `opt+shift` symbol matrices.
- **Dependencies:** Core OSK schema/action set.
- **Integration role:** Default German keyboard experience without extended control keys.
- **Risks:** Appears highly similar to other Central European layouts; mistaken cross-file edits are likely in bulk refactors.
- **Study notes:** Baseline file for comparing compact vs extended German variants.

## `sources/desktop/gnome-shell/data/osk-layouts/digits.json`
- **Purpose:** Numeric keypad-only OSK (“Digits”), likely for PIN/number entry contexts.
- **Important symbols/config:** Single `default` level; 4x4 keypad-like arrangement; `enter` key with `height: 2`; `hide` key; no locale field.
- **Dependencies:** Minimal schema subset (`strings`, `action`, `keyval`, `iconName`, `width/height`).
- **Integration role:** Specialized fallback or context-specific keyboard independent of language locale.
- **Risks:** Absence of `locale` means selection must be context-driven by keyboard type, not locale matching.
- **Study notes:** Useful minimal example of OSK schema without multi-layer complexity.

## `sources/desktop/gnome-shell/data/osk-layouts/dk.json`
- **Purpose:** Danish layout (`locale: da`) with Nordic letters.
- **Important symbols/config:** Includes `å`, `æ`, `ø` on base rows and uppercase counterparts in `shift`; standard symbol layers.
- **Dependencies:** Shared GNOME OSK schema.
- **Integration role:** Nordic locale keyboard with Danish-specific alphabet support.
- **Risks:** Multi-assignment of similar Nordic variants (`æ/ä`, `ø/ö`) may confuse users if ordering is not culturally expected.
- **Study notes:** Good example of locale-specific extra alphabetic keys in-row (not only long-press).

