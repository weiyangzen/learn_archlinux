# Research: sources/input/xkeyboard-config/symbols/macintosh_vndr/apple

Source group: `group-022865-3ae55e1c2c5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/xkeyboard-config/symbols/macintosh_vndr/apple`
- **Purpose:** Base Apple-vendor hardware adaptations (extended Apple keys, laptop quirks, aluminium keyboards, JP physical key fixes).
- **Important symbols/config:** `extended`, `laptop`, `laptop_bad_switch` (compat alias), `alukbd`, `alupckeys`, `jp_oadg109a`, `jp_pc106`; notable remaps for `<NMLK> -> Clear`, `<BKSP> -> BackSpace/Delete`, `<KPEN> -> ISO_Level3_Shift`, F13–F19 handling, and VT switching via 4th level on F-keys.
- **Dependencies:** `include "pc"`, self-include `macintosh_vndr/apple(extended)`, XKB key types (`FOUR_LEVEL_X`, `PC_ALT_LEVEL2`, `PC_CONTROL_LEVEL2`), modifier map `Mod5`.
- **Integration role:** Hardware-centric foundation used by Apple-specific layouts and options where raw scancodes differ from PC expectations.
- **Risks:** Comments flag unresolved kernel/X server behavior (Menu key, F13–F15 scan path); heavy `replace/override` may conflict with downstream layouts.
- **Study notes:** Distinguish `replace` vs `override`; verify which variants are actively referenced by rules files and whether historical bug comments are still relevant on modern kernels.

## `sources/input/xkeyboard-config/symbols/macintosh_vndr/ch`
- **Purpose:** Swiss Macintosh layout family (German/French variants and no-deadkeys naming variant).
- **Important symbols/config:** `extended` defines dense 3rd/4th-level symbol map; `de` aliases `extended`; `fr` overrides a few keys (`<AD11>`, `<AC10>`, `<AC11>`); `nodeadkeys` currently includes `fr` mainly for naming consistency.
- **Dependencies:** `include "kpdl(comma)"`, `include "level3(ralt_switch)"`, and internal include chaining.
- **Integration role:** Locale-specific Apple map for Switzerland, preserving Mac glyph behavior beyond standard PC Swiss layouts.
- **Risks:** Some comments indicate uncertain mappings; `nodeadkeys` does not explicitly strip dead keys everywhere, so behavior depends on inherited map details.
- **Study notes:** Check actual dead-key output in `nodeadkeys`; review rare symbols (`U1E9E`, ligature-related comments) for toolkit/font compatibility.

## `sources/input/xkeyboard-config/symbols/macintosh_vndr/de`
- **Purpose:** German Macintosh layouts with default, Sun-deadkeys, and no-deadkeys variants.
- **Important symbols/config:** `basic` starts from `latin` and customizes key rows; `Sundeadkeys/sundeadkeys` introduce Sun-style dead keys; `nodeadkeys` converts dead keys to spacing chars.
- **Dependencies:** `include "latin"`, `include "kpdl(comma)"`, `include "level3(ralt_switch)"`, internal variant includes.
- **Integration role:** Canonical German Apple layout branch and pattern for deadkey variant layering.
- **Risks:** Nontrivial 3rd/4th-level mappings can diverge from user expectations; duplicate naming (`Sundeadkeys` and lowercase alias) must stay consistent.
- **Study notes:** Validate dead-key transforms across compose-aware and non-compose apps; compare to non-Mac `de` for regressions.

## `sources/input/xkeyboard-config/symbols/macintosh_vndr/dk`
- **Purpose:** Danish Macintosh layout with deadkey, no-deadkeys, and MacBook Pro-specific variant.
- **Important symbols/config:** `basic` defines Danish symbols plus many ISO-8859-1-related levels; `nodeadkeys` replaces `<AE12>`/`<AD12>` dead keys; `macbookpro` changes Level3 switch and remaps `<BKSL>`/`<TLDE>`.
- **Dependencies:** `include "latin"`, `include "eurosign(e)"`, `include "level3(ralt_switch)"`, and `include "level3(win_switch)"` in `macbookpro`.
- **Integration role:** Apple DK baseline plus laptop-model ergonomic workaround variant.
- **Risks:** `macbookpro` switching from `ralt_switch` to `win_switch` changes modifier ergonomics and may surprise users/scripts.
- **Study notes:** Confirm which physical MacBook generations need `macbookpro`; test AltGr accessibility for symbols moved to 3rd/4th levels.

