# Research: sources/input/libxkbcommon/test/data/keymaps/stringcomp-v2-explicit-drop-unused.xkb

Source group: `group-022777-41712ab760de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/libxkbcommon/test/data/keymaps/stringcomp-v1.xkb`

- **Purpose:** Full, high-complexity XKB keymap fixture used to exercise parser/merger behavior across `xkb_keycodes`, `xkb_types`, `xkb_compatibility`, and `xkb_symbols` with 4 groups (US/RU/CA/Neo2), many key types, and nontrivial actions.
- **Important symbols/config:** Dense keycode table (`8..255`), aliases (`<ALGR>`, `<MENU>`, Latin aliases), virtual modifiers (`LevelThree`, `LevelFive`, `AltGr`, etc.), broad type set (`EIGHT_LEVEL*`, `FOUR_LEVEL*`, `CTRL+ALT`, keypad types), and large interpret table for locks/latches, group switching, mouse keys, VT switching, and private actions. Includes unusual symbol payloads like `{ H, E, L, L, O }` and `{ Y, E, S, ... }` to stress string handling.
- **Dependencies:** XKB grammar/semantics (types, compat actions, modifier maps), keysym namespace (`XF86*`, Greek/Cyrillic/dead keys), and libxkbcommon test harness that loads textual keymaps from `test/data/keymaps`.
- **Integration role:** Baseline “rich source” fixture likely compared against normalized/compiled output to validate that semantic behavior survives compilation/serialization.
- **Risks:** Very large fixture is brittle; tiny edits can silently alter action semantics (e.g., `ISO_Level5_Lock` mapping, `LockMods(modifiers=NumLock)` edge). Duplicate/overlapping `interpret` entries may depend on rule precedence and are easy to misread.
- **Study notes:** Track per-section flow: keycodes -> types -> compat -> symbols -> modifier_map. For debugging, focus on keys that bind both symbols and actions (`<TAB>`, keypad cluster, `<RALT>`, `<CAPS>`, `<MDSW>`).

## FILE: `sources/input/libxkbcommon/test/data/keymaps/stringcomp-v2-explicit-drop-unused.xkb`

- **Purpose:** Canonicalized/expanded variant of the same logical map, with explicit defaults and per-level `actions[]`; appears tailored to verify “explicit output with unused rules dropped.”
- **Important symbols/config:** Same core keycode space and 4-group symbol content, but with explicit action parameter defaults (`SetMods.*`, `LockMods.*`, etc.), explicit `repeat`, `virtualMods`, explicit per-level types/symbols/actions, and slimmed compat (`VoidSymbol` + indicators) instead of the huge interpret set.
- **Dependencies:** Same XKB engine pieces as v1, plus serializer/normalizer behavior that materializes implicit defaults and prunes unused compat/type entries.
- **Integration role:** Expected-output fixture for regression tests around stringcomp v2 behavior: explicitization + dead-rule elimination while preserving effective key behavior.
- **Risks:** Output is mechanically verbose; easy to introduce drift between symbol and action arrays. Pruning logic can regress silently if a “seemingly unused” rule is actually referenced via symbol/action indirection.
- **Study notes:** Best compared side-by-side with v1 for semantic equivalence checkpoints: `virtual_modifiers`, indicator definitions, modifier maps, and action-bearing keys (keypad mouse emulation, VT switching, level3/level5 modifiers).

