# Research: sources/input/libxkbcommon/test/data/symbols/global_keyboard_controls

Source group: `group-022786-3a5b1698855a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/libxkbcommon/test/data/symbols/altwin`
- **Purpose:** Test modifier remapping variants between Alt/Meta/Super/Ctrl/Menu/PrtSc in many combinations.
- **Important symbols/config:** Variants like `meta_alt`, `alt_win`, `ctrl_win`, `ctrl_alt_win`, `swap_alt_win`, `swap_lalt_lwin`, `swap_ralt_rwin`, `prtsc_rwin`; uses `modifier_map` updates and explicit `type[Group1]` (`ONE_LEVEL`, `TWO_LEVEL`).
- **Dependencies:** Internal includes (`include "altwin(swap_lalt_lwin)"`, `include "altwin(swap_ralt_rwin)"`); depends on standard keycodes (`<LALT>`, `<LWIN>`, `<PRSC>`, etc.) and modifier names (`Mod1`, `Mod4`, `Control`).
- **Integration role:** Exercises symbol resolver + modifier-map behavior when physical key meaning and modifier class diverge.
- **Risks:** Easy to create contradictory modifier semantics (e.g., symbol says `Control_*` but map still in `Mod1`); hidden sections may be missed by consumers not expecting `hidden`.
- **Study notes:** Compare `replace key` vs `key` usage impact on inherited definitions; verify include-composed variants preserve intended maps.

## FILE: `sources/input/libxkbcommon/test/data/symbols/awesome`
- **Purpose:** Stress-test parser/semantic handling with mixed advanced constructs and invalid keysyms.
- **Important symbols/config:** Includes `us`; custom 3rd/4th-level navigation symbols; set-like syntax `{q, a, b}` and per-key `type="THREE_LEVEL"` block; unknown keysyms on `<AD06>`; explicit `actions` on `<LCTL>` (`SetMods`, `SetGroup`).
- **Dependencies:** `include "us"` baseline; relies on action/type grammar support.
- **Integration role:** Validates robust parsing, fallback behavior, and diagnostics for malformed/unknown symbols while still accepting legal parts.
- **Risks:** Unknown keysyms and unusual aggregate syntax can trigger warning/error path differences across parsers.
- **Study notes:** Good fixture for differentiating syntax acceptance vs semantic keysyms resolution.

## FILE: `sources/input/libxkbcommon/test/data/symbols/banana`
- **Purpose:** Minimal Unicode/emoji symbol fixture with unusual key definition.
- **Important symbols/config:** Two variants (`"1"`, `"2"`) mapping `key <>` to `"🍌"`/`"🍊"`.
- **Dependencies:** None explicit.
- **Integration role:** Edge-case input for keysym/string literal handling and unusual/empty key name handling.
- **Risks:** `key <>` may intentionally hit parser edge behavior; emoji handling can expose UTF-8/keysym conversion assumptions.
- **Study notes:** Treat as negative/robustness fixture rather than realistic layout.

## FILE: `sources/input/libxkbcommon/test/data/symbols/ca`
- **Purpose:** Large Canadian layout corpus (French, legacy, intl multi-part, Inuktitut, OLPC, indigenous/extra variants).
- **Important symbols/config:** Core variants `fr`, `fr-dvorak`, `fr-legacy`, `multi`, `multi-2gr`, `multix`, `ike`, `eng`, `kut`, `shs`; frequent 3rd/5th-level mappings, dead keys, and Unicode codepoints (`0x0100...` etc.); uses `EIGHT_LEVEL_*` key types in `multix`.
- **Dependencies:** Includes `level3(ralt_switch)`, `level5(rctrl_switch)`, `nbsp(level3s)`, `compose(rctrl)`, `us(basic)`, `ca(shs)`, and vendor extras (`sun_vndr/...`).
- **Integration role:** Broad regression surface for include layering, high-level types, multilingual symbols, and legacy compatibility.
- **Risks:** Complex inheritance makes override order critical; many `NoSymbol`/dead-key combos can cause subtle behavior drift.
- **Study notes:** Track which variants are standalone vs “part 1/part 2” composable (`multi` + `multi-2gr`); `multix` is key for advanced level-type coverage.

## FILE: `sources/input/libxkbcommon/test/data/symbols/capslock`
- **Purpose:** Dedicated Caps Lock behavior permutations.
- **Important symbols/config:** Variants remap `<CAPS>` to `Caps_Lock`, `Shift_Lock`, group switching/latching, `Escape`, `BackSpace`, `Super`, `Hyper`, `Menu`, `Num_Lock`, `VoidSymbol`; includes action-driven `escape_shifted_capslock` and `ctrl_modifier`.
- **Dependencies:** Uses actions (`LockMods`, `SetMods`) and types (`TWO_LEVEL`, `ONE_LEVEL`, `PC_ALT_LEVEL2`).
- **Integration role:** Tests interaction of keysym output vs lock/modifier actions and modifier map updates.
- **Risks:** Confusion between emitted keysym and modifier action (e.g., still emitting `Caps_Lock` while acting as Control).
- **Study notes:** Compare `replace key` and plain `key` variants for inheritance-sensitive behavior.

