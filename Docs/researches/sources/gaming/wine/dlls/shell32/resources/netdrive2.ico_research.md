# Research: sources/gaming/wine/dlls/shell32/resources/netdrive2.ico

Source group: `group-019453-9bc85cca4192`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/shell32/resources/mydocs.ico`
- **Purpose:** Windows `.ico` asset for Shell32 “My Documents” icon, packaged for multiple resolutions/color depths.
- **Important symbols/configuration:** ICO directory includes multiple image entries (16x16, 32x32, 48x48, 256x256) across 4-bit, 8-bit, and 32-bit variants; dump shows embedded PNG chunk for 256x256 (`IHDR 256x256`, RGBA) with metadata timestamp `2018-04-20T16:36:32+02:00`.
- **Dependencies:** Consumed by Windows/Wine icon loading APIs; coupled to resource scripts/build steps in `dlls/shell32/resources`.
- **Integration role:** Runtime-ready binary icon used directly by shell UI when icon resources are requested.
- **Risks:** Binary is hard to diff/review; easy for `.ico` to drift from `.svg` source; palette/alpha variants can cause inconsistent rendering on legacy paths.
- **Study notes:** Treat as generated/binary artifact; validate with `icotool`/`identify` if editing pipeline changes.

### FILE: `sources/gaming/wine/dlls/shell32/resources/mydocs.svg`
- **Purpose:** Authoring/source file for the “My Documents” icon set.
- **Important symbols/configuration:** Heavy `<defs>` block of gradients (`linearGradient*`, `radialGradient*`), named icon placeholders like `icon:16-4`, `icon:16-8`, `icon:16-32`, `icon:32-32`, `icon:48-32`, `icon:256-32`; contains both embedded base64 PNG previews and vector groups (`g3491`, `g3133`, `g1253`).
- **Dependencies:** Inkscape-oriented SVG (Inkscape and Sodipodi namespaces/metadata); build tooling likely rasterizes specific IDs/regions into `.ico`.
- **Integration role:** Canonical editable design source feeding multi-resolution icon generation.
- **Risks:** Large duplicated gradient definitions and repeated geometry increase maintenance cost; mixed raster+vector content can make output nondeterministic across renderers.
- **Study notes:** Keep ID naming stable (`icon:<size>-<bpp>`) since build scripts often key off these names.

### FILE: `sources/gaming/wine/dlls/shell32/resources/netdrive.ico`
- **Purpose:** Binary `.ico` for “network drive” shell icon, multi-size/multi-depth.
- **Important symbols/configuration:** Same multi-entry ICO pattern (16/32/48/256 sizes; 4/8/32-bit variants); includes embedded 256x256 PNG with timestamp `2018-04-20T16:48:52+02:00`.
- **Dependencies:** Loaded by shell resource subsystem; tied to Shell32 resource mapping.
- **Integration role:** Runtime icon payload used by Explorer-like surfaces and file dialogs in Wine.
- **Risks:** Manual binary edits are error-prone; mismatches with `netdrive.svg` are easy to introduce; legacy low-bit entries may visually diverge from RGBA master.
- **Study notes:** Verify all directory offsets/sizes after regeneration; broken ICO tables fail silently on some loaders.

### FILE: `sources/gaming/wine/dlls/shell32/resources/netdrive.svg`
- **Purpose:** Editable source SVG for “network drive” icon family.
- **Important symbols/configuration:** Extensive gradient library in `<defs>`; named icon slots (`icon:16-*`, `icon:32-*`, `icon:48-*`, `icon:256-32`); main artwork groups (`g3311`, `g3749`, plus scaled `g1074`) combine chassis/drive body and overlay indicator.
- **Dependencies:** Inkscape-authored SVG with renderer-specific metadata; likely consumed by icon export scripts during resource build/update.
- **Integration role:** Design-time source from which `.ico` variants are produced and kept consistent.
- **Risks:** Redundant groups at different scales can drift visually; embedded PNG snippets and vector paths together increase complexity.
- **Study notes:** If updating styling, change shared gradients first, then verify all size groups render consistently.

### FILE: `sources/gaming/wine/dlls/shell32/resources/netdrive2.ico`
- **Purpose:** Second network-drive icon variant (`netdrive2`) as a compiled `.ico`.
- **Important symbols/configuration:** Same ICO multi-resolution structure (16/32/48/256 with 4/8/32-bit entries); embedded PNG metadata timestamp `2018-04-20T17:10:26+02:00`.
- **Dependencies:** Shell32 resource consumers expecting alternate network-drive visual state/variant.
- **Integration role:** Runtime alternative icon alongside `netdrive.ico`, likely selected by different resource IDs or shell states.
- **Risks:** Variant parity risk (one icon updated, the other not); binary-only review makes semantic differences hard to audit.
- **Study notes:** Compare extracted frames against `netdrive.ico` during regressions to catch accidental variant collapse or palette/alpha corruption.

