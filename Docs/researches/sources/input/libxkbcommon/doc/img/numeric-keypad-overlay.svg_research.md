# Research: sources/input/libxkbcommon/doc/img/numeric-keypad-overlay.svg

Source group: `group-022730-b0867696a345`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/input/libxkbcommon/doc/img/numeric-keypad-overlay.svg](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/doc/img/numeric-keypad-overlay.svg)

- **Purpose**
  - Static documentation graphic showing a full keyboard with a **numeric keypad overlay** mapped onto alphanumeric keys (e.g., `AE07..AE10`, `AD07..AD10`, `AC07..AC10`, `AB07`, `AB09`, `AB10`).
  - Encodes both physical key geometry and logical keysyms per slot (`data-key-slot="1|2|3"`).

- **Important symbols/configuration**
  - `<style>` defines a theme system via CSS custom properties (`--overlay-color`, `--base-color`, `--label-color`, etc.).
  - `@font-face` embeds `IsoKeyCaps` as base64 WOFF2, enabling icon-like legends for system keys/arrows.
  - Reusable geometry in `<defs>` (`shape-NORM`, `shape-WIDE`, `shape-RTRN`, `shape-SPCE`, etc.) is instantiated via `<use>`.
  - Semantic metadata is rich: `data-key`, `data-keysym`, `data-row`, `data-doodad`, `data-key-slot`, and `<title>` per label.
  - Overlay behavior is visualized through class `overlay` (thicker stroke + overlay color) and overlay label class.

- **Dependencies**
  - No runtime code dependency; pure SVG/CSS asset.
  - Depends on SVG/CSS support in renderers and internal embedded font decoding.
  - Inkscape metadata (`sodipodi:*`, `inkscape:*`) indicates editing provenance, not runtime requirement.

- **Integration role**
  - Lives under `doc/img`, so it functions as a documentation artifact for keyboard/layout behavior in `libxkbcommon`.
  - Acts as a human-readable mapping reference between XKB key names (`AE07`, `KPDV`, etc.) and visible legend output.

- **Risks / maintenance concerns**
  - Large embedded font blob increases file size and makes diffs noisy.
  - Manual coordinate-based layout (`x`,`y`) is fragile for edits; easy to misalign keys/labels.
  - Contains many duplicated textual elements; consistency errors across slots are possible.
  - There appears to be a stray `&quot;` token after `<sodipodi:namedview ... />`, which may be harmless in tolerant renderers but is structurally suspicious XML/SVG content.

- **Study notes**
  - Good file for understanding how docs model **physical key shape vs logical symbol layers**.
  - `data-key-slot="3"` entries cleanly represent keypad-overlay symbols; follow these first when tracing the overlay concept.
  - `I472` (`Fn`) is present as a key with empty `data-keysym`, highlighting non-standard/non-XKB-symbol legend handling.

