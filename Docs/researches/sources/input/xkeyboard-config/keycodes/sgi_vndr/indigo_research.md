# Research: sources/input/xkeyboard-config/keycodes/sgi_vndr/indigo

Source group: `group-022811-4f39217cd779`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/xkeyboard-config/keycodes/sgi_vndr/indigo`

**Purpose**
Defines SGI Indigo-family XKB keycode maps, with `pc101` as the default and `pc102` as a small variant.

**Important symbols/configuration**
- `default xkb_keycodes "pc101"` sets `minimum=8`, `maximum=255`.
- Core key name to numeric keycode mapping for alphanumeric block, modifiers, function row, navigation, and keypad.
- Aliases normalize legacy/common names:
  - `<AE00> -> <TLDE>`, `<AC00> -> <CAPS>`, `<AA00> -> <LCTL>`, `<AA01> -> <LALT>`, `<AA09>/<ALGR> -> <RALT>`, `<AA12> -> <RCTL>`.
- Indicators:
  - Virtual indicators 1–4 labeled `L1`..`L4`.
  - Real lock indicators: `Caps Lock`, `Num Lock`, `Scroll Lock`.
- `xkb_keycodes "pc102"` includes `sgi_vndr/indigo(pc101)` and adds `<LSGT>=118`.

**Dependencies**
- Internal variant dependency: `pc102` depends on `pc101` via `include`.
- Likely upstream dependency on XKB key name conventions (`<AE01>`, `<FK01>`, etc.).

**Integration role**
Acts as a baseline SGI vendor keycode definition for consumers that need Indigo-style physical-to-logical keycode mapping; also reused by other files (notably `iris`).

**Risks**
- Hardcoded numeric mappings are hardware-specific; wrong model selection causes widespread key misbinding.
- No dedicated Win/Menu keys in this map; modern key expectations may be unmet.
- Aliases can hide real physical differences if downstream rules assume distinct source keys.

**Study notes**
- Track `include` inheritance paths when debugging effective mappings.
- Validate how indicator names are consumed by higher-level compat/symbol files and tooling.

---

## FILE: `sources/input/xkeyboard-config/keycodes/sgi_vndr/indy`

**Purpose**
Primary SGI Indy-family keycode definitions with multiple keyboard variants (`pc101/102/104/105`, `jp106`) plus optional hidden partial overlays.

**Important symbols/configuration**
- `default xkb_keycodes "universal"`:
  - Includes `sgi_vndr/indy(pc105)`.
  - Declares `alternate <BKSL>` values `91`, `100`, `101` (multiple possible scan positions for backslash key).
- `pc101`:
  - Full base map (`minimum=8`, `maximum=255`) with SGI-specific numeric assignments.
  - Standard alias block (`AE00/AC00/AA*`, `ALGR`).
  - Indicators (`L1`..`L4`, Caps/Num/Scroll).
- `pc102`:
  - Sets `<BKSL>=91`, `<LSGT>=27`, then `augment "sgi_vndr/indy(pc101)"`.
- `pc104`:
  - `include` of `pc101` plus `<LWIN>=147`, `<RWIN>=148`, `<MENU>=149`.
- `pc105`:
  - Sets `<LSGT>=27`, `augment` of `pc104`.
- `jp106`:
  - Adds JP-specific keys `<HZTG>`, `<AB11>`, `<AC12>`, `<NFER>`, `<XFER>`, `<HKTG>`.
  - Aliases `<TLDE>/<AE00>` to `<HZTG>`, `<AE13>` to `<BKSL>`.
  - `augment "sgi_vndr/indy(pc101)"`.
- Hidden partials:
  - `overlayKeypad`: virtual keypad keycodes (`<KO*>`, `<KODL>`).
  - `shiftLock`: repurposes indicator 5 label to `"Shift Lock"`.

**Dependencies**
- Heavy internal composition via `include` and `augment` across variants.
- `universal` depends on `pc105`; `pc105` on `pc104`; `pc104` on `pc101`.
- Hidden partials are inert unless explicitly combined by downstream layouts/rules.

**Integration role**
This is the central SGI Indy keycode hub: baseline plus regional (JP), ISO (`pc102/105`), and modern-keyboard (`pc104`) extensions, enabling model-specific assembly without duplicating the full map each time.

**Risks**
- `alternate <BKSL>` introduces ambiguity; downstream components must correctly resolve alternates.
- Mixing `include` and `augment` can create order-sensitive overrides that are easy to misread.
- JP aliases (`TLDE`→`HZTG`) can surprise layers expecting US tilde semantics on `<TLDE>`.
- Hidden overlay keycodes may conflict conceptually with physical keys if consumers misunderstand they are virtual/overlay-oriented.

**Study notes**
- Confirm exact `augment` precedence versus existing assignments when auditing effective keymaps.
- Build a small inheritance graph for `pc101→pc104→pc105` and `pc101→pc102/jp106` to reduce debugging time.
- Treat `overlayKeypad` as capability scaffolding, not a default active map.

---

## FILE: `sources/input/xkeyboard-config/keycodes/sgi_vndr/iris`

**Purpose**
Provides an Iris-specific keycodes entry by reusing Indigo mappings.

**Important symbols/configuration**
- `default xkb_keycodes "iris"` includes `sgi_vndr/indigo(pc101)`.
- Re-declares indicators 1–7 (`L1`..`L4`, Caps/Num/Scroll).

**Dependencies**
- Direct dependency on `sgi_vndr/indigo(pc101)` for actual keycode mappings.

**Integration role**
Thin compatibility wrapper: exposes an `iris`-named keycodes target while inheriting Indigo’s full base map.

**Risks**
- Any changes in Indigo `pc101` propagate to Iris automatically.
- Indicator redefinition duplication may obscure where effective indicator labels originate during maintenance.

**Study notes**
- When troubleshooting Iris behavior, inspect Indigo first; this file mainly names and lightly annotates the inherited map.

