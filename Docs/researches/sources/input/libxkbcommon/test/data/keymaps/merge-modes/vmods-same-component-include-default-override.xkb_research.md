# Research: sources/input/libxkbcommon/test/data/keymaps/merge-modes/vmods-same-component-include-default-override.xkb

Source group: `group-022780-198c8fbaaad4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `augment.xkb`
- **Purpose:** Large golden keymap fixture for merge-mode tests; stresses how `augment` handles conflicts across `keycodes`, `types`, `compat`, and `symbols`.
- **Important symbols/config:** Defines dense `<Txxx>` keycode table, indicator names (`Caps/Num/Scroll/Compose/Kana/Suspend`), aliases `<A>/<B>/<C>`, broad `virtual_modifiers` set, and many per-key `symbols[1]` + `actions[1]` combinations (`SetGroup`, `SetMods`, `NoAction`).
- **Dependencies:** Depends on XKB parser support for named keysyms (`Greek_*`, Latin), virtual modifiers, group switching, multi-level symbols, and compatibility interprets.
- **Integration role:** Serves as expected-output style data for behavior where conflicting later definitions should mostly *not* clobber earlier content (augment semantics), while still adding missing pieces.
- **Risks:** Extremely dense matrix makes regressions hard to localize; subtle differences in action tuple ordering or `NoSymbol` placement can change semantics silently.
- **Study notes:** Compare directly with `default.xkb` and `replace.xkb` on the same key IDs (notably `T025+`, `T049+`, `T118+`) to isolate merge-mode effects.

## `compat.xkb`
- **Purpose:** Minimal compatibility-focused fixture validating merge behavior for `interpret` and `indicator` entries.
- **Important symbols/config:** Four indicators (`A..D`), single `ONE_LEVEL` type, global `interpret.repeat=False`, then per-symbol interpret overrides where `A/B/C` set `repeat=True` and `D` omits it.
- **Dependencies:** Requires compat rule resolution (`AnyOfOrNone(all)`), modifier actions (`SetMods`), and indicator state fields (`groups`, `modifiers`).
- **Integration role:** Isolates compat merge defaults/overrides without noise from symbols/types complexity.
- **Risks:** Small fixture can hide ordering bugs; behavior depends on defaulting rules for omitted fields (e.g., `repeat`, `modifiers` in indicator `D`).
- **Study notes:** Good first file when debugging compat merge logic before touching full keymap fixtures.

## `default.xkb`
- **Purpose:** Full baseline fixture for “default merge mode” behavior, with maximal cross-component coverage.
- **Important symbols/config:** Same large keycode space as augment/override, but different indicator/alias assignments, different virtual-mod mappings (`LevelThree=Mod5`, `M2=none`, `Z3`/`M3` non-none), and extensive symbols/actions matrix.
- **Dependencies:** Heavy dependency on parser correctness for multi-level key definitions, virtual modifiers, and compatibility interpretation.
- **Integration role:** Canonical reference used to compare against `augment`, `override`, and `replace` outputs.
- **Risks:** High coupling: small parser/merger changes can alter many keys; hard to distinguish intentional vs accidental drift without targeted diffs.
- **Study notes:** Key deltas vs `augment.xkb` concentrate in indicators/aliases, type maps (`TWO_LEVEL`, `ALPHABETIC`, `XXX`), and many symbol/action pairs.

## `defaults-include.xkb`
- **Purpose:** Compact fixture for merge-default behavior when components are explicitly named for include selection.
- **Important symbols/config:** `xkb_compatibility "merge_modes_defaults"` and `xkb_symbols "merge_modes_defaults"` blocks, vmods `M1..M4`, interprets with mixed defaults (`repeat`, `useModMapMods`, `virtualModifier`), and indicator control flags (`SlowKeys`, `AudibleBell`).
- **Dependencies:** Depends on named-section resolution in include logic and compat handling of defaults for omitted fields.
- **Integration role:** Likely include target for tests ensuring defaults are applied correctly when pulling named compat/symbol sections.
- **Risks:** If name matching is broken, tests may silently fall back to wrong section; default inheritance behavior is subtle in compat rules.
- **Study notes:** Compare with `defaults-plain.xkb`; core content is same, naming is the main variable.

## `defaults-plain.xkb`
- **Purpose:** Same semantic dataset as `defaults-include.xkb`, but anonymous component blocks.
- **Important symbols/config:** Same keys `<A..G>`, vmods `M1..M4`, interprets (`a/A/s/S/g`), indicators `A/B/C`, symbol-level repeats and `modifier_map`.
- **Dependencies:** Same parser paths minus named-section include selection.
- **Integration role:** Control case to verify behavior parity between named include-based loading and plain component loading.
- **Risks:** Divergence from include variant can indicate unintended dependency on component naming.
- **Study notes:** Treat as A/B pair with `defaults-include.xkb` for pinpointing include-name effects only.

## `override.xkb`
- **Purpose:** Full-size fixture for override merge-mode expectations.
- **Important symbols/config:** Structurally mirrors `default.xkb` across all components (large key tables, same vmods/compat patterns, dense symbol-action matrix).
- **Dependencies:** Same broad XKB feature surface as `default.xkb`.
- **Integration role:** Expected data for scenarios where later definitions override conflicts while retaining non-conflicting fields.
- **Risks:** Near-duplication with `default.xkb` increases maintenance burden and drift risk if one changes without the other.
- **Study notes:** Practical debugging tactic is diffing `override.xkb` vs `default.xkb` first; if identical, focus investigation on parser merge operator handling upstream, not fixture content.

## `replace.xkb`
- **Purpose:** Full keymap fixture emphasizing `replace` semantics, especially in `xkb_symbols`.
- **Important symbols/config:** Keeps large keycode/types/compat scaffolding but symbols section is intentionally pruned/flattened for many keys (missing key entries, reduced levels, more `NoSymbol`, adjusted actions).
- **Dependencies:** Requires key-level replacement behavior in symbols merge logic, not just per-field override.
- **Integration role:** Regression detector for “replace vs override” distinctions where whole key definitions are replaced rather than merged.
- **Risks:** Easy to misread omissions as fixture corruption; sparse/partial key coverage is intentional and semantically important.
- **Study notes:** Compare specific keys against `default.xkb` (`T007..T009`, `T028..T030`, `T118..T120`, `T174+`) to observe replacement effects clearly.

## `vmods-other-component-direct.xkb`
- **Purpose:** Minimal fixture for virtual-modifier consistency across different components (`types` and `compat`) defined directly.
- **Important symbols/config:** Identical `virtual_modifiers` declarations in `xkb_types` and `xkb_compatibility`; trivial `VoidSymbol` interpret.
- **Dependencies:** Parser/merger support for vmod value binding (`none`, bitmasks) and cross-component agreement.
- **Integration role:** Focused test input for vmod mapping reconciliation without symbol/keycode noise.
- **Risks:** Bitmask typos in vmod fixtures can produce misleading failures unrelated to merge algorithm.
- **Study notes:** Useful smoke test before investigating large merge fixtures when vmod-related failures appear.

## `vmods-same-component-include-default-augment.xkb`
- **Purpose:** Tests vmod behavior for same-component include/default handling under augment-like conditions.
- **Important symbols/config:** `types` and `compat` both declare same extended vmod set (`U1..U7`, `Z1..Z7`, `M1..M7`) with many non-`none` defaults (`M5=0x5000`, `M6=0x6000`, etc.).
- **Dependencies:** Relies on include/default merge logic and consistent vmod symbol table updates within a component.
- **Integration role:** Validates that augment/default merging preserves existing vmod assignments and fills gaps predictably.
- **Risks:** Same-name vmods with mixed `none`/bitmask states are merge-sensitive; small precedence bugs can remap many downstream semantics.
- **Study notes:** Pair with the `...override.xkb` variant to isolate precedence changes on `Z3`, `Z6`, `M2`, `M3`, `M5`, `M6`.

## `vmods-same-component-include-default-override.xkb`
- **Purpose:** Companion fixture to validate override precedence for same-component vmod declarations.
- **Important symbols/config:** Same skeleton as augment variant, but key vmod values are overridden (`Z3=0x310000`, `Z6=0x610000`, `M2=none`, `M3=0x320000`, `M5=none`, `M6=0x620000`).
- **Dependencies:** Same include/default and vmod-resolution machinery as previous file.
- **Integration role:** Expected output for override path where conflicting vmod assignments should take newer values.
- **Risks:** Because only a few masks differ, regressions can hide unless tests assert exact vmod maps.
- **Study notes:** Best read as a targeted delta fixture; diff against `...augment.xkb` is the primary signal.