## FILE: `sources/input/libxkbcommon/test/data/symbols/ch`
- **Purpose:** Swiss keyboard family (German/French, deadkey variants, Macintosh, legacy, extras).
- **Important symbols/config:** Base `basic`; derived `legacy`, `de`, `de_*deadkeys`, `fr`, `fr_*deadkeys`; mac variants `de_mac`, `fr_mac`; uses `override key` in French variant.
- **Dependencies:** Includes `latin`, `level3(ralt_switch)`, `kpdl(comma)`, and vendor includes (`sun_vndr/ch(...)`).
- **Integration role:** Tests variant inheritance/override correctness and locale-specific differences across related layouts.
- **Risks:** Duplicate naming style (`Sundeadkeys`/`sundeadkeys` patterns elsewhere) and override chains can be brittle.
- **Study notes:** `fr` is a delta over `basic`; mac variants are mostly independent larger remaps with additional symbols.

## FILE: `sources/input/libxkbcommon/test/data/symbols/compose`
- **Purpose:** Map Compose (`Multi_key`) to various physical keys, with optional AltGr-preserving four-level forms.
- **Important symbols/config:** Pairs like `lwin`/`lwin-altgr`, `rwin`/`rwin-altgr`, `menu`/`menu-altgr`, `rctrl`/`rctrl-altgr`, `caps`/`caps-altgr`, `102`/`102-altgr`; mostly `TWO_LEVEL` or `FOUR_LEVEL`.
- **Dependencies:** None explicit beyond standard key types and key names.
- **Integration role:** Validates Compose remap ergonomics and level-type behavior on modifier-like keys.
- **Risks:** Rebinding control keys to `Multi_key` can collide with expected modifier semantics if combined with other options.
- **Study notes:** `*-altgr` variants preserve original key meaning in lower levels and place Compose on higher levels.

## FILE: `sources/input/libxkbcommon/test/data/symbols/ctrl`
- **Purpose:** Ctrl-centric remaps/swaps among Caps/Alt/Win/Menu/Ctrl.
- **Important symbols/config:** `nocaps`, `swapcaps`, `swapcaps_hyper`, `swap_lalt_lctl`, `swap_lwin_lctl`, `swap_rwin_rctl`, `ralt_rctrl`, `menu_rctrl`, and multi-way `swap_lalt_lctl_lwin`.
- **Dependencies:** Modifier maps (`Control`, `Mod1`, `Mod3`, `Mod4`, `Lock`) and some geometry aliases (`<AC00>`, `<AA00>`).
- **Integration role:** Exercises modifier-map consistency and alias handling under extensive remapping.
- **Risks:** Variants requiring `<AC00>/<AA00>` aliases fail or degrade if keycodes/geometry lacks aliases (explicitly documented).
- **Study notes:** Good set for checking whether symbol replacement automatically updates maps (it does not; maps are explicitly set).

## FILE: `sources/input/libxkbcommon/test/data/symbols/cz`
- **Purpose:** Comprehensive Czech layouts: standard, qwerty, mac, UCW, Dvorak, Russian phonetic, programmer/typographic extensions.
- **Important symbols/config:** Core `basic`; alternates `bksl`, `qwerty`, `qwerty-mac`; specialized `ucw`, `dvorak-ucw`, `rus`, `prog`, `typo`, `coder`, `prog_typo`; heavy dead-key and AltGr use.
- **Dependencies:** Includes `latin`, `us(dvorak)`, `us`, `level3(ralt_switch)`, and vendor extras (`sun_vndr/cz(...)`).
- **Integration role:** High-coverage fixture for inheritance, multi-script overlays, and modern custom variants in one file.
- **Risks:** Some symbol names appear typo-prone (`Nosymbol` vs `NoSymbol`, unusual identifiers) and can intentionally exercise error/fallback paths.
- **Study notes:** `prog_typo` composes via includes (`cz(prog)` + `cz(typo)`), making it useful for additive overlay testing.

## FILE: `sources/input/libxkbcommon/test/data/symbols/de`
- **Purpose:** Very large German layout ecosystem including classic variants, deadkey modes, Neo-family, phonetic Russian overlays, and other multilingual adaptations.
- **Important symbols/config:** Base `basic`; deadkey variants; huge `neo_base` + derived `neo`, `adnw`, `koy`, `bone`, `neo_qwertz`, `neo_qwerty`; extra overlays (`ru`, `ru-recom`, `ru-translit`, `pl`, `tr`, `us`, `hu`, `lld`).
- **Dependencies:** Extensive includes: `latin(type4)`, `level3/*`, `level5/*`, `shift/*`, `kpdl(comma)`, many nested `de(...)` includes, and vendor extras.
- **Integration role:** Core stress corpus for advanced XKB features: 8-level types, keypad remaps, lock/latch interactions, and deep include layering.
- **Risks:** High complexity and long include chains make regression triage difficult; tiny type/map changes can cascade broadly.
- **Study notes:** Treat `neo_base` as a platform reused by multiple modern variants; many derivatives only swap key assignments while keeping the same level architecture.

