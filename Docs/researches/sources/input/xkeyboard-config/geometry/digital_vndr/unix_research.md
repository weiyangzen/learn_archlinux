# Research: sources/input/xkeyboard-config/geometry/digital_vndr/unix

Source group: `group-022807-204bef42bf00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/xkeyboard-config/geometry/digital_vndr/lk`

**Purpose**
Defines XKB geometry models for DEC LK-family keyboards (`lk201`, `lk401`, `lk450`, `lk401bj`, `lk401jj`), including physical key placement, keycap shapes, and LED/label panels.

**Important symbols/configuration**
- Shared geometric primitives: `NORM`, `RTRN`, `LONG`, `TALL`, `MED`, `CAPS`, `SPCE`, `LEDS`, `LED`; `lk401jj` adds `LONG1`, `MED1`, `CTRL`.
- Core sections across models: `Function`, `Editing`, `Keypad`, `Alpha`, plus indicator sections.
- Model differences:
  - `lk201`: larger canvas (`530x170`), includes 4 indicators (`Scroll Lock`, `Caps Lock`, `Compose`, `Wait`).
  - `lk401` and `lk450`: effectively same geometry in this file; PC-style modifier row with `LCMP/LALT/SPCE/RALT/RCMP`.
  - `lk401bj`: similar to `lk401`, but keypad top row uses `<PF1>..<PF4>` (not `<KPF1>..<KPF4>`), and slightly different LED block dimensions/label offsets.
  - `lk401jj`: Japanese variant with extra IME keys (`MUHE`, `KANJ`, `HIRA`), different alpha row composition, compacted spacebar cluster, resized canvas (`460x180`).

**Dependencies**
- XKB geometry grammar and symbol names (`<AE01>`, `<FK01>`, etc.) must match keycodes/symbol maps defined elsewhere.
- Indicator names (`Caps Lock`, `Scroll Lock`, etc.) rely on server/client LED binding conventions.

**Integration role**
- Acts as vendor/model geometry backend used when a layout selects these DEC geometries.
- Decouples physical drawing/placement from logical key symbol mappings.

**Risks**
- Key name mismatches (e.g., `<KPF1>` vs `<PF1>`) can break rendering or key mapping expectations.
- `lk401` and `lk450` duplication may drift if only one is updated.
- Hard-coded pixel offsets are brittle; small edits can visually misalign sections/labels.

**Study notes**
- Compare `lk401` vs `lk401bj` to understand DEC VT/terminal keypad naming conventions.
- `lk401jj` is the best reference for how XKB geometry represents JP IME-specific keys in an otherwise shared template.

---

### `sources/input/xkeyboard-config/geometry/digital_vndr/pc`

**Purpose**
Provides DEC-branded PC keyboard geometries by composing reusable partials plus specific model overlays (`pc101`, `pc102`, `pcxaj`).

**Important symbols/configuration**
- Reusable partials:
  - `partial xkb_geometry "common"`: baseline chassis, `Function/Editing/Keypad` blocks, standard shapes.
  - `partial xkb_geometry "leds_on_keys"`: lock LEDs positioned near functional key areas.
  - `partial xkb_geometry "leds_alone"`: standalone LED panel + labels.
- Concrete models include `digital_vndr/pc(common)` and then define `Alpha` + shape overrides.
- Model distinctions:
  - `pc101`: ANSI-like return/backslash arrangement.
  - `pc102`: ISO-like tall/L-shaped return and extra key in left shift region.
  - `pcxaj`: Japanese PC variant with `MUHE/KANJ/HIRA`, shorter `SPCE`, different `RTRN/RTSH`.

**Dependencies**
- `include "digital_vndr/pc(common)"` uses XKB include resolution.
- Depends on valid key identifiers from keycodes/symbol maps (`<PRSC>`, `<NMLK>`, `<MUHE>`, etc.).
- LED names require matching indicator semantics in higher layers.

**Integration role**
- Implements a compositional geometry pattern: common vendor frame + country/layout-specific alpha block.
- Enables consistent DEC branding (`LogoPanel`) while adapting ANSI/ISO/JP physical layouts.

**Risks**
- Partials `leds_on_keys` / `leds_alone` are defined but not directly included by shown concrete geometries; usage depends on external composition and may be overlooked.
- Shape overrides must stay aligned with alpha row key counts; small key list edits can cascade into visual overlap.
- Ambiguity between keypad enter/plus column shaping (`KPAD`) can cause misrender if reused incorrectly.

**Study notes**
- This file is a good template for refactoring repetitive geometry into partials.
- Track how logical standards (101/102/JP) map to physical differences mostly via `RTRN`, shift widths, and bottom-row modifiers.

---

### `sources/input/xkeyboard-config/geometry/digital_vndr/unix`

**Purpose**
Defines DEC Unix workstation keyboard geometries: a primary `unix` model and compact Japanese `lk421jj`.

**Important symbols/configuration**
- `unix`:
  - Compact board (`340x160`) with function row that includes arrows inline after `FK10`.
  - Extended alpha block with custom shapes (`AE00`, `BKSP`, `TABK`, `CTRL`, `RTRN`, `SHFT`, `MODK`, `SPCE`).
  - Special visual element: `solid "ExtendKey"` + `ExtendLabel` text, indicating non-standard extra key area.
- `lk421jj`:
  - JP-centric compact layout (`315x170`) with IME keys and extended bottom row (`AA00`, `MUHE`, `KANJ`, `HIRA`).
  - Separate mini `Editing` arrow cluster and LED panel.

**Dependencies**
- Same XKB key-name ecosystem dependencies as other files.
- `AA00` and IME key identifiers must exist in corresponding keycode/symbol definitions.

**Integration role**
- Supplies non-PC DEC Unix form factors, especially for historical workstation/terminal-style keyboards.
- Complements `pc` and `lk` files by covering smaller and JP-specialized Unix hardware geometries.

**Risks**
- Rare key identifiers (`AA00`, `AB00` placement quirks, `ExtendKey`) may be under-tested in modern stacks.
- Dense compact layouts are sensitive to offset errors; text labels can overlap keys if geometry is tweaked.
- Mixed arrow-key placement conventions could confuse consumers assuming PC-like block separation.

**Study notes**
- `unix` model is useful for understanding legacy non-PC physical conventions in XKB.
- `lk421jj` can be compared with `lk401jj` to study how JP support is adapted across different keyboard footprints.

