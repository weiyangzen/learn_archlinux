# Research: sources/input/xkeyboard-config/geometry/steelseries

Source group: `group-022806-8398c67259dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/xkeyboard-config/geometry/README`
- **Purpose:** Defines what an XKB `geometry` component is: physical keyboard layout metadata (not symbol mapping).
- **Key configuration points:** Geometry name + full geometry description; can also define key aliases and indicator symbolic names/presence.
- **Dependencies:** Works alongside `keycodes`, `symbols`, etc. in a full keyboard map.
- **Integration role:** Documentation contract for all files under `geometry/`.
- **Risk/study note:** Alias precedence matters: geometry-level key aliases override keycodes-level aliases.

### `sources/input/xkeyboard-config/geometry/amiga`
- **Purpose:** Amiga keyboard geometries for `usa1` (default) and `de`.
- **Important symbols/config:** Custom shapes (`RTRN`, `SPCE`, `KPEN`), sections (`Function`, `Alpha`, `Editing`, `Keypad`), per-row offsets/gaps.
- **Dependencies:** Standard XKB key identifiers (`<AE01>`, `<KP7>`, etc.); consumers must have matching keycodes.
- **Integration role:** Provides physical layouts for Amiga variants; `de` changes ISO-related keys (`<LSGT>`) and some key widths.
- **Risk/study note:** Subtle geometry differences (especially Enter/Shift shapes and row offsets) can break visual/key hit expectations if reused blindly.

### `sources/input/xkeyboard-config/geometry/ataritt`
- **Purpose:** Atari TT geometry for `us` (default) and `de`.
- **Important symbols/config:** Distinct short function-key shape (`FCTS`), unusual editing keys (`<HELP>`, `<UNDO>`), keypad and arrow clusters.
- **Dependencies:** Relies on non-PC legacy key names plus standard XKB alphanumeric IDs.
- **Integration role:** Encodes Atari-specific physical key arrangement and locale differences (`de` has `<LSGT>`/width changes).
- **Risk/study note:** Locale variant edits mostly via shape/row changes, so symbolic mapping must be verified separately.

### `sources/input/xkeyboard-config/geometry/chicony`
- **Purpose:** Geometry for Chicony KB-9820 infrared keyboard (86-key compact form).
- **Important symbols/config:** Rich chassis decoration (`EDGE`, `Mouse`, button solids/outlines), compact sections (`Function`, `Alpha`, `Control`, `Editing`, `Navigation`).
- **Dependencies:** Standard XKB key IDs plus vendor-specific keys like `<EASY>`.
- **Integration role:** Combines keyboard and built-in pointing-device visuals in one geometry.
- **Risk/study note:** Heavy use of decorative solids/outlines means rendering support differences can affect appearance more than function.

### `sources/input/xkeyboard-config/geometry/dell`
- **Purpose:** Multiple Dell families: desktop (`dell101`, `dell65x`), laptop (`dellm65`, `latitude`), with variant styling.
- **Important symbols/config:** LED panels/indicators, media keys (`<I2E>`, `<I30>`...), aliases (`<AC00>=<CAPS>`, `<AA00>=<LCTL>`), some highly custom outlines.
- **Dependencies:** Standard + vendor keycodes; some variants are standalone, some share near-duplicate structure.
- **Integration role:** Broad Dell hardware coverage from classic full-size to laptop-specific layouts.
- **Risk/study note:** `xkb_geometry "dell65" {}` is empty (placeholder-like); also contains TODO/commented uncertainty in `latitude`.

### `sources/input/xkeyboard-config/geometry/everex`
- **Purpose:** Everex STEPnote laptop geometry with integrated Fn keypad overlay behavior.
- **Important symbols/config:** Rich LED set (`Power`, `Battery`, `Suspend`, etc.), `overlay "KPAD"` maps alpha keys to keypad functions, `FakeKey` solid for visual balance.
- **Dependencies:** Requires consumers that understand overlays and indicator names.
- **Integration role:** Models compact laptop keyboard where numpad is logical (overlay) instead of dedicated keys.
- **Risk/study note:** Overlay-dependent usability: without proper overlay handling, keypad behavior/documentation diverges.

