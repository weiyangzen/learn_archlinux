# Research: sources/input/xkeyboard-config/symbols/digital_vndr/pc

Source group: `group-022861-9e2afe392eb7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/xkeyboard-config/symbols/digital_vndr/lk`

**Purpose**
Defines base symbol maps for DEC LK-family keyboards (`common`) and a specific LK401 variant (`lk401`), covering modifiers, function/editing clusters, arrows, and keypad behavior.

**Important symbols/configuration**
- `default xkb_symbols "common"` sets core modifier maps:
  - `Shift`, `Lock`, `Control`, `Mod1` (Alt/Meta), `Mod2` (Num_Lock), `Mod3` (Scroll_Lock).
- Notable key semantics:
  - `<FK11>` is dual-mapped as `[ Escape, F11 ]` (Escape on first level).
  - `<KPF1>` uses `type="SHIFT+ALT"` with second symbol `Pointer_EnableKeys`.
- `xkb_symbols "lk401"` includes `digital_vndr/lk(common)` then specializes:
  - `<RALT>` to `[ Alt_R, Meta_R ]`
  - `<LCMP>` and `<RCMP>` to `Multi_key` (compose keys).

**Dependencies**
- Internal dependency: `include "digital_vndr/lk(common)"` inside `lk401`.
- External XKB dependencies: key types (`SHIFT+ALT`) and symbols like `Pointer_EnableKeys`, `Multi_key` must exist in broader XKB symbol/type definitions.

**Integration role**
Acts as a reusable DEC LK baseline used by higher-level layouts needing LK keycode semantics; `lk401` is a concrete consumable variant.

**Risks**
- Modifier slot choices (`Mod2`/`Mod3`) can conflict with assumptions in desktop environments.
- Escape-on-`<FK11>` is non-PC-standard and may surprise tooling expecting dedicated Escape.
- Pointer key enable behavior on keypad may be unexpected if key types are altered globally.

**Study notes**
- Compare with `digital_vndr/vt(vt105)`; many clusters are structurally similar.
- Track historical DEC conventions: `Compose` on `<LCMP>/<RCMP>` and function-row Escape placement.

---

### FILE: `sources/input/xkeyboard-config/symbols/digital_vndr/pc`

**Purpose**
Provides DEC “Extended PC” symbol baselines: generic `pc` and a `pc104` extension for Windows-key-era hardware.

**Important symbols/configuration**
- `xkb_symbols "pc"`:
  - Modifier maps: `Mod3=Mode_switch`, `Mod4=Num_Lock`, `Mod5=Scroll_Lock`.
  - `<RALT>` defaults to `[ Mode_switch ]` (AltGr-style behavior).
  - `<PRSC>` uses `type="PC_ALT_LEVEL2"` for `[ Print, Sys_Req ]`.
  - `<PAUS>` uses `type="PC_CONTROL_LEVEL2"` for `[ Pause, Break ]`.
  - `<NMLK>` uses `SHIFT+ALT` with `Pointer_EnableKeys`.
  - Includes Lock-Down placeholder key `<LDM> -> NoSymbol`.
- `xkb_symbols "pc104"`:
  - `include "digital_vndr/pc(pc)"`
  - `replace <LALT>` to plain `Alt_L`
  - adds `<LWIN>=Meta_L`, `<RWIN>=Meta_R`, `<MENU>=Menu`.

**Dependencies**
- Internal: `pc104` depends on `pc`.
- External: relies on XKB types `PC_ALT_LEVEL2`, `PC_CONTROL_LEVEL2`, `SHIFT+ALT`, and keypad/navigation symbol names.

**Integration role**
Serves as the hardware-behavior layer for DEC PC-family layouts; language files (like `digital_vndr/us`) compose on top of this.

**Risks**
- `Mode_switch` on right Alt can break apps expecting literal `Alt_R`.
- Modifier placement (`Mod3/4/5`) differs from many modern defaults.
- `replace` vs `override` semantics matter; downstream includes can unintentionally undo intended behavior.

**Study notes**
- This file is the key “physical PC behavior” base; review before debugging DEC `pcxal` or `pc104` layout issues.
- Contrast `<BKSP>` second-level `Delete` with modern common layouts.

