# Research: sources/input/xkeyboard-config/keycodes/digital_vndr/lk

Source group: `group-022810-32d1290f426a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/xkeyboard-config/keycodes/digital_vndr/lk`

**Purpose**
- Defines XKB keycode maps for DEC LK-family keyboards (`lk201`, `lk401`, `lk421`, `lk44x` and JP variants), with a shared base (`lk_common`) and incremental overrides.

**Important symbols/configuration**
- Core base: `xkb_keycodes "lk_common"` sets function, arrows, keypad, alphanumeric, modifiers, `<LDM>=255`, and `alias <TLDE> = <AE00>`.
- Variant layering via `include`:
  - `lkx01` extends `lk_common` with extra function/editing keys and compose key (`<LCMP>`).
  - `lk201`, `lk401` add indicator mappings (`Wait`, `Compose`, `Caps Lock`, `Scroll Lock`).
  - `lk421` adds `<LALT>`, `<RALT>`, `<RCMP>`.
  - `lk44x` is a PC-like layout branch (adds `<ESC>`, print/scroll/pause, nav cluster, numpad ops, right control).
  - `lk443` vs `lk444` differ in `<BKSL>/<AC12>` placement and indicators.
- Locale variants:
  - `lk421aj` adds `<AB11>`.
  - `lk421jj`, `lk401bj`, `lk401jj` add Japanese IME keys (`<MUHE>`, `<KANJ>`, `<HIRA>`) and/or `<AB11>`.

**Dependencies**
- Internal dependency chain is entirely `include "digital_vndr/lk(...)"`; each symbol set depends on prior block correctness.
- Uses XKB key name conventions (`<AE##>`, `<AD##>`, etc.) and indicator slots by numeric index.

**Integration role**
- Serves as hardware-specific keycode backend in xkeyboard-config for legacy DEC LK keyboards; higher-level symbols/types files rely on these keycode names being present and stable.

**Risks**
- Numeric keycode collisions or mistaken overrides are easy to introduce because variants are incremental and dense.
- Legacy aliasing (`<TLDE>` to `<AE00>`) can mask assumptions in old layouts.
- Indicator numbering is reused with different semantic sets across variants (`Wait/Compose` vs `Num Lock`), which can confuse downstream expectations.

**Study notes**
- Read this as an inheritance graph first (`lk_common` → `lkx01`/`lk44x` → concrete models).
- Pay special attention to the model comments near the JP variants; they document intended hardware mapping combos better than the code blocks alone.

## FILE: `sources/input/xkeyboard-config/keycodes/digital_vndr/pc`

**Purpose**
- Defines XKB keycode maps for DEC PC-compatible keyboards (`pc101/102/104`) plus DEC-branded LK-on-PC scan-code families (`lk411`, `lk450`, JP variants), centered on `pc_common`.

**Important symbols/configuration**
- Base: `xkb_keycodes "pc_common"` provides core function/editing/keypad/alphanumeric/modifier mappings and `<LDM>=255`.
- Standard PC branch:
  - `pc10x` adds top-row/system/nav keys, `<RCTL>`, alias `<TLDE>=<AE00>`, and indicators 3/4.
  - `pc101` and `pc102` differ mainly in `<BKSL>/<AC12>` placement; both define indicator 5 (`Num Lock`).
  - `pc104` extends `pc101` with `<LWIN>`, `<RWIN>`, `<MENU>`.
- DEC LK-on-PC branch:
  - `lk411_common` overlays DEC-style function/editing/compose assignments on top of `pc_common`, plus indicators and alias.
  - `lk411` adds `<BKSL>`, `lk450` adds indicator 1/2 (`Wait`/`Compose`).
- Japanese variants:
  - `pcxajaa` adds `<AB11>`, IME keys (`<MUHE>`, `<KANJ>`, `<HIRA>`), and sets indicator 5 to `"Group 2"`.
  - `lk411jj` adds JP keys and alternate `<BKSL>/<AB11>` positions.

**Dependencies**
- Internal `include "digital_vndr/pc(...)"` layering is the primary dependency.
- Relies on XKB indicator slot semantics and standardized key name tokens.

**Integration role**
- Provides keycode definitions bridging PC scan-code hardware and DEC-specific keyboard behavior so common symbol maps can target consistent key names across models.

**Risks**
- Reusing indicator index 5 for different meanings (`Num Lock` vs `Group 2`) may cause LED/state interpretation issues if consumers assume one meaning globally.
- Mixed PC and DEC semantics in one file raises maintenance risk when editing shared bases.
- JP variant key positions are highly model-specific; accidental reuse in non-JP contexts can break input method keys.

**Study notes**
- Separate mental models: `pc10x` lineage for generic PC, `lk411_common` lineage for DEC behavior on PC scan codes.
- When diffing variants, focus on small override sets (`<BKSL>`, `<AC12>`, IME keys, indicator labels); those are the behavior pivots.