### `sources/input/xkeyboard-config/geometry/fujitsu`
- **Purpose:** Fujitsu large-format workstation layouts: English `138` and Japanese `140`.
- **Important symbols/config:** Extensive function ranges (`FK01`–`FK32`), many special/unknown keys (`UNK0`…`UNK8`), large keypad/edit sections.
- **Dependencies:** Depends on broad keycode coverage, including nonstandard legacy key names.
- **Integration role:** Captures enterprise/workstation-era keyboard matrices beyond typical PC-101/104.
- **Risk/study note:** Unknown key placeholders suggest incomplete semantic mapping; geometry may outlive accurate keycode semantics.

### `sources/input/xkeyboard-config/geometry/hhk`
- **Purpose:** Happy Hacking Keyboard geometry with DIP-switch variants (`win1..4`, `jp1..4`) built from shared `basic`.
- **Important symbols/config:** `include "hhk(basic)"`, variant-specific `Space` section remaps Alt/Win/Fn/NFER/XFER positions.
- **Dependencies:** Internal include dependency on hidden partial geometry `basic`.
- **Integration role:** Clean compositional model: one base geometry + minimal per-switch overrides.
- **Risk/study note:** Functional differences are concentrated in a small area (space row), easy to miss in downstream comparisons.

### `sources/input/xkeyboard-config/geometry/hp`
- **Purpose:** HP family coverage (`pc101`, `hil`, `omnibook`, `omnibook_intl`, `mini110`, `dv5`).
- **Important symbols/config:** Mix of desktop/laptop sections, indicators, pointing-stick solids, locale variants via includes (`omnibook_intl` includes `omnibook`).
- **Dependencies:** Standard XKB IDs + legacy HP-specific symbols in `hil`.
- **Integration role:** Acts as multi-era HP geometry catalog.
- **Risk/study note:** Style/measurement conventions vary widely between sub-geometries; avoid assuming shared scale or row spacing.

### `sources/input/xkeyboard-config/geometry/keytronic`
- **Purpose:** Approximate geometry for Key Tronic FlexPro.
- **Important symbols/config:** Split/oversized space (`LSPC`/`RSPC`), branding (`logo`, stylized text), LED panel, nonstandard function cluster layout.
- **Dependencies:** Uses standard IDs but with unusual physical composition.
- **Integration role:** Captures distinctive ergonomic-ish full-size board with custom branding elements.
- **Risk/study note:** Contains unusual repeated key identifiers in rows (e.g., duplicated `<LFSH>`/space key placements) that merit validation in geometry consumers.

### `sources/input/xkeyboard-config/geometry/kinesis`
- **Purpose:** Kinesis ergonomic split-bowl approximation.
- **Important symbols/config:** Left/right separated alpha/function/edit sections, angled thumb clusters, overlay keypad mappings, indicators (`Caps`, `NumLock`, `Overlay`).
- **Dependencies:** Requires overlay support and non-rectilinear section positioning (`angle` usage).
- **Integration role:** Models strong ergonomic departure from rectangular PC layouts.
- **Risk/study note:** Overlay mapping includes apparent duplicate target assignments (e.g., repeated source keys) that could create ambiguous expectations.

### `sources/input/xkeyboard-config/geometry/macintosh`
- **Purpose:** Apple keyboard geometries: `applepro`, `applealu_ansi`, `applealu_iso`, `applealu_jis`.
- **Important symbols/config:** Apple-specific keys (`SDDN`, `SDUP`, `SDNO`, `EJCT`, many `I###`), model-specific return/shift/control sizes, white-theme styling in aluminum variants.
- **Dependencies:** Standard XKB + Apple/media keycodes; locale/model-specific key matrices.
- **Integration role:** Canonical Apple desktop geometry coverage across ANSI/ISO/JIS.
- **Risk/study note:** Similar structure but subtly different key counts/shapes; mixing ANSI/ISO/JIS assumptions causes row/return misalignment.

