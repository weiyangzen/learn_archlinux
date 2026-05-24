# Research: sources/input/xkeyboard-config/docs/README.enhancing

Source group: `group-022805-0b1c209e7a2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/xkeyboard-config/docs/HOWTO.testing`

- **Purpose**: Quick operator guide to test local `xkeyboard-config` rules/layouts without altering installed system XKB files.
- **Important symbols/configuration**:
  - `setxkbmap -print` to capture current `model`/`layout`.
  - `setxkbmap -I$PWD -rules base ...` to force local rules tree.
  - Recovery path: `setxkbmap -rules xfree86 -model <old> -layout <old>`.
- **Dependencies**:
  - `setxkbmap`, shell tools (`gzip`, `tar`), unpacked xkeyboard-config source tree.
  - Assumes XFree86 4.3+ behavior.
- **Integration role**: Developer/test workflow doc for validating rule changes before touching `/usr/share/X11/xkb`.
- **Risks**:
  - Uses historical reset rule (`xfree86`), which may not match modern defaults (`evdev` on Linux).
  - Bad test state may require logout/login.
- **Study notes**:
  - This file is operationally tied to `rules/base` inspection.
  - Good reference for reproducing keyboard-map regressions locally.

---

## `sources/input/xkeyboard-config/docs/README.config`

- **Purpose**: User-facing guide for configuring XKB through rules/model/layout/variant/options in Xorg.
- **Important symbols/configuration**:
  - Core options: `XkbRules`, `XkbModel`, `XkbLayout`, `XkbVariant`, `XkbOptions`.
  - Config location pattern: `/etc/X11/xorg.conf.d/*.conf` (`InputClass`, `MatchIsKeyboard`).
  - Runtime equivalent via `setxkbmap`.
  - Multi-layout examples (`us,cz,de`) and variant slot syntax (`",bksl,"`).
- **Dependencies**:
  - Xorg server (doc targets 1.8+), xkeyboard-config rules files (`rules/*.lst`), `setxkbmap`.
- **Integration role**: Canonical bridge between static Xorg config and runtime CLI selection semantics.
- **Risks**:
  - Mixed legacy naming/casing (`XKbOptions` vs `XkbOptions`) can confuse readers.
  - Contains a likely typo: `setxkmap` (missing `b`) in one example.
  - Mentions older ecosystems (XFree86-era terms) that may be misapplied.
- **Study notes**:
  - Prioritizes rules-based composition over obsolete keymap-direct method.
  - Useful baseline for mapping GUI keyboard settings to raw XKB parameters.

---

## `sources/input/xkeyboard-config/docs/README.enhancing`

- **Purpose**: Developer-focused manual for adding/enhancing XKB layouts, symbols, types, and rule wiring.
- **Important symbols/configuration**:
  - Five XKB components: `keycodes`, `types`, `compat`, `symbols`, `geometry`.
  - Group/level model (up to 4 groups, per-key variable levels).
  - Sample symbol stanza patterns (`include`, `key <...>`, `modifier_map`).
  - Extensive key type taxonomy (`TWO_LEVEL`, `FOUR_LEVEL_ALPHABETIC`, keypad types, etc.).
  - Rules syntax primitives: pattern lines (`!`), wildcards (`*`), substitutions (`%m`, `%l`, `%(v[1])`, `:2`).
- **Dependencies**:
  - `xkbcomp`, XKB protocol semantics, rules files under `/usr/share/X11/xkb/rules`, symbols/types trees.
- **Integration role**: Main implementation playbook for contributors extending xkeyboard-config data model.
- **Risks**:
  - Explicitly historical (2002, XFree86 4.3+); some naming and best practices are legacy.
  - Complex modifier/type behavior can cause subtle regressions if misunderstood.
  - Advises “don’t alter existing key types”; violating this can create global side effects.
- **Study notes**:
  - Most valuable sections for real changes: 3.1 (groups/levels), 4.2 (types), 4.3 (rules expansion logic).
  - Treat as conceptual reference; verify exact current conventions in active rules/XML files before edits.

---

## `sources/input/xkeyboard-config/docs/README.symbols`

