# Research: sources/input/libxkbcommon/test/data/symbols/last-group

Source group: `group-022787-e65f2488db3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libxkbcommon/test/data/symbols/in`

- **Purpose:** Massive catalog of India-related symbol variants for XKB tests: INSCRIPT-style, phonetic, legacy encodings, and script-specific layouts (Devanagari, Bangla, Gujarati, Kannada, Malayalam, Ol Chiki, Oriya, Tamil, Telugu, Urdu, Gurmukhi, Meetei Mayek, IPA, Modi, etc.).
- **Important symbols/config:** Many `xkb_symbols` blocks (`deva`, `bolnagri`, `ben_*`, `tam_*`, `tel-*`, `hin-*`, `*-kagapa`, etc.); frequent `key.type="FOUR_LEVEL"`; broad use of Unicode literals (`Uxxxx` and `0x100xxxx` forms); explicit ZWJ/ZWNJ mappings for Indic shaping behavior.
- **Dependencies:** Heavy `include` usage of shared modules: `level3(ralt_switch)`, `rupeesign(4)`, `nbsp(zwnj3zwj4)`, `group(olpc)`, and cross-layout includes (`in(hin-kagapa)`, `pk(...)`, `us(basic)`).
- **Integration role:** Serves as high-coverage fixture data for parser, include resolution, symbol merging/overrides, multi-level key types, and non-Latin keysym handling in libxkbcommon tests.
- **Risks/edge cases:** Mixed notation/casing and legacy comments suggest historical accretion; multiple encoding styles (Unicode, TSCII, TAB) increase ambiguity risk; duplicated/overlapping semantic assignments across variants can mask regressions.
- **Study notes:** Good target for tests around include precedence, `FOUR_LEVEL` behavior, AltGr interactions, and shaping-critical characters (virama, nukta, ZWJ/ZWNJ). Also verify how duplicate key definitions in one block resolve.

## `sources/input/libxkbcommon/test/data/symbols/inet`

- **Purpose:** Defines multimedia/internet/special-key mappings for many hardware families and vendor models.
- **Important symbols/config:** Base reusable sets (`media_common`, `nav_common`, `acpi_common`) and combinations; large `evdev` standardized map; many vendor-specific overrides (`acer_*`, `logitech_*`, `microsoft*`, etc.).
- **Dependencies:** Internal includes are central (`include "inet(...)"` chains). Relies on XF86 keysyms and keycode aliases (`I###`, `FK##`, `IR7C`, etc.).
- **Integration role:** Exercises keycode-to-keysym mapping breadth, include composition, override behavior, and compatibility with legacy/scancode-era keyboard models.
- **Risks/edge cases:** Duplicate definitions exist in some variants (e.g., same key assigned twice), so “last assignment wins” behavior matters; commented keycode gaps reflect kernel/driver dependency history.
- **Study notes:** Prioritize tests for include layering and override determinism, especially across `*_common` + model-specific sections; verify unknown/rare keycodes don’t break compilation.

## `sources/input/libxkbcommon/test/data/symbols/keypad`

- **Purpose:** Central keypad behavior matrix: legacy, OSS/future variants, overlays, operator semantics, and specialty modes (hex/ATM/pointer).
- **Important symbols/config:** Core variants (`x11`, `legacy`, `oss`, `future`, `*_wang`), overlay maps (`overlay1/2`), math sections (`legacymath`, `ossmath`, `futuremath`), number sections (`legacynumber`, `ossnumber`), and server-control bindings (`XF86_Ungrab`, `XF86_ClearGrab`, etc.).
- **Dependencies:** Composed via many includes (`keypad(core)`, `keypad(ossmath)`, `kpdl(...)`); relies on specialized key types (`KEYPAD`, `FOUR_LEVEL_MIXED_KEYPAD`, `CTRL+ALT`, `FOUR_LEVEL_X`).
- **Integration role:** Stress-tests type semantics, multi-level keypad behavior, server-control actions on operator keys, and overlay key indirection.
- **Risks/edge cases:** Behavior differs sharply by chosen variant; some variants intentionally break ASCII assumptions (`future*`), which can surface app compatibility issues rather than parser bugs.
- **Study notes:** Test matrix should cover NumLock on/off, Level3/Shift combos, and operator 4th/5th-level behavior; include-order effects with `kpdl` are critical.

## `sources/input/libxkbcommon/test/data/symbols/kpdl`

- **Purpose:** Isolates `<KPDL>` (keypad decimal/delete) policy variants across locale/application expectations.
- **Important symbols/config:** Variants `dot`, `comma`, `dotoss`, `dotoss_latin9`, `commaoss`, `momayyezoss`, `kposs`, `semi`; mostly `FOUR_LEVEL_MIXED_KEYPAD`.
- **Dependencies:** Consumed by keypad layouts (`include "kpdl(...)"`), especially in `keypad` variants.
- **Integration role:** Enables targeted tests of decimal-separator semantics and level mappings independent of full keypad definitions.
- **Risks/edge cases:** Locale mismatch and app-specific interpretation of `KP_Decimal`/`KP_Separator` can produce non-obvious runtime behavior even with correct XKB compilation.
- **Study notes:** Validate output keysym per level and ensure `latin9` fallback (`nobreakspace` vs narrow no-break space) behaves as expected.