### `sources/input/xkeyboard-config/geometry/microsoft`
- **Purpose:** Microsoft Natural family geometries (`natural`, `elite`) with split angled halves.
- **Important symbols/config:** Custom asymmetric left/right key shapes, curved/complex spacebar polygon, dedicated function clusters and LED indicators.
- **Dependencies:** Standard XKB key names; no include reuse between variants despite high similarity.
- **Integration role:** Represents ergonomic split full-size keyboards with model-specific refinements.
- **Risk/study note:** Angle/offset-heavy layout is sensitive to parser/renderer precision; `elite` tweaks are easy to overlook.

### `sources/input/xkeyboard-config/geometry/nec`
- **Purpose:** Generic NEC PC-98 geometry.
- **Important symbols/config:** PC98-specific key organization, special keys (`<NFER>`, `<XFER>`, `<ALGR>` usage), distinct editing/keypad blocks.
- **Dependencies:** Needs PC98-compatible keycode symbols in the stack.
- **Integration role:** Preserves non-PC/AT Japanese platform geometry conventions.
- **Risk/study note:** PC98 semantics differ from modern JP106; treating it as “just another JP layout” is incorrect.

### `sources/input/xkeyboard-config/geometry/northgate`
- **Purpose:** North Gate Omnikey 101 geometry.
- **Important symbols/config:** Classic full-size sections with bespoke return shape and dedicated LED/text panel.
- **Dependencies:** Standard 101-key IDs plus aliases for Caps/Ctrl compatibility.
- **Integration role:** Vendor-specific variant close to PC101 baseline, with tailored dimensions.
- **Risk/study note:** Minor width/offset differences can impact compatibility if downstream assumes `pc101` dimensions.

### `sources/input/xkeyboard-config/geometry/pc`
- **Purpose:** Core generic PC geometry set: `pc101/102/104/105`, plus regional/special variants (`jp106`, `abnt2`, `kr106`, `pc86`, `pc104alt`).
- **Important symbols/config:** Repeated canonical sections (`Function/Alpha/Editing/Keypad`), LED panels, aliases, locale-specific Enter/Shift/extra keys, Win/Menu presence by model.
- **Dependencies:** Central dependency for many rulesets; uses standard + regional keys (`MUHE`, `HENK`, `HNGL`, etc.).
- **Integration role:** Baseline geometry library for mainstream PC keyboards.
- **Risk/study note:** High duplication across variants invites drift/typos; locale-specific differences (especially ISO/JP/KR/ABNT) are subtle but behaviorally important.

### `sources/input/xkeyboard-config/geometry/sanwa`
- **Purpose:** Compact Sanwa SKB-KG3 geometry with dual-function overlays.
- **Important symbols/config:** `overlay "SCLK"` and `overlay "FN"` for repurposed keys, arrow/nav Fn layer, keypad-like overlay (`KO*` symbols) on alpha block.
- **Dependencies:** Requires overlay-aware consumers and keycodes for `KO*` names.
- **Integration role:** Documents a compact keyboard where function is layered rather than physically dedicated.
- **Risk/study note:** If overlay/keycode support is incomplete, many labeled secondary functions won’t materialize.

### `sources/input/xkeyboard-config/geometry/sony`
- **Purpose:** Sony NEWS NWS-5000 workstation keyboard geometry.
- **Important symbols/config:** Legacy workstation keys (`STOP`, `CUT`, `EXEC`, `HELP`, etc.), unusual keypad with directional keys integrated, custom function key widths.
- **Dependencies:** Depends on legacy/non-PC key symbols (`UNK0/UNK1` also present).
- **Integration role:** Preserves historical Sony workstation physical layout.
- **Risk/study note:** Presence of unknown/special key IDs indicates potential mapping gaps in modern stacks.

