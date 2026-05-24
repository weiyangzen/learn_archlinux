# Research: sources/input/xkeyboard-config/geometry/sgi_vndr/indigo

Source group: `group-022808-da0e7f72e424`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/xkeyboard-config/geometry/sgi_vndr/O2`

- **Purpose**: Defines SGI O2 keyboard physical geometry for XKB, with three variants: `pc101` (default), `pc102`, and `jp106`.
- **Important symbols/config**:
  - Top-level geometries: `default xkb_geometry "pc101"`, plus `"pc102"` and `"jp106"`.
  - Core shapes: `EDGE`, `NORM`, `BKSP`, `TABK`, `RTRN`, `CAPS`, `LFSH/RTSH`, `MODK`, `SPCE`, `KPAD`, `KP0`, `LOGO`, `LED/LEDS`.
  - Sections: `Function`, `Alpha`, `Editing`, `Keypad`; plus indicator panel and SGI branding text/logo blocks.
  - Compatibility aliases: `alias <AC00> = <CAPS>;` and `alias <AA00> = <LCTL>;`.
- **Dependencies**:
  - XKB geometry grammar and canonical key identifiers (`<AE01>`, `<AD01>`, `<KP7>`, etc.).
  - Named colors/fonts (`grey20`, `green`, `helvetica`) and indicator names expected by XKB tooling.
- **Integration role**:
  - Provides vendor/model-specific key placement and outline metadata consumed by xkeyboard-config/X server for on-screen geometry and indicator mapping.
- **Risks**:
  - Layout is explicitly approximate (“adjusted by eye”), so physical fidelity is not guaranteed.
  - Typo-like indicator name in `pc101`: `"Scro llLock"` (embedded space) may break expected `"Scroll Lock"` matching.
  - High coordinate/manual duplication increases maintenance error risk across variants.
- **Study notes**:
  - `pc101` uses a distinctive non-rectangular `EDGE` outline and split `Silicon`/`Graphics` logo text.
  - `jp106` adds Japanese-specific keys (`<HZTG>`, `<NFER>`, `<XFER>`, `<HKTG>`, extra alpha keys) and tighter spacebar/modifier arrangement.

## `sources/input/xkeyboard-config/geometry/sgi_vndr/indigo`

- **Purpose**: SGI Indigo-family geometry definitions for `pc101` (default) and `pc102`.
- **Important symbols/config**:
  - Same structural pattern as O2/Indy: shared shape library, `Function/Alpha/Editing/Keypad`, LED panel, SGI logo text.
  - Board dimensions emphasize full-size chassis (`pc101` width/height `472x193`, `pc102` `470x193`).
  - `pc102` includes ISO-specific `<LSGT>` and L-shaped `RTRN` shape.
  - Same aliases: `<AC00>` to Caps, `<AA00>` to Left Ctrl.
- **Dependencies**:
  - XKB key symbol names and geometry parser; color/font tokens and logo asset name `"SGI"`.
- **Integration role**:
  - Vendor geometry backend for Indigo hardware naming path (`sgi_vndr/indigo`), selectable by model/rules in xkeyboard-config.
- **Risks**:
  - Extensive literal coordinates and repeated blocks are drift-prone.
  - Mixed property spelling in `pc102` logo text (`setWidth`) vs common `fontWidth` elsewhere may indicate portability/parser inconsistency risk.
  - Approximation disclaimer implies visual mismatch possible on real hardware.
- **Study notes**:
  - Very close to `indy` file structure/content; likely historical duplication by model naming rather than technical divergence.

## `sources/input/xkeyboard-config/geometry/sgi_vndr/indy`

- **Purpose**: SGI Indy geometry definitions for `pc101` (default), `pc102`, and `jp106`.
- **Important symbols/config**:
  - Same shape/section architecture as O2 and Indigo, with full LED/indicator panel and SGI branding.
  - Includes Japanese `jp106` variant with extra language keys and compact `SPCE` shape.
  - Uses same compatibility aliases for legacy keycode expectations.
- **Dependencies**:
  - XKB geometry/keycode ecosystem and named visual properties (colors, fonts, logo token).
- **Integration role**:
  - Model-specific geometry source for Indy platform under `sgi_vndr`, providing regional keyboard form factors in one file.
- **Risks**:
  - Large duplicated geometry blocks across files/variants raise copy-paste defect risk.
  - Same potential `setWidth` inconsistency in `pc102` logo text.
  - Hardcoded visual choices (`helvetica`, fixed LED coordinates) may render inconsistently across environments.
- **Study notes**:
  - Content is effectively parallel to `indigo`, but adds `jp106` here.
  - Practical maintenance strategy is diff-based auditing among `O2`, `indigo`, `indy` to catch unintended divergence.