- **Purpose**: Naming and structural conventions for files in `symbols/` and their metadata alignment.
- **Important symbols/configuration**:
  - Filename policy by category:
    - Country: ISO-3166 alpha-2.
    - Language: ISO-639 alpha-3.
    - Script: ISO-15924 alpha-4.
    - Other: 5–8 chars.
  - `base.xml.in` descriptions should match symbols group names.
  - Group naming conventions (country full short form; language name; same group across variants).
- **Dependencies**:
  - ISO code registries, XKB rules references, `base.xml.in`.
- **Integration role**: Governance doc ensuring symbol file names and UI-facing descriptions stay consistent.
- **Risks**:
  - External links are old; code standards evolve.
  - Inconsistent group names across variants will break tooling/UX expectations.
- **Study notes**:
  - This is a policy/spec file, not implementation logic.
  - Critical when introducing new layout files or renaming existing ones.

---

## `sources/input/xkeyboard-config/docs/iso15924.csv`

- **Purpose**: Local tabulation of ISO-15924 script codes for script-based keyboard layout naming/validation.
- **Important symbols/configuration**:
  - Header fields: `Code`, numeric ID (`N°`), English/French names, Unicode property alias, date.
  - Includes standard script codes plus reserved/private ranges.
- **Dependencies**:
  - Consumed by documentation/processes that map script identifiers to layout naming.
- **Integration role**: Reference dataset backing `README.symbols` script filename convention.
- **Risks**:
  - Snapshot appears dated and may diverge from current ISO/Unicode assignments.
  - File repeats header row at end (data-cleanliness issue for strict parsers).
- **Study notes**:
  - Validate parser tolerance for trailing duplicate header before automated ingestion.
  - Prefer authoritative upstream for fresh code additions.

---

## `sources/input/xkeyboard-config/docs/iso3166-3.csv`

- **Purpose**: ISO-3166 alpha-3 country code list with English names.
- **Important symbols/configuration**:
  - Two-column, whitespace-separated style (`AAA <tab/space> Country Name`), no formal CSV header.
- **Dependencies**:
  - Supports country-name/code cross-reference in docs/tooling contexts.
- **Integration role**: Supplemental code table (alpha-3) alongside alpha-2 list.
- **Risks**:
  - Not strict CSV; parser assumptions may fail.
  - Contains historical country naming/status values.
- **Study notes**:
  - Distinct from naming rule in `README.symbols` (which requires ISO-3166 alpha-2 for country layouts).
  - Treat as auxiliary mapping, not primary naming source.

---

## `sources/input/xkeyboard-config/docs/iso3166.csv`

- **Purpose**: ISO-3166 alpha-2 country code table used for country-layout filename guidance.
- **Important symbols/configuration**:
  - Format: `CC,COUNTRY_NAME` (uppercase names, quotes where needed).
- **Dependencies**:
  - Referenced conceptually by `README.symbols` for filename validation.
- **Integration role**: Primary country-code reference for `symbols/<country-code>` naming.
- **Risks**:
  - Contains obsolete entries (e.g., `AN`, `CS`) and legacy country naming.
  - Could conflict with modern ISO updates if used as authoritative live source.
- **Study notes**:
  - Useful for historical compatibility in existing layouts.
  - For new additions, cross-check against current ISO-3166 registry.

---

## `sources/input/xkeyboard-config/docs/iso639.csv`

- **Purpose**: ISO-639 language code table (with English/French names and 3-letter/2-letter codes).
- **Important symbols/configuration**:
  - Rows include multilingual names plus `alpha-3` and optional `alpha-2`.
  - Includes many synonym/alias rows (same codes repeated under alternate names).
- **Dependencies**:
  - Supports language-layout naming policy in `README.symbols` (alpha-3).
- **Integration role**: Language-code lookup dataset for documentation and possible validation tooling.
- **Risks**:
  - Uses legacy bibliographic/terminologic dual forms (`alb/sqi`, `ger/deu`, etc.).
  - Duplicate/synonym rows can create ambiguity in naïve indexing.
  - Encoding/diacritics may affect tooling if locale handling is weak.
- **Study notes**:
  - Normalize by code, not display name.
  - For automated checks, define precedence between legacy and modern code aliases.