## FILE: `sources/input/libxkbcommon/test/data/symbols/empty`
- **Purpose:** Minimal no-op layout fixture.
- **Important symbols/config:** `default ... xkb_symbols "basic"` with only `name[Group1]="Empty"`.
- **Dependencies:** None.
- **Integration role:** Baseline for parser acceptance of structurally valid but symbol-empty layouts.
- **Risks:** Consumers expecting at least some key definitions may fail if they assume non-empty maps.
- **Study notes:** Useful control case in tests comparing include inheritance versus local definitions.

## FILE: `sources/input/libxkbcommon/test/data/symbols/eurosign`
- **Purpose:** Focused EuroSign placement options for different physical legends.
- **Important symbols/config:** Variants `e`, `2`, `4`, `5` map level3 of `<AD03>/<AE02>/<AE04>/<AE05>` to `EuroSign`.
- **Dependencies:** None explicit.
- **Integration role:** Small fixture for option-style symbol augmentation.
- **Risks:** If combined with other options touching same keys, override order decides final Euro location.
- **Study notes:** Designed as partial overlays, not full layouts.

## FILE: `sources/input/libxkbcommon/test/data/symbols/garbage`
- **Purpose:** Test behavior with invalid/garbage keysyms and fallback to included layout.
- **Important symbols/config:** Includes `us`; sets `keysym_is_garbage` on `<TLDE>` and `<AE13>` with comments clarifying expected override/fallback behavior.
- **Dependencies:** `include "us"`.
- **Integration role:** Validates resolver policy when encountering unknown symbols in keys that already have inherited definitions vs keys that do not.
- **Risks:** Behavior may differ between “ignore invalid symbol” and “clobber with invalid entry” implementations.
- **Study notes:** `<AE13>` is intentionally chosen as typically undefined in `us` to isolate fallback mechanics.

## FILE: `sources/input/libxkbcommon/test/data/symbols/global_keyboard_controls`
- **Purpose:** Exercise global keyboard controls actions via function keys.
- **Important symbols/config:** `<FK01>` uses `SetControls(StickyKeys)`; `<FK02>` uses `LockControls(StickyKeys)`; `repeats = no`; `type = "ONE_LEVEL"`.
- **Dependencies:** Action semantics for XKB controls.
- **Integration role:** Tests non-symbol side effects (global controls) in key actions.
- **Risks:** Runtime environments that ignore control actions may pass parse tests but fail behavioral expectations.
- **Study notes:** Compact fixture for action parser + control bit handling.

## FILE: `sources/input/libxkbcommon/test/data/symbols/group`
- **Purpose:** Extensive group switching/toggling/latching option matrix across many key combos.
- **Important symbols/config:** Hold-switch (`switch`, `lswitch`, `win_switch`), toggles (`toggle`, `alt_shift_toggle`, `ctrl_alt_toggle`, `menu_toggle`, `lwin_toggle`, etc.), latch/lock variants (`*_latch*`), bidirectional prev/next forms, and combo-triggered types (`PC_*_LEVEL2`).
- **Dependencies:** Many internal includes across `group(...)`; relies on virtual modifiers (`AltGr`, `Alt`, `LControl`, etc.) and actions (`LatchGroup` with flags).
- **Integration role:** Primary fixture for group-state machine behavior and option composability.
- **Risks:** Complex interaction between virtual modifiers, type definitions, and group actions can produce non-obvious precedence/locking behavior.
- **Study notes:** Separate mental model by mode: momentary switch vs toggle vs latch/lock; this file intentionally covers all three.

## FILE: `sources/input/libxkbcommon/test/data/symbols/il`
- **Purpose:** Hebrew layout set: standard Israeli, LyX-oriented nikud, phonetic, and scholarly Biblical variants.
- **Important symbols/config:** `basic` (SI-1452 oriented, with Yiddish digraph extensions), `lyx`, `phonetic`, `biblical`, `biblicalSIL`; heavy use of Hebrew points/accents (`U05xx`), directionality marks (`U200E/U200F`), mirrored punctuation behavior.
- **Dependencies:** `include "level3(ralt_switch)"` in `basic`; other variants mostly self-contained remaps.
- **Integration role:** Multi-style Hebrew input regression set covering modern, legacy, and scholarly annotation workflows.
- **Risks:** Dense combining-mark mappings are error-prone; comments note disagreements with other standards/docs, so semantic expectations can be contested.
- **Study notes:** `biblical` and `biblicalSIL` are near-complete specialized systems, not light deltas over `basic`; treat them as separate layout models.

