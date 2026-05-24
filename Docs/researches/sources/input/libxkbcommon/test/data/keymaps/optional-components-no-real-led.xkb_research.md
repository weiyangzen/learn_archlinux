# Research: sources/input/libxkbcommon/test/data/keymaps/optional-components-no-real-led.xkb

Source group: `group-022776-8926861c8889`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/libxkbcommon/test/data/keymaps/no-types.xkb`
- **Purpose:** Stress-test a full, realistic keymap where `xkb_types` is intentionally empty, forcing behavior to rely on defaults/fallbacks.
- **Important symbols/configuration:** Huge `xkb_keycodes` table with aliases/indicators; rich `xkb_compatibility` interpret/action matrix; broad `xkb_symbols` map with modifiers and XF86 keys.
- **Dependencies:** XKB parser/compiler support for default type resolution, compatibility actions, virtual modifiers, indicators, and large symbol sets.
- **Integration role:** Regression fixture for “missing types component” handling without collapsing keycode/compat/symbol processing.
- **Risks:** Implicit type fallback behavior may change across parser versions; very broad surface can hide the specific failing subsystem.
- **Study notes:** Pair with `optional-components-*` fixtures to isolate “empty vs minimal vs missing semantics.”

### `sources/input/libxkbcommon/test/data/keymaps/no_void_action-v1.xkb`
- **Purpose:** Verify v1 behavior where explicit `NoAction()` is used instead of `VoidAction()`.
- **Important symbols/configuration:** Three keys; key `<2>`/`<3>` use `LockControls(controls=none,affect=neither)` as no-op-like actions.
- **Dependencies:** Action normalization logic for v1 keymap semantics.
- **Integration role:** Baseline for comparing how no-op action encoding is represented.
- **Risks:** Parser may treat “semantic no-op” and canonical no-op differently in serialized/recompiled outputs.
- **Study notes:** Directly compare with `no_void_action-v2.xkb`.

### `sources/input/libxkbcommon/test/data/keymaps/no_void_action-v2.xkb`
- **Purpose:** Validate v2 representation using `VoidAction()` where v1 used non-void placeholders.
- **Important symbols/configuration:** Same structure as v1, but key `<2>` and `<3>` actions are `VoidAction()`.
- **Dependencies:** Version-aware action parsing and compatibility normalization.
- **Integration role:** Ensures stable conversion/interpretation between v1 and v2 no-op action forms.
- **Risks:** Mismatch in round-trip conversions could alter runtime behavior or diffs unexpectedly.
- **Study notes:** Key delta from v1 is action syntax only; useful for focused parser regression checks.

### `sources/input/libxkbcommon/test/data/keymaps/optional-components-basic.xkb`
- **Purpose:** Minimal valid keymap with all core sections present and one key.
- **Important symbols/configuration:** Single anonymous keycode `<> = 1`; one `ONE_LEVEL` type; one symbol `a`.
- **Dependencies:** Core parser acceptance of minimal-but-complete component set.
- **Integration role:** Smoke-test baseline fixture.
- **Risks:** Nonstandard key name `<>` may expose tokenization edge cases.
- **Study notes:** Good control sample before testing sparse/empty symbol sections.

### `sources/input/libxkbcommon/test/data/keymaps/optional-components-no-real-led.xkb`
- **Purpose:** Test indicator declarations where LED metadata exists but no practical keyboard symbols are defined.
- **Important symbols/configuration:** `indicator 1 = "XXX"` in keycodes; compatibility defines indicator `"XXX"` tied to `Lock`.
- **Dependencies:** Indicator name resolution across keycodes and compatibility sections.
- **Integration role:** Validates optional component wiring even with empty symbol map.
- **Risks:** “Indicator exists but no keys” can trigger null-path bugs in LED/control code.
- **Study notes:** Compare against `optional-components-none.xkb` for indicator-specific behavior.

### `sources/input/libxkbcommon/test/data/keymaps/optional-components-none.xkb`
- **Purpose:** Verify parser/compiler tolerates near-empty keymap components.
- **Important symbols/configuration:** Minimal keycodes range; basic type; empty `xkb_symbols`.
- **Dependencies:** Optional-component defaults and empty-section handling.
- **Integration role:** Negative/edge baseline for absence of effective mapping content.
- **Risks:** Consumers assuming at least one key symbol may fail post-compile.
- **Study notes:** Useful for testing API behavior when compiled keymap has no usable keys.

### `sources/input/libxkbcommon/test/data/keymaps/overlays-v1-1.xkb`
- **Purpose:** Basic overlay feature test (single overlay target).
- **Important symbols/configuration:** `<j>` has `overlay1=<kp1>`; no explicit overlay control key actions.
- **Dependencies:** Overlay key-field parsing in v1-style fixtures.
- **Integration role:** Entry-level overlay mapping fixture.
- **Risks:** Without overlay control toggles, runtime overlay effect depends on external state/control setup.
- **Study notes:** Compare with `overlays-v1-2.xkb` where overlay controls are explicitly toggled.

### `sources/input/libxkbcommon/test/data/keymaps/overlays-v1-2.xkb`
- **Purpose:** v1 overlay test with explicit control keys for Overlay1/Overlay2 enable/disable.
- **Important symbols/configuration:** `<1>/<2>` lock `Overlay1/Overlay2`; `<3>/<4>` lock `none`; `<j>/<k>` define only `overlay1`.
- **Dependencies:** `LockControls(controls=Overlay*)` action handling plus overlay key substitution.
- **Integration role:** Tests control-plane behavior separate from per-key overlay definitions.
- **Risks:** Keys that toggle overlay2 exist but no `overlay2=` mapping on target keys, useful for mismatch robustness checks.
- **Study notes:** Transitional fixture before v2 dual-overlay mapping.

### `sources/input/libxkbcommon/test/data/keymaps/overlays-v2-1.xkb`
- **Purpose:** v2 overlay test with both `overlay1` and `overlay2` mappings on keys.
- **Important symbols/configuration:** `<j>` maps to `<kp1>` and `<left>`; `<k>` maps to `<kp2>` and `<down>`; control keys toggle overlay1/2.
- **Dependencies:** Multi-overlay resolution logic and control switching.
- **Integration role:** Confirms simultaneous support for multiple overlay layers per key.
- **Risks:** Priority/selection order between active overlays can regress if control semantics shift.
- **Study notes:** Compare with `overlays-v2-2.xkb` for scaling to four overlays.

### `sources/input/libxkbcommon/test/data/keymaps/overlays-v2-2.xkb`
- **Purpose:** Stress-test overlay scaling to Overlay1..Overlay4 plus nested overlay declarations.
- **Important symbols/configuration:** `<j>/<k>` each define overlay1..overlay4; `<1..4>` toggle each overlay; `<left>` also has overlay3/4 remaps.
- **Dependencies:** Overlay control bit handling, substitution precedence, and cross-key overlay definitions.
- **Integration role:** High-coverage overlay regression fixture.
- **Risks:** Complex interactions may produce ambiguous or order-dependent substitutions.
- **Study notes:** Check whether parser/compiler enforces deterministic overlay precedence.

### `sources/input/libxkbcommon/test/data/keymaps/pure-virtual-mods-explicit.xkb`
- **Purpose:** Validate support for many virtual modifiers with explicit bit assignments beyond classic X11-era limits.
- **Important symbols/configuration:** `virtual_modifiers` include `LevelThree` + `ModA..ModV` with explicit masks; custom `TEST` type maps 29 levels from modifier combos; compatibility `interpret` sets each virtual mod.
- **Dependencies:** Large virtual-mod mask handling, complex type map resolution, symbol/action interpretation.
- **Integration role:** Regression for high-cardinality virtual modifier infrastructure.
- **Risks:** Bitmask overflow/aliasing bugs; mismatch between type-declared virtual mods and compat-declared subset.
- **Study notes:** Contrast with implicit variant to isolate explicit-mask parsing logic.

### `sources/input/libxkbcommon/test/data/keymaps/pure-virtual-mods-implicit.xkb`
- **Purpose:** Same stress scenario as explicit file, but virtual modifiers are declared without explicit bit values.
- **Important symbols/configuration:** `virtual_modifiers LevelThree, ModA..ModV` implicit allocation; same `TEST` type and symbol payload as explicit file.
- **Dependencies:** Deterministic virtual-mod allocation and consistent mapping into type/compat/action machinery.
- **Integration role:** Verifies allocator behavior and parity with explicit-mask path.
- **Risks:** Allocation-order changes can alter serialized output or behavior across versions.
- **Study notes:** Best used in pairwise diff with explicit fixture for semantic equivalence checks.

### `sources/input/libxkbcommon/test/data/keymaps/quartz.xkb`
- **Purpose:** Large “complete” keymap including geometry, likely modeling legacy/Quartz-style comprehensive definitions.
- **Important symbols/configuration:** Extensive type set (`FOUR_LEVEL*`, `EIGHT_LEVEL*`, etc.), full compatibility interpret table, minimal symbols section, and very large `xkb_geometry` with shapes/sections/LED panel.
- **Dependencies:** Parser support for geometry component plus rich compat/type constructs.
- **Integration role:** End-to-end fixture covering non-core-but-supported XKB components (especially geometry).
- **Risks:** Geometry is often less-used; parser regressions may appear only here. Symbols section is sparse, so behavior is mostly structural.
- **Study notes:** Useful for separating “compile acceptance” from practical key behavior validation.

### `sources/input/libxkbcommon/test/data/keymaps/redirect-key-1.xkb`
- **Purpose:** Exercise `RedirectKey` action semantics, including modifier mutation.
- **Important symbols/configuration:** `<S>` redirects to `<A>`; `<D>` redirects to `<S>` with `modifiers=Shift,clearMods=Control`; self-redirect examples on `<F>` and `<G>`.
- **Dependencies:** Action executor/parser for `RedirectKey`, repeat behavior, and mod transformation.
- **Integration role:** Focused behavioral fixture for key event redirection paths.
- **Risks:** Self-redirect could trigger recursion/loop protections; repeat + redirect interactions can regress.
- **Study notes:** Distinguish compile-time validity from runtime dispatch safeguards.

### `sources/input/libxkbcommon/test/data/keymaps/string-as-keysyms.xkb`
- **Purpose:** Stress-test keysym parsing from strings, Unicode forms, composed sequences, and unusual scalar ranges.
- **Important symbols/configuration:** Compatibility interprets many forms (`adiaeresis`, `Uxxxx`, `0x...`); symbol arrays include multi-codepoint tuples and long sequence literals; includes edge Unicode (noncharacters, high planes).
- **Dependencies:** Keysym parser, Unicode validity policy, string-compound encoding, and interpret lookup.
- **Integration role:** Robustness fixture for lexical/semantic keysym handling.
- **Risks:** Invalid or boundary codepoints may expose inconsistent normalization/acceptance rules.
- **Study notes:** Pay attention to equivalence between named keysyms and numeric Unicode encodings.

### `sources/input/libxkbcommon/test/data/keymaps/stringcomp-v1-no-flags.xkb`
- **Purpose:** Huge compiled-style v1 keymap using numeric keysyms and string-compound payloads, apparently without additional formatting/flags.
- **Important symbols/configuration:** Massive evdev-like keycode table; dense type library; large compatibility map mostly numeric keysyms; multi-group symbol definitions (US/RU/CA/Neo2), pointer actions, VT switching, media keys.
- **Dependencies:** Full compiler/parser stack for v1 syntax, numeric keysyms, compound symbols, and extensive action set.
- **Integration role:** High-coverage regression corpus for real-world complexity and serialization stability.
- **Risks:** Extremely broad fixture can produce noisy diffs; subtle numeric-vs-named keysym differences may mask behavior changes.
- **Study notes:** Compare with `stringcomp-v1-no-prettyfied.xkb` to isolate canonicalization/pretty-print differences.

### `sources/input/libxkbcommon/test/data/keymaps/stringcomp-v1-no-prettyfied.xkb`
- **Purpose:** Similar to previous file but includes more “un-prettified” raw compatibility/type content (named variants present where no-flags is more reduced in places).
- **Important symbols/configuration:** Same large keycode/symbol corpus; compatibility section includes additional interpret cases and direct numeric identities; expanded type set (e.g., `SHIFT+ALT`, `PC_LALT_LEVEL2`, etc.).
- **Dependencies:** Parser tolerance for non-canonical/raw compiled output and large numeric-action maps.
- **Integration role:** Reference fixture for round-trip fidelity when pretty-print/canonical simplification is disabled.
- **Risks:** Differences from the “no-flags” sibling may be mistaken for semantic drift rather than formatting/canonicalization policy.
- **Study notes:** Use structural diff tooling to separate semantic deltas (actions/types) from representation-only changes.