## `sources/input/xkeyboard-config/symbols/macintosh_vndr/fi`
- **Purpose:** Finnish Macintosh naming wrappers.
- **Important symbols/config:** `basic` and `nodeadkeys` both include Swedish base for consistent naming, then set Finnish layout names.
- **Dependencies:** `include "macintosh_vndr/se(basic)"`.
- **Integration role:** Minimal indirection so FI variants exist without duplicating SE mapping logic.
- **Risks:** FI-specific divergences cannot exist unless SE base is adjusted or FI file is expanded.
- **Study notes:** Verify whether modern FI Mac layout differs from SE enough to justify dedicated overrides.

## `sources/input/xkeyboard-config/symbols/macintosh_vndr/fr`
- **Purpose:** Detailed French Macintosh extended mapping and no-deadkeys variant.
- **Important symbols/config:** `extended` has extensive 4-level mapping including typography/math symbols; `nodeadkeys` overrides key dead behavior on select keys (`<AE01>`, `<AD11>`, `<BKSL>`, `<AB06>`).
- **Dependencies:** `include "level3(ralt_switch)"`, internal include to `extended`.
- **Integration role:** High-fidelity Mac FR behavior emulation under XKB, including many niche symbols.
- **Risks:** Historical comments note uncertainty/missing symbols (`VoidSymbol`, Apple logo); uncommon keysyms may render inconsistently.
- **Study notes:** Audit Unicode keysyms and legacy comments; test in UTF-8 apps and terminal/input-method contexts.

## `sources/input/xkeyboard-config/symbols/macintosh_vndr/gb`
- **Purpose:** UK Macintosh variant derived from Apple US ISO with minimal overrides.
- **Important symbols/config:** Includes `macintosh_vndr/us(applealu_iso)` then remaps `<AE02>` and `<AE03>` for `@`, `£`, and `#`.
- **Dependencies:** `include "macintosh_vndr/us(applealu_iso)"`, `include "level3(ralt_switch)"`.
- **Integration role:** Thin delta layer for UK legend behavior on Apple ISO hardware.
- **Risks:** Very small override surface means any upstream US Apple ISO change directly alters GB behavior.
- **Study notes:** Track upstream `us(applealu_iso)` changes when debugging UK regressions.

## `sources/input/xkeyboard-config/symbols/macintosh_vndr/is`
- **Purpose:** Icelandic Macintosh map modeled from observed Mac OS behavior, with extensive Unicode keysyms.
- **Important symbols/config:** `basic` defines many `Uxxxx` symbols, private-use Apple logo `UF8FF`, and dead-key placements; `nodeadkeys` is mostly naming include.
- **Dependencies:** `include "level3(ralt_switch)"`, internal include for `nodeadkeys`.
- **Integration role:** Preserves Apple-specific Icelandic glyph access not covered by simpler Latin templates.
- **Risks:** Use of private-use and rare Unicode keysyms can be toolkit/font dependent; `nodeadkeys` may not fully neutralize dead keys.
- **Study notes:** Validate symbol availability in libxkbcommon/X11 stacks; verify expected output for `Uxxxx` entries in modern environments.

## `sources/input/xkeyboard-config/symbols/macintosh_vndr/it`
- **Purpose:** Italian Macintosh extended layout.
- **Important symbols/config:** Full custom alphanumeric mapping with 3rd/4th-level accents/symbols; includes keypad decimal dot and right-alt level3 switch.
- **Dependencies:** `include "kpdl(dot)"`, `include "level3(ralt_switch)"`.
- **Integration role:** Locale-specific Apple map tuned to Italian legend/order and Mac symbol behavior.
- **Risks:** No explicit `nodeadkeys`/sun variants here, so consumers needing alternate deadkey behavior must rely on external options.
- **Study notes:** Check uncommon uppercase special mappings and repeated symbols for intentionality vs legacy drift.

## `sources/input/xkeyboard-config/symbols/macintosh_vndr/jp`
- **Purpose:** Japanese Apple Aluminium mappings for US-style and kana-style variants.
- **Important symbols/config:** `usmac` includes `jp(common)` and remaps keypad comma/yen/underscore/caps behavior; `mac` includes `jp(kana)` and enforces `Caps_Lock`.
- **Dependencies:** `include "jp(common)"`, `include "jp(kana)"`.
- **Integration role:** Bridges Apple JIS physical keyboard specifics to existing JP common/kana logic.
- **Risks:** `replace` on core keys (`<AE10>`, `<AB11>`, `<CAPS>`) can conflict with user expectations or option overlays.
- **Study notes:** Test with IME workflows (EISU/KANA keys) and confirm keypad/comma behavior in numeric contexts.