---

### FILE: `sources/input/xkeyboard-config/symbols/digital_vndr/us`

**Purpose**
Defines US alphanumeric symbol layer and composes it with DEC hardware profiles (`vt105`, `vt108`, `unix`, `pcxal*`, `pc104`).

**Important symbols/configuration**
- `xkb_symbols "us"`: core US key legends for alphanumeric rows (`AE*`, `AD*`, `AC*`, `AB*`).
- Variant composition patterns:
  - `vt105-tw`: `include us(us)` + `include vt(vt105)`, with `AE03` group override adding `sterling` in Group2 and explicit `<AB00>`.
  - `vt108-tw`: similar but with `vt(vt108)` and `replace <LCMP> -> Multi_key`.
  - `unix`: built from `vt108`, remaps `<AE00>` to `Escape` and `<AB00>` to grave/tilde for usability.
  - `pcxalga`: `include pc(pc)` + `include us(us)`, then `replace <RALT> -> [Alt_R, Meta_R]`.
  - `pc104`: `include pc(pc104)` + `include us(us)`, then `replace <RALT> -> [Alt_R]`.
- Aliases:
  - `vt105-dp`, `vt105`, `vt108-dp`, `vt108`, `pcxal`, `pcxalaa`, `pcxalfa`, `pcxalka`, `lk44x` point to base variants.

**Dependencies**
- Heavy include dependencies on:
  - `digital_vndr/vt(vt105|vt108)`
  - `digital_vndr/pc(pc|pc104)`
  - self-include reuse (`digital_vndr/us(...)`).
- Assumes XKB group semantics (`symbols[Group1]/[Group2]`) and symbol availability (`sterling`, `Multi_key`).

**Integration role**
This is the language layer that binds US legends to multiple DEC hardware families, acting as the primary user-facing entry point.

**Risks**
- Multi-level include/override chains can create hard-to-trace precedence bugs.
- Group2 sterling behavior depends on active group switching (`Mode_switch` path).
- `unix` Escape remap is intentional but nonstandard and may confuse users expecting grave on `<AE00>`.

**Study notes**
- Read variant inheritance top-down to understand final mappings.
- Distinguish `replace` and `override` usage: both are used intentionally for precedence control.

---

### FILE: `sources/input/xkeyboard-config/symbols/digital_vndr/vt`

**Purpose**
Defines DEC VT terminal keyboard symbol baselines: `vt105` and derived `vt108`.

**Important symbols/configuration**
- `xkb_symbols "vt105"`:
  - Modifier maps similar to LK/PC but with `Mod3=Mode_switch` and no Num/Scroll mod maps here.
  - `<BKSP>` mapped to `Delete` (terminal-style behavior).
  - `<FK11>` is `[ Escape, F11 ]`.
  - `<KPF1>` `SHIFT+ALT` enables `Pointer_EnableKeys`.
  - Includes terminal-specific editing keys (`Help`, `Find`, `Select`, `Do/Menu`).
  - `<LDM>` placeholder for lock-down modifier support.
- `xkb_symbols "vt108"`:
  - includes `vt105`
  - `replace <LCMP> -> Mode_switch`
  - adds `<LALT>` and `<RALT>` as Alt/Meta
  - `<RCMP> -> Multi_key`.

**Dependencies**
- Internal dependency: `vt108` includes `vt105`.
- External dependency on XKB type and symbol namespaces (`SHIFT+ALT`, `Pointer_EnableKeys`, `Multi_key`).

**Integration role**
Hardware behavior layer for VT terminal families; consumed by `digital_vndr/us` VT variants.

**Risks**
- Terminal-legacy choices (`Backspace` as `Delete`, Escape on `<FK11>`) may conflict with modern app expectations.
- `Mode_switch` placement changes between vt105/vt108 can alter group access behavior.
- Compose key placement (`<RCMP>`) may be unavailable on some physical keyboards/emulations.

**Study notes**
- Compare with `digital_vndr/lk` to see shared DEC conventions vs VT-specific differences.
- When debugging VT US layouts, inspect this file first, then `digital_vndr/us` overrides.

