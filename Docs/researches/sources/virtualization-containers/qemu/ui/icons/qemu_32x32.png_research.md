# Research: sources/virtualization-containers/qemu/ui/icons/qemu_32x32.png

Source group: `group-037011-8345c2bad14d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/ui/icons/Makefile`
- **Purpose:** Developer helper target `regenerate` to rebuild raster icon assets from `qemu.svg`.
- **Important symbols/configuration:** Fixed size set `16 24 32 48 64 128 256 512`; `inkscape --export-png ... --export-width/height`; final `convert qemu_32x32.png qemu_32x32.bmp`.
- **Dependencies:** Inkscape CLI and ImageMagick `convert`.
- **Integration role:** Keeps source-of-truth SVG and generated PNG/BMP files aligned for packaging/install.
- **Risks:** Uses old Inkscape CLI flags (`--without-gui`, `--export-png`) that may break on newer Inkscape; no checksum/stamp logic so regeneration is manual and non-hermetic.
- **Study notes:** Script explicitly avoids ImageMagick SVG rendering due to DPI/quality concerns; quality policy is encoded in comments.

### `sources/virtualization-containers/qemu/ui/icons/meson.build`
- **Purpose:** Installs icon assets into freedesktop hicolor theme layout during build/install.
- **Important symbols/configuration:** `foreach` over sizes `[16,24,32,48,64,128,256,512]`; each `qemu_<size>.png` installed as `qemu.png` under `hicolor/<size>/apps`; installs `qemu_32x32.bmp` as `qemu.bmp`; installs scalable `qemu.svg`.
- **Dependencies:** Meson build system; external variable `qemu_icondir`.
- **Integration role:** Bridges repo assets to system icon lookup paths.
- **Risks:** Assumes all generated files are present in tree; missing one size fails install step.
- **Study notes:** Rename-to-common-name pattern matches icon theme conventions.

### `sources/virtualization-containers/qemu/ui/icons/qemu.svg`
- **Purpose:** Canonical vector source for QEMU icon artwork.
- **Important symbols/configuration:** Large `<defs>` with many `linearGradient`/`radialGradient` IDs; main drawing under `g id="layer1"`; metadata includes title **“Kew the Angry Emu”**, creator **Benoît Canet**, date `2012-02-15`, license **CC BY 3.0**, source mailing-list URL.
- **Dependencies:** SVG/Inkscape rendering pipeline; gradients referenced by path fills.
- **Integration role:** Master asset used to derive all raster outputs and installed directly as scalable icon.
- **Risks:** File contains extensive Inkscape-specific/legacy metadata and duplicated gradient defs, which complicates manual edits and reproducibility across renderers.
- **Study notes:** Licensing metadata is embedded here; this is the key file to review before artwork or legal changes.

### `sources/virtualization-containers/qemu/ui/icons/qemu_128x128.png`
- **Purpose:** Pre-rendered 128x128 PNG icon.
- **Important symbols/configuration:** PNG `IHDR` indicates `128x128`, RGBA (color type 6, 8-bit); `tEXt Software=www.inkscape.org`; DPI metadata present (`pHYs`).
- **Dependencies:** Generated from SVG by Inkscape (per Makefile workflow).
- **Integration role:** Installed for hicolor `128x128/apps`.
- **Risks:** Binary asset drift if SVG changes but PNG not regenerated; hard to code-review visual deltas.
- **Study notes:** Treat as generated artifact; compare via image diff tools, not text diff.

### `sources/virtualization-containers/qemu/ui/icons/qemu_16x16.png`
- **Purpose:** Pre-rendered 16x16 PNG icon for low-resolution contexts.
- **Important symbols/configuration:** `IHDR 16x16`, RGBA; Inkscape software chunk present.
- **Dependencies:** Generated output from vector source.
- **Integration role:** Installed for hicolor `16x16/apps`.
- **Risks:** Small-size legibility can degrade if export or source changes; easiest place to spot aliasing issues.
- **Study notes:** Validate visual clarity manually after regeneration.

