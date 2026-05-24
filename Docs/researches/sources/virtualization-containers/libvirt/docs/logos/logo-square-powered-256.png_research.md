# Research: sources/virtualization-containers/libvirt/docs/logos/logo-square-powered-256.png

Source group: `group-029554-b5d0b64592ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/virtualization-containers/libvirt/docs/logos/logo-square-powered-256.png](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/docs/logos/logo-square-powered-256.png)
- **Purpose**: Pre-rendered raster variant of the “square powered” logo for docs/web consumption.
- **Important symbols/config**: PNG `IHDR` shows `256x256`, `8-bit`, color type `6` (RGBA), with `bKGD`, `pHYs`, `tIME` chunks present.
- **Dependencies**: No code dependency; consumed as a static asset by docs packaging (`meson.build`).
- **Integration role**: One of the installed `docs_logo_files`, placed under `.../logos`.
- **Risks**: Binary/non-diff-friendly asset; visual edits are hard to review in git; may drift from SVG source if regenerated inconsistently.
- **Study notes**: Use as delivery artifact, not source-of-truth for editing.

## FILE: [sources/virtualization-containers/libvirt/docs/logos/logo-square-powered-96.png](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/docs/logos/logo-square-powered-96.png)
- **Purpose**: Small raster variant of the same “square powered” logo.
- **Important symbols/config**: PNG `IHDR` shows `96x96`, `8-bit`, RGBA (`08 06`).
- **Dependencies**: Static asset only; installed via Meson list.
- **Integration role**: Low-resolution docs/web logo target.
- **Risks**: Same binary-review/regeneration drift risks as above; downscaling can blur details.
- **Study notes**: Keep in sync with vector source when branding updates occur.

## FILE: [sources/virtualization-containers/libvirt/docs/logos/logo-square-powered.svg](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/docs/logos/logo-square-powered.svg)
- **Purpose**: Vector source for the “square powered” logo.
- **Important symbols/config**:
  - Root: `width/height=360`, `viewBox=0 0 95.249999 95.249999`.
  - Complex `<defs>` with multiple `filter`, `mask`, `linearGradient`, `radialGradient`.
  - Main composition under `layer1 -> g4944 -> g6186`.
  - Text includes explicit `powered` line (`tspan4946`).
- **Dependencies**: Inkscape-authored SVG semantics; references Overpass font in text styling.
- **Integration role**: Canonical editable graphic; raster siblings are likely exports from this (inference from naming/layout).
- **Risks**: Renderer/font differences can alter output; large filter stack may render inconsistently across engines; embedded Inkscape export metadata includes user-local path.
- **Study notes**: If deterministic output matters, convert text to paths or document font requirements.

## FILE: [sources/virtualization-containers/libvirt/docs/logos/logo-square.svg](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/docs/logos/logo-square.svg)
- **Purpose**: Vector source for the non-powered square logo.
- **Important symbols/config**:
  - Same structural pattern as powered variant (`layer1`, `g4944`, `g6186`, many shared defs).
  - The secondary text line is empty (`tspan4946-6` empty), distinguishing it from powered.
- **Dependencies**: Inkscape + font/render behavior similar to powered file.
- **Integration role**: Base square logo used where “powered” subtitle is not desired.
- **Risks**: Same SVG portability/render consistency concerns; duplicated complex defs increase maintenance overhead.
- **Study notes**: Good candidate to refactor shared primitives if future cleanup is planned.

## FILE: [sources/virtualization-containers/libvirt/docs/logos/logo-sticker-hexagon.svg](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/docs/logos/logo-sticker-hexagon.svg)
- **Purpose**: Print-style sticker layout (hexagon cut) containing libvirt artwork.
- **Important symbols/config**:
  - Page-sized canvas: `8.5in x 11in`, viewBox `765 x 990`.
  - Layered workflow: `Artwork` (`layer1`), hidden `Trim Lines` (`layer3`), hidden `Preview Without Bleeds` (`layer2`).
  - Hex border geometry (`path17178`) and guides/grid metadata for print alignment.
- **Dependencies**: Inkscape layer/guide model; embedded logo graphics and typography.
- **Integration role**: Branding collateral source file, installed alongside docs logos.
- **Risks**: Hidden production layers may be accidentally exported; print bleed/trim intent can be lost in non-Inkscape workflows.
- **Study notes**: Preserve layer visibility conventions when editing/exporting.

## FILE: [sources/virtualization-containers/libvirt/docs/logos/logo-sticker-square.svg](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/docs/logos/logo-sticker-square.svg)
- **Purpose**: Print-style sticker layout with square cut/border.
- **Important symbols/config**:
  - Same page setup (`8.5in x 11in`) and multi-layer print workflow (`Artwork`, hidden `Trim Lines`, hidden `Preview Without Bleeds`).
  - Square border element (`rect8616`) instead of hex path.
- **Dependencies**: Same Inkscape-centric authoring/tooling assumptions.
- **Integration role**: Alternate sticker form factor in the docs logo bundle.
- **Risks**: Same export/layer handling risks as hexagon sticker; manual trim specs are easy to break if transformed without checks.
- **Study notes**: Validate final export against trim layer before print production.

## FILE: [sources/virtualization-containers/libvirt/docs/logos/meson.build](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/docs/logos/meson.build)
- **Purpose**: Build/install manifest for all logo assets and docs index generation in this subdir.
- **Important symbols/config**:
  - `docs_logo_files`: authoritative list of logo filenames to install.
  - `install_data(..., install_dir: docs_html_dir / 'logos')`.
  - Per-file copy logic:
    - Meson `>=0.64.0`: `fs.copyfile(file)` and append to `install_web_deps`.
    - Older Meson: `configure_file(..., copy: true)`.
  - `install_web_files` mapping source path to installed path.
  - XSLT pipeline for `README.rst -> index.html` using `xsltproc_prog`, `site_xsl`, `page_xsl`, `docs_timestamp`, and fixed edit URL base.
- **Dependencies**: Meson features/version behavior, `xsltproc`, docs conversion tooling (`docs_rst2html5_gen`), shared docs XSL files/vars.
- **Integration role**: Single integration point that makes these logo assets and logo index page appear in installed/generated docs.
- **Risks**: Asset omissions if new files are not added to `docs_logo_files`; version-conditional behavior can diverge across builders.
- **Study notes**: Any new logo variant must be listed here to be installable and visible in generated docs.

