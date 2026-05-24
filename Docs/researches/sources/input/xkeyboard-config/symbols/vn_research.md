# Research: sources/input/xkeyboard-config/symbols/vn

Source group: `group-022860-308b38876c85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/xkeyboard-config/symbols/us`

**Purpose**
- Primary US XKB symbol catalog; defines the default `us(basic)` layout and a very large set of US-derived variants (intl, Dvorak family, Colemak family, Workman/Norman/Carpalx, Mac variants, OLPC hardware variants, language overlays, symbolic/scientific layouts, and experimental layouts like `3l`/`drix`).

**Important symbols/configuration**
- Baseline: `xkb_symbols "basic"` with standard ANSI US key mappings.
- Heavy reuse via `include` chains (e.g., `us(basic)`, `us(intl)`, `us(dvorak)`, `us(colemak_base)`), then per-key overrides.
- Frequent Level3/AltGr handling via `include "level3(ralt_switch)"`; some variants intentionally avoid hardcoding it.
- Multiple key type changes (`FOUR_LEVEL`, `EIGHT_LEVEL_SEMIALPHABETIC`, `ONE_LEVEL`, etc.) and modifier remaps (`CAPS` to `BackSpace`, `Escape`, or `Control_L`).
- Uses many Unicode keysyms (`Uxxxx`, `0x100xxxx`) and dead-key strategies (classic dead keys vs Unicode combining variants).
- Hardware/special variants: OLPC (`olpc`, `olpc2`, `olpcm`), Chromebook (`3l-cros`), Sun include (`sun_vndr/us(sun_type6)`).

**Dependencies**
- Internal symbol includes: `level3`, `eurosign`, `group`, `compose`, `latin`, `fr`, `sun_vndr/us`, and many `us(...)` subvariants.
- Relies on XKB keysym/type definitions and availability of referenced keycodes (`<LSGT>`, `<I219>`, `<AA02>`, etc.) on target geometry.

**Integration role**
- Central upstream source for many `layout=us,variant=...` selections in Xorg/Wayland stacks.
- Acts as a reusable base for other locale files and for user-selected ergonomic/internationalized typing behaviors.

**Risks**
- High override complexity from deep include chains; order-sensitive behavior can be non-obvious.
- Variant portability issues across ANSI/ISO/ortholinear/hardware-specific boards.
- Potential conflicts from custom modifier remaps (especially `CAPS`, `TAB`, `RALT`, `RWIN`, compose usage).
- Unicode-combining variants may behave inconsistently across apps/fonts/input method paths.

**Study notes**
- Trace a variant by flattening includes (`xkbcomp -xkb`) to verify final key levels/types.
- Cross-check with rules metadata (`rules/*`) to see which variants are exposed and named.
- Validate hardware-specific keycodes before deploying niche variants.

---

## FILE: `sources/input/xkeyboard-config/symbols/uz`

**Purpose**
- Defines Uzbek keyboard layouts: official Cyrillic default and an experimental Latin variant.

**Important symbols/configuration**
- `xkb_symbols "cyrillic"` is `default`; maps Uzbek Cyrillic letters including specific Uzbek letters (`Cyrillic_ghe_bar`, `Cyrillic_ha_descender`, `Cyrillic_ka_descender`, `Byelorussian_shortu`).
- Sets `key.type[group1]="ALPHABETIC"` for letter rows.
- Punctuation differs from US on number row and punctuation keys (`<AB10>` period/comma swap, `<LSGT>` slash/bar).
- `xkb_symbols "latin"` includes `us` and mainly customizes `<AC11>` to `U02BB` (modifier letter turned comma / apostrophe-like character).

**Dependencies**
- `latin` depends on `include "us"` baseline.
- No explicit `level3` include in this file; behavior mostly two-level except inherited behavior from included layouts.

**Integration role**
- Provides `layout=uz` options for Cyrillic-native typing and a Latin option for users needing Uzbek Latin orthography.

**Risks**
- Latin variant marked experimental; may not match all user expectations/standards.
- Limited customization in `latin` could leave gaps for full Uzbek Latin punctuation/diacritics workflows.

**Study notes**
- Verify how rules expose default variant and labels (`Uzbek`, `Uzbek (Latin)`).
- Confirm `U02BB` rendering/input consistency across apps.

---

## FILE: `sources/input/xkeyboard-config/symbols/vn`

**Purpose**
- Vietnamese layouts with multiple base-keyboard adaptations: legacy/basic Vietnamese, US-based, FR-based, plus extras (`aderty`, `qderty`).

**Important symbols/configuration**
- `basic` includes `us` and remaps core vowels/consonants (`abreve`, `acircumflex`, `ecircumflex`, `ocircumflex`, `uhorn`, `ohorn`, `dstroke`, `DongSign`), plus tone marks using combining codepoints (`0x1000300`, `0x1000309`, etc.) and dead keys on higher levels.
- `us` variant: US physical logic with Vietnamese letters on AltGr levels; includes `eurosign(5)` and `level3(ralt_switch)`.
- `fr`/`aderty` variants include `fr(basic)` and reposition Vietnamese-specific letters for AZERTY-style workflows.
- `qderty` includes `us(basic)` and repositions Vietnamese letters around a QWERTY-like arrangement with `Đ` on `<AD02>`.

**Dependencies**
- Depends on `us`/`us(basic)`/`fr(basic)`, `level3(ralt_switch)`, and optionally `eurosign(5)`.

**Integration role**
- Gives users multiple muscle-memory-compatible Vietnamese input strategies without requiring an IME-only approach.

**Risks**
- Mixing combining marks and dead keys can produce inconsistent UX across applications.
- Variant choice is highly ergonomic-dependent; wrong base (US vs FR) causes severe usability mismatch.
- Some symbols are on level3 only; users without proper AltGr mapping will miss core characters.

**Study notes**
- Test tone-mark composition paths in common editors/terminals.
- Compare output normalization behavior (precomposed vs combining) for search/sort/interchange.

---

## FILE: `sources/input/xkeyboard-config/symbols/za`

**Purpose**
- South African English layout variant with extended diacritics and additional Latin letters on higher levels.

**Important symbols/configuration**
- `xkb_symbols "basic"` includes `latin` baseline, then adds level3 dead keys and accented letters.
- Currency and symbols customized on number row (`yen`, `sterling`, `EuroSign`, `dead_circumflex`).
- Letter rows add many diacritic/extended forms (`adiaeresis`, `ediaeresis`, `ocircumflex`, `U1e7x/U1e1x/U1e3x/U1e4x` series).
- Quote/punctuation keys used for dead-key entry (`dead_diaeresis`, `dead_acute`, `dead_abovedot`).
- Enables AltGr access via `include "level3(ralt_switch)"`.

**Dependencies**
- Requires `latin` symbol map and `level3` option definitions.

**Integration role**
- Regionalized `za` layout for multilingual South African text entry while preserving familiar US-like base positions.

**Risks**
- Dependence on level3 means user configuration must preserve right-Alt behavior.
- Some extended Unicode letters may have limited font/rendering support in minimal environments.

**Study notes**
- Confirm expected output for dead-key sequences in target desktop stack.
- Check if all added U+1E.. characters are covered by deployed fonts.