### `sources/input/xkeyboard-config/geometry/steelseries`
- **Purpose:** SteelSeries Apex 300 geometry extending PC104 with gaming/media macro keys.
- **Important symbols/config:** Added groups (`L1/L2`, `M1-M12`, `MX1-MX5`, arrow-adjacent keys), hardware `<FN>` replacement for `<RWIN>`, red color coding for extras.
- **Dependencies:** Comments explicitly note dependency on userspace tool/driver (`apexctl`/hwdb) for extra key initialization.
- **Integration role:** Bridges physical geometry with partially supported kernel input reality.
- **Risk/study note:** Geometry may expose keys unavailable without external setup; comment-described expected behavior may diverge from current drivers.

### `sources/input/xkeyboard-config/geometry/sun`
- **Purpose:** Sun Type6/Type7 family geometries (`t6`, `t6tuv`, `t6jp`, `t6unix`) plus wrapper aliases (`type6*`, `type7*`).
- **Important symbols/config:** Sun workstation command block (`STOP`, `AGAI`, `PROP`, etc.), media/power keys, shared LED cluster names, variant includes.
- **Dependencies:** Internal include chaining (`type6` -> `t6`, etc.) and Sun-specific key symbols.
- **Integration role:** Canonical Sun layout modeling with locale/environment variants.
- **Risk/study note:** Multiple near-identical variants differ by a few key placements/symbols; include indirection can hide those deltas.

### `sources/input/xkeyboard-config/geometry/teck`
- **Purpose:** Truly Ergonomic Keyboard models `teck227` and `teck229`.
- **Important symbols/config:** Many angled mini-sections for ergonomic columns, center vertical special keys, overlays (`FN`, `KPAD`, `MISC`), model-dependent bottom-row differences.
- **Dependencies:** Relies on nonstandard key IDs (`<RBSP>`, `<RSUP>`, `<LSUP>`, etc.) and overlay handling.
- **Integration role:** Captures columnar ergonomic hardware with layered numeric/function behavior.
- **Risk/study note:** Complex section decomposition and angles increase maintenance cost; 227 vs 229 diffs are small but meaningful.

### `sources/input/xkeyboard-config/geometry/thinkpad`
- **Purpose:** IBM ThinkPad geometry set with shared `common`, plus `us`, `intl`, and compact `60`.
- **Important symbols/config:** Strong reuse via `include "thinkpad(common)"`; trackpoint (`STIK`) visuals; laptop-specific function/edit/nav packing.
- **Dependencies:** Internal include hierarchy and laptop-specific key IDs (`I6A/I69`, media keys in `60`).
- **Integration role:** High-quality modular modeling of ThinkPad generations and locale differences.
- **Risk/study note:** `common` reuse is good, but per-variant return/shift details must be checked carefully in locale-specific debugging.

### `sources/input/xkeyboard-config/geometry/typematrix`
- **Purpose:** TypeMatrix EZ-Reach family (`tm2020`, `tm2030*` PS2/USB/modes), highly modular.
- **Important symbols/config:** Extensive include-based composition (`tm2030_shape`, mode-specific misc diode, USB func/alpha/ctrl blocks), Fn/layer semantics and model mode indicators.
- **Dependencies:** Heavy internal include graph and use of `I###` multimedia keys.
- **Integration role:** Demonstrates reusable geometry building blocks for many SKU/mode combinations.
- **Risk/study note:** Complex composition can obscure final effective layout; mode variants (`-102`, `-106`) should be validated as built artifacts.

### `sources/input/xkeyboard-config/geometry/winbook`
- **Purpose:** WinBook XP5 laptop geometry with integrated pointing stick/buttons and Fn numpad overlay.
- **Important symbols/config:** Compact rows, special shapes (`ONE`, `WIDE`, `WIDR`), `overlay "KPAD"` on alpha, decorative stick/button solids.
- **Dependencies:** Standard + laptop-specific keys (`FUNC`) and overlay behavior.
- **Integration role:** Represents older compact laptop where numpad is virtualized through overlay.
- **Risk/study note:** Apparent key-name irregularity (`<AEO1>` vs expected `<AE01>`) is worth verification; potential typo could affect mapping fidelity.