### `sources/virtualization-containers/qemu/ui/icons/qemu_24x24.png`
- **Purpose:** Pre-rendered 24x24 PNG icon.
- **Important symbols/configuration:** `IHDR 24x24`, RGBA; Inkscape metadata present.
- **Dependencies:** SVG export toolchain.
- **Integration role:** Installed for hicolor `24x24/apps`.
- **Risks:** Generated binary consistency and size-specific readability.
- **Study notes:** Useful intermediate size for desktop menus/toolbars; check for detail collapse.

### `sources/virtualization-containers/qemu/ui/icons/qemu_256x256.png`
- **Purpose:** Pre-rendered 256x256 PNG icon for higher-density displays.
- **Important symbols/configuration:** `IHDR 256x256`, RGBA; Inkscape metadata chunk present.
- **Dependencies:** Inkscape export.
- **Integration role:** Installed for hicolor `256x256/apps`.
- **Risks:** Large binary footprint; still non-source, so review burden is high.
- **Study notes:** Can be used as baseline to verify smaller exports preserve intended shading/gradients.

### `sources/virtualization-containers/qemu/ui/icons/qemu_32x32.bmp`
- **Purpose:** BMP variant of 32x32 icon.
- **Important symbols/configuration:** BMP header shows `32x32`, 32-bit pixel depth; produced from `qemu_32x32.png` via ImageMagick.
- **Dependencies:** ImageMagick `convert`.
- **Integration role:** Installed as `qemu.bmp` under `hicolor/32x32/apps` for consumers needing BMP.
- **Risks:** BMP generation step can vary with tool/version; potential alpha-channel handling differences.
- **Study notes:** Only BMP in set; if deprecated by targets, this is a candidate for future cleanup.

### `sources/virtualization-containers/qemu/ui/icons/qemu_32x32.png`
- **Purpose:** Pre-rendered 32x32 PNG icon.
- **Important symbols/configuration:** `IHDR 32x32`, RGBA; Inkscape software metadata.
- **Dependencies:** SVG export pipeline.
- **Integration role:** Installed for hicolor `32x32/apps`; also source for BMP conversion.
- **Risks:** Any corruption here cascades into BMP output.
- **Study notes:** Key pivot asset because both PNG and BMP packaging depend on this size.

### `sources/virtualization-containers/qemu/ui/icons/qemu_48x48.png`
- **Purpose:** Pre-rendered 48x48 PNG icon.
- **Important symbols/configuration:** `IHDR 48x48`, RGBA; Inkscape metadata.
- **Dependencies:** Inkscape export from SVG.
- **Integration role:** Installed for hicolor `48x48/apps`.
- **Risks:** Generated-file drift; visual regressions not obvious in text diffs.
- **Study notes:** Common launcher size on some desktops; include in visual QA matrix.

### `sources/virtualization-containers/qemu/ui/icons/qemu_512x512.png`
- **Purpose:** High-resolution 512x512 PNG icon.
- **Important symbols/configuration:** `IHDR 512x512`, RGBA; Inkscape metadata; largest raster in set.
- **Dependencies:** Inkscape export.
- **Integration role:** Installed for hicolor `512x512/apps`.
- **Risks:** Largest artifact size impacts repo/storage and package size; easiest to diverge if manual edits happen.
- **Study notes:** Good master raster for automated perceptual diffing against regenerated outputs.

### `sources/virtualization-containers/qemu/ui/icons/qemu_64x64.png`
- **Purpose:** Pre-rendered 64x64 PNG icon.
- **Important symbols/configuration:** `IHDR 64x64`, RGBA; Inkscape software chunk present.
- **Dependencies:** SVG export process.
- **Integration role:** Installed for hicolor `64x64/apps`.
- **Risks:** Same generated-asset maintenance risk; mismatch with SVG possible over time.
- **Study notes:** Mid-size icon often reveals gradient banding and edge artifacts better than very small sizes.

