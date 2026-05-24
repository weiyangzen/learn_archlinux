# Research: sources/input/xkeyboard-config/rules/meson.build

Source group: `group-022848-b72daa6dede2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/xkeyboard-config/rules/base.xml`

- **Purpose**
  - Canonical XKB registry data file (XML) defining:
    - `modelList`: physical keyboard models/vendors (`pc105`, `applealu_iso`, etc.).
    - `layoutList`: logical layouts by country/language (`us`, `de`, `ru`, etc.) with `variantList`.
    - `optionList`: behavioral toggles/groups (`grp:*`, `lv3:*`, `ctrl:*`, `caps:*`, etc.).
  - Serves as the source of truth for discoverable keyboard choices in tooling/UI and rule conversion.

- **Important symbols/configuration**
  - Root: `<xkbConfigRegistry version="1.1">`, validated against `xkb.dtd`.
  - Repeated schema primitives:
    - `configItem` with `name`, `description`, optional `shortDescription`, `vendor`, `countryList`, `languageList`, `hwList`.
    - `variantList` under each `layout`.
    - `group allowMultipleSelection="true|false"` under `optionList` to enforce mutually exclusive vs combinable options.
  - Option naming conventions are semantic namespaces:
    - Group switching: `grp:*`
    - Level selectors: `lv2:*`, `lv3:*`, `lv5:*`
    - Modifier/key remaps: `ctrl:*`, `caps:*`, `altwin:*`, `compose:*`
    - Compatibility/misc: `compat`, `currencysign`, `japan`, `korean`, `terminate`, etc.

- **Dependencies**
  - Structural dependency on `xkb.dtd`.
  - Build/runtime ecosystem dependency on converters/parsers (e.g., XML→`.lst` generation and XKB rules consumers).

- **Integration role**
  - Upstream metadata feed for generated rules artifacts (`base.xml`, `evdev.xml`, corresponding `.lst`).
  - Drives keyboard-selection UX and option labels while mapping stable IDs (`name`) to actual XKB behavior defined elsewhere in rules/symbols.

- **Risks**
  - High regression surface: renaming/removing `name` tokens can break existing user/system configs.
  - Data consistency risks: malformed ISO codes, duplicate IDs, mismatched `shortDescription`/language metadata.
  - Semantic drift: descriptive text can diverge from real symbol mappings if rules/symbol files change independently.

- **Study notes**
  - Treat `name` fields as API-stable identifiers.
  - When auditing changes, verify both machine-facing IDs and human-facing descriptions.
  - Pay attention to `allowMultipleSelection`; it encodes option-composition semantics used by frontends and config tools.

---

## `sources/input/xkeyboard-config/rules/meson.build`

- **Purpose**
  - Build/install orchestration for XKB `rules/` artifacts: raw files, generated rules, copied XML registries, generated `.lst`, and optional compatibility symlinks.

- **Important symbols/configuration**
  - Installs static files: `README`, `xkb.dtd`, `xfree98`.
  - Enforces Python minimum:
    - `MINIMUM_PYTHON_VERSION = '3.11'`
    - hard error if installed `python3` is older.
  - Generator pipeline for each `ruleset` in `['base', 'evdev']`:
    1. `rules.generator` (`python3 -m rules.generator rules ...`) -> rules file (`base`/`evdev`), optional `--compat` via `compat-rules`.
    2. Copies XML registries (`base.xml`, `base.extras.xml`) to `base|evdev(.extras).xml`.
    3. Runs `xml2lst.pl` on generated XML to create `base.lst` / `evdev.lst`.
  - Optional `xorg*` symlinks controlled by `xorg-rules-symlinks`; uses `install_symlink` on Meson `>=0.61`, shell fallback otherwise.
  - Copies `xkb.dtd` into build dir for manpage generation expectations.

- **Dependencies**
  - Tools: Meson, Python 3.11+, Perl script `xml2lst.pl`.
  - Python module path relies on `env: { 'PYTHONPATH': meson.project_source_root() }` for `rules.generator`.
  - Inputs: `rules.in`, `base.xml`, `base.extras.xml`, `xkb.dtd`.

- **Integration role**
  - Connects source registry/rules templates to distributable runtime files under `dir_xkb_rules`.
  - Ensures both canonical and legacy compatibility naming (`base`, `evdev`, optional `xorg` aliases).

- **Risks**
  - Build fragility if Python version/toolchain mismatch or `xml2lst.pl` missing.
  - Cross-version Meson behavior split for symlink installation can hide packaging issues.
  - `base.xml` copy-for-evdev approach means `evdev.xml` metadata is intentionally mirrored; divergence requires explicit design changes.

- **Study notes**
  - The generation flow is intentionally deterministic and mostly copy-based for XML.
  - If debugging missing runtime options/layouts, inspect:
    1. `base.xml` content,
    2. generated `*.lst`,
    3. install destination `dir_xkb_rules`,
    4. `compat-rules` / `xorg-rules-symlinks` option state.