## `sources/input/xkeyboard-config/symbols/macintosh_vndr/latam`
- **Purpose:** Latin American Spanish Macintosh layout.
- **Important symbols/config:** Starts from `latin` and remaps symbol/number rows, punctuation keys, and `ñ` position (`<AC10>`).
- **Dependencies:** `include "latin"`, `include "level3(ralt_switch)"`.
- **Integration role:** Regional Apple adaptation for LATAM Spanish symbol conventions.
- **Risks:** Mixed bracket/brace assignments on `<TLDE>`/`<LSGT>` and dead-key positions can diverge from non-Mac LATAM muscle memory.
- **Study notes:** Verify consistency with current Apple LATAM hardware legends and expected AltGr output.

## `sources/input/xkeyboard-config/symbols/macintosh_vndr/nl`
- **Purpose:** Dutch Macintosh base layout.
- **Important symbols/config:** Minimal variant: inherits `latin`, sets Dutch name, enables right-alt level3 switch.
- **Dependencies:** `include "latin"`, `include "level3(ralt_switch)"`.
- **Integration role:** Naming/selection target for Dutch Mac users without separate key remap table.
- **Risks:** No Dutch-specific overrides means behavior is only as Dutch-accurate as `latin` base.
- **Study notes:** Confirm whether Dutch Mac users require additional symbol overrides not represented here.

## `sources/input/xkeyboard-config/symbols/macintosh_vndr/no`
- **Purpose:** Norwegian Macintosh layout with no-deadkeys variant.
- **Important symbols/config:** `basic` customizes Nordic letters and symbol rows; `nodeadkeys` replaces dead outputs on `<AE12>` and `<AD12>`.
- **Dependencies:** `include "latin"`, `include "eurosign(e)"`, `include "level3(ralt_switch)"`, internal include.
- **Integration role:** Core NO Apple mapping plus practical non-dead-key derivative.
- **Risks:** Some 3rd/4th-level duplicates and symbol reuse may obscure intent; dead-key removal is partial to selected keys.
- **Study notes:** Test text-entry workflows requiring `å/æ/ø` plus programming symbols to catch ergonomic conflicts.

## `sources/input/xkeyboard-config/symbols/macintosh_vndr/pt`
- **Purpose:** Portuguese Macintosh layout with Sun deadkeys and no-deadkeys variants.
- **Important symbols/config:** `basic` from `latin` with PT-specific punctuation/diacritics; `Sundeadkeys/sundeadkeys` alias pair; `nodeadkeys` converts dead keys to spacing equivalents.
- **Dependencies:** `include "latin"`, `include "eurosign(e)"`, `include "level3(ralt_switch)"`, internal includes.
- **Integration role:** Maintains PT Apple mapping while offering compatibility variants for different deadkey preferences.
- **Risks:** Variant naming duplication (`Sundeadkeys` + lowercase alias) requires consistent maintenance; deadkey semantics differ across apps.
- **Study notes:** Validate `AC12` usage (`\`/`|`) on real ISO PT Mac hardware, since physical key availability can vary.

## `sources/input/xkeyboard-config/symbols/macintosh_vndr/se`
- **Purpose:** Swedish Macintosh layout with no-deadkeys named variant.
- **Important symbols/config:** `basic` from `latin`, extensive Nordic/symbol row overrides, keypad comma, euro sign include, level3 on right-alt; `nodeadkeys` currently include-only rename.
- **Dependencies:** `include "latin"`, `include "kpdl(comma)"`, `include "eurosign(e)"`, `include "level3(ralt_switch)"`.
- **Integration role:** Primary Swedish Apple map and base reused by Finnish wrapper.
- **Risks:** `nodeadkeys` does not explicitly rewrite dead keys, so naming may overpromise behavior depending on inherited keys.
- **Study notes:** Cross-check `nodeadkeys` actual runtime behavior and its downstream impact on `fi` variants.

## `sources/input/xkeyboard-config/symbols/macintosh_vndr/us`
- **Purpose:** US Macintosh base and Apple aluminium ISO tweak.
- **Important symbols/config:** `extended` simply includes generic `us`; `applealu_iso` adds Apple ISO-specific `<TLDE>` and `<LSGT>` mappings and naming.
- **Dependencies:** `include "us"`, internal include of `extended`.
- **Integration role:** Shared foundation for other Apple locale variants (notably `gb`) needing US/ISO Apple physical key positions.
- **Risks:** Minimal file means most behavior is inherited; upstream `us` changes propagate broadly.
- **Study notes:** Treat this as a structural anchor file; key debugging often requires inspecting inherited `us` symbols and downstream overrides.

