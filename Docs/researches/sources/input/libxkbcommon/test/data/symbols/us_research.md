# Research: sources/input/libxkbcommon/test/data/symbols/us

Source group: `group-022789-dd9d29c76450`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/libxkbcommon/test/data/symbols/us`

### Purpose
Test-data style XKB symbols file defining a very large set of US-based keyboard layout variants (standard, intl, Dvorak family, Colemak/Workman/Norman/Carpalx, language-specific overlays, OLPC/Classmate hardware variants, and custom experimental layouts like `3l` and `drix`).

### Important symbols/configuration
- Core pattern is many `xkb_symbols "<variant>" { ... }` blocks, often starting from `include "us(...)"` and overriding selected keys.
- `basic` is foundational; notably contains unusual symbol arrays on `<AE06>`/`<AE07>` (`{ H,E,L,L,O }`, `{ Y,E,S,... }`), which look intentionally synthetic for parser/behavior testing.
- Repeated use of multi-level typing:
  - `key.type[group1]` / `key.type[Group1]` set to `FOUR_LEVEL`, `FOUR_LEVEL_ALPHABETIC`, `ONE_LEVEL`, `EIGHT_LEVEL_SEMIALPHABETIC`, etc.
  - Level-3/AltGr behavior mostly via `include "level3(ralt_switch)"` or `include "level3(switch)"`.
- Strong include-based composition:
  - `eurosign(5)`, `compose(rctrl)`, `group(olpc)`, `level5(modifier_mapping)`, and `sun_vndr/us(sun_type6)`.
- Complex special variants:
  - `3l` repurposes Tab/Caps and defines 8-level symbol/navigation/math mappings.
  - `classmate-*` remaps keypad keys to preserve AltGr access on hardware lacking a true AltGr key.
  - `olpc`/`olpcm` use many Unicode combining marks (`0x10003xx` series).
  - `drix` manually defines `RALT` behavior instead of relying on `level3(...)`.

### Dependencies
- Internal dependency graph across `us(<variant>)` includes.
- External symbol/include dependencies: `eurosign`, `level3`, `level5`, `compose`, `group`, and `sun_vndr/us`.
- Relies on XKB keysym namespace (named keysyms + explicit Unicode keysyms like `U1E9E`, `0x10020bd`).

### Integration role
- Serves as a comprehensive fixture corpus for libxkbcommon/XKB symbol parsing, include resolution, key type handling, and multi-level symbol behavior across many real-world and edge-case layouts.

### Risks
- Synthetic/nonstandard entries in `basic` can mislead if reused as production layout data.
- Very deep include layering increases debugging difficulty (effective symbol may come from inherited variants).
- Some advanced Unicode/combining mappings depend on downstream app/font/rendering support.
- Inconsistent style/legacy comments/typos indicate long-lived accretive maintenance risk.

### Study notes
- Read variants as: `base include -> selective overrides -> modifier include`.
- For behavior tracing, resolve includes in order and track `key.type` changes per variant.
- Prioritize these families when learning the file quickly:
  1. `basic`/`intl`/`alt-intl`/`altgr-intl`
  2. `dvorak*`, `colemak`, `workman*`, `norman`, `carpalx*`
  3. hardware-specific (`classmate*`, `olpc*`)
  4. experimental/custom (`3l*`, `drix`)