## `sources/input/libxkbcommon/test/data/symbols/last-group`

- **Purpose:** Minimal fixture to test `symbols[Last]` group indexing semantics.
- **Important symbols/config:** One key (`<AD01>`) with `symbols[Last] = [a, A]`.
- **Dependencies:** Implicitly depends on group-resolution rules in XKB engine.
- **Integration role:** Precision regression test for group alias resolution and default-group behavior.
- **Risks/edge cases:** Tiny file; failures likely indicate core group-index handling regressions.
- **Study notes:** Pair with tests that vary group count to confirm what “Last” resolves to in multi-group maps.

## `sources/input/libxkbcommon/test/data/symbols/latch`

- **Purpose:** Focused test layout for modifier latching/locking action semantics.
- **Important symbols/config:** Declares virtual modifiers (`Alt=Mod1`, `LevelThree`), uses explicit `LatchMods(...)` actions with different `latchToLock`/`clearLocks` combinations on Shift/Control/Alt/Level3 keys.
- **Dependencies:** Depends on action/type processing (`ONE_LEVEL`, `ALPHABETIC`, `CTRL+ALT`) and virtual-modifier mapping.
- **Integration role:** Validates runtime state machine for latched vs locked modifiers and interactions with level/group keys (`ISO_Level3_Latch`, `ISO_Group_Latch`, `ISO_Group_Shift`).
- **Risks/edge cases:** Small changes in action semantics can silently alter downstream behavior; mixed latch/lock options are easy to regress.
- **Study notes:** Instrument tests for press/release sequences, lock clearing, and interaction with non-modifier keys (`AE01`, `AD01`).

## `sources/input/libxkbcommon/test/data/symbols/latin`

- **Purpose:** Shared Latin-script baseline and families of common regional variants.
- **Important symbols/config:** Base `basic` plus `type2/3/4`, `nodeadkeys` variants, and `intl`; rich dead-key and typographic-symbol assignments across levels.
- **Dependencies:** Internal includes (`include "latin"` and `include "latin(nodeadkeys)"`); requires matching level3-capable setup to access higher symbols.
- **Integration role:** Common fixture for testing dead-key behavior, multi-level symbol lookup, and variant inheritance in broadly used Latin layouts.
- **Risks/edge cases:** Dead-key vs non-dead-key toggles can affect compose/input-method expectations; some named Unicode symbols use explicit codepoints (`U2022`, `U2044`), requiring robust keysym resolution.
- **Study notes:** Good place to validate include override precedence and dead-key transformation behavior under different variants.

## `sources/input/libxkbcommon/test/data/symbols/level3`

- **Purpose:** Defines multiple ways to bind `ISO_Level3_*` behavior (shift/latch/lock) to different physical keys.
- **Important symbols/config:** Core `ralt_switch`, `ralt_latch`, `modifier_mapping`; alternatives for `LALT`, `RCTL`, `MENU`, `WIN`, `CAPS`, `BKSL`, `LSGT`; special lock/latch behaviors and isolated-switch variants (`4_switch_isolated`, `9_switch_isolated`).
- **Dependencies:** Internal dependency on `level3(modifier_mapping)` and virtual modifier mapping to `Mod5`.
- **Integration role:** Foundation component many layouts include (`level3(ralt_switch)`); critical for third-level symbol accessibility.
- **Risks/edge cases:** Conflicts when other layouts remap same physical keys; subtle behavior differences between shift vs latch vs lock variants can break user expectations.
- **Study notes:** Verify modifier-map side effects (`Mod5`) and interactions with group-toggle options; test fallback when RAlt is intentionally restored to `Alt_R` (`ralt_alt`).

## `sources/input/libxkbcommon/test/data/symbols/level5`

- **Purpose:** Parallel to `level3`, but for `ISO_Level5_*` access and lock behavior.
- **Important symbols/config:** Switch variants for `RCTL`, `LSGT`, `RALT`, `CAPS`; `modifier_mapping` ties Level5 to `Mod3`; lock framework using `NumLock` (`lock`, `*_switch_lock`, `*_switch_lock_cancel`) with 8-level types.
- **Dependencies:** Internal include chain (`level5(lock)` -> `level5(modifier_mapping)`); relies on `types/level5` and compat behavior for lock cancellation semantics.
- **Integration role:** Enables high-level symbol planes and lockable fifth-level workflows in advanced layouts/tests.
- **Risks/edge cases:** Reusing real modifiers (`Mod3`, `Mod2/NumLock`) for virtual behavior can conflict with existing mappings; 8-level behavior is easy to mis-handle in tooling.
- **Study notes:** Test both lock and lock-cancel variants with real NumLock state transitions; confirm modifiers and LEDs/state are coherent across press sequences.

