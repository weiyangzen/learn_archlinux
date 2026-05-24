# Research: sources/input/xkeyboard-config/rules/compat/variantsMapping-vendors.lst

Source group: `group-022850-130ffd46abfd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/xkeyboard-config/rules/compat/layoutsMapping.lst`

- **Purpose**: Legacy layout alias map (`2-column` format) from old layout names to canonical `layout(variant)` targets, e.g. `dev -> in(deva)`, `us_intl -> us(alt-intl)`.
- **Important symbols/config**:
  - Source token is an alias layout name.
  - Destination token is parsed as `layout(variant)` by the compat parser.
  - Contains scheduled removals marked inline (`mao ... // Delete in 2028.`).
- **Dependencies**:
  - Loaded by rules generator when compat mode is enabled in [`rules/generator/__init__.py`](/home/sansha/Github/learn_archlinux/sources/input/xkeyboard-config/rules/generator/__init__.py).
  - Parsed by [`rules/generator/compatibility.py`](/home/sansha/Github/learn_archlinux/sources/input/xkeyboard-config/rules/generator/compatibility.py) (`CompatSymbolsMapping.parse`, 2-field branch).
- **Integration role**:
  - Feeds compat alias expansion for generated rules files (`base`/`evdev`) during Meson build.
  - Also referenced in CI keymap tests via `--layout-compat-config` to validate old names still resolve.
- **Risks**:
  - Alias drift if canonical targets rename/remove variants.
  - 2028 deprecation entries can silently break downstream configs when removed.
  - Parser is whitespace/comment tolerant but strict on token count; malformed lines hard-fail generation.
- **Study notes**:
  - In rules generation, compat entries are filtered depending on source symbol-file existence logic in `CompatMappings.load(...)`; this affects whether an alias is emitted as a rule vs handled elsewhere.

## `sources/input/xkeyboard-config/rules/compat/variantsMapping-vendors.lst`

- **Purpose**: Vendor/model-specific variant compatibility mapping (Apple aluminum keyboard family and Sun keyboard family).
- **Important symbols/config**:
  - `4-column` vendor format: `model symbols_prefix source_layout(variant) destination_layout(variant)`.
  - Uses rule macros/placeholders: `$applealu`, `$sun`, `$mac_*_variants`, `$macvendorlayouts`, `$sun_custom($sun_var)`, `%l[%i]%(v[%i])`.
  - Pattern maps vendor model + layout variant into `macintosh_vndr/*` or `sun_vndr/*` symbol includes.
- **Dependencies**:
  - Macro sets are defined in [`rules/rules.in`](/home/sansha/Github/learn_archlinux/sources/input/xkeyboard-config/rules/rules.in) (e.g. `$applealu`, `$macvendorlayouts`, `$sun_custom`, `$sun_var`).
  - File is always loaded as `vendors_path` by compat loader in [`rules/generator/__init__.py`](/home/sansha/Github/learn_archlinux/sources/input/xkeyboard-config/rules/generator/__init__.py).
- **Integration role**:
  - Extends compat variant mappings with vendor-specific routing so generated rules choose correct vendor symbol namespace for Apple/Sun hardware models.
  - Complements generic compat mappings; this file handles model-conditioned cases generic map cannot express.
- **Risks**:
  - Heavy macro indirection: macro changes in `rules.in` can invalidate these mappings without touching this file.
  - Wildcard-style entries (`*`, placeholder expansions) can broaden match scope unexpectedly if macro contents expand.
  - Vendor namespace coupling (`macintosh_vndr/`, `sun_vndr/`) creates fragility if symbol file layout changes.
- **Study notes**:
  - Unlike non-vendor maps, these lines are parsed with `is_vendor_symbols=True` and strict `len(parts)==4`.

## `sources/input/xkeyboard-config/rules/compat/variantsMapping.lst`

- **Purpose**: Legacy/alias variant map (`4-column` format) from `(source layout, source variant)` to `(destination layout, destination variant)`.
- **Important symbols/config**:
  - Typical normalization examples:
    - `fi basic -> fi classic`
    - `ru os -> ru os_legacy`
    - `ro us -> ro std`, `ro comma -> ro basic`
  - Includes staged removals for 2028 (`ara uga`, `ir ave`, `in eeyek`, `in olck`, `de lld`, `mao basic`, `gr extended`, etc.).
- **Dependencies**:
  - Parsed by compat loader in [`rules/generator/compatibility.py`](/home/sansha/Github/learn_archlinux/sources/input/xkeyboard-config/rules/generator/compatibility.py) (`4-field` branch).
  - Consumed in two build paths:
    - Rules generation (`--compat`) in [`rules/generator/__init__.py`](/home/sansha/Github/learn_archlinux/sources/input/xkeyboard-config/rules/generator/__init__.py).
    - Compat symbol section generation into `symbols/*` files when `compat-rules` is on (Meson custom target in [`symbols/meson.build`](/home/sansha/Github/learn_archlinux/sources/input/xkeyboard-config/symbols/meson.build)).
- **Integration role**:
  - Primary bridge for backward compatibility of variant names across layout families.
  - Supports both runtime rule aliasing and generated `xkb_symbols` compat sections, depending on source symbol file presence and generator mode.
- **Risks**:
  - Ambiguous legacy names (`basic`, regional aliases) may hide semantic differences and regress expectations.
  - Pending deletions in 2028 are compatibility breakpoints that need coordinated release messaging.
  - If destination variant is removed/renamed upstream, generation/test will fail or map to non-existent symbols.
- **Study notes**:
  - CI explicitly feeds this file into keymap tests, so stale or invalid entries should be caught in automated keymap compilation paths.

