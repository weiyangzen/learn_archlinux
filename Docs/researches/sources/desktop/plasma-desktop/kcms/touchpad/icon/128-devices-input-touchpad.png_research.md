# Research: sources/desktop/plasma-desktop/kcms/touchpad/icon/128-devices-input-touchpad.png

Source group: `group-011923-406d3ac69ff1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/kcms/touchpad/icon/128-devices-input-touchpad.png`
- **Purpose**: 128x128 raster icon for `devices-input-touchpad` in Plasma touchpad KCM icon set.
- **Key data**: PNG `IHDR` shows RGBA (`8-bit`, color type `6`), includes `gAMA/cHRM/pHYs`, `tEXt` create/modify `2013-10-19T05:17:00+07:00`, `Software=Inkscape`.
- **Dependencies**: Consumed by `ecm_install_icons(...)` in local `CMakeLists.txt`.
- **Integration role**: Mid-high DPI fallback when SVG rendering is unavailable or theme cache selects bitmap.
- **Risks**: Binary-only review prevents visual QA; metadata age suggests asset may predate modern HiDPI style updates.
- **Study notes**: Compare against SVG source output to detect drift/regeneration mismatch.

### FILE: `sources/desktop/plasma-desktop/kcms/touchpad/icon/16-devices-input-touchpad.png`
- **Purpose**: 16x16 small UI icon variant.
- **Key data**: Indexed PNG (`color type 3`) with `PLTE` and `tRNS`; Inkscape timestamp `2013-10-19T05:16:58+07:00`.
- **Dependencies**: Installed via `ecm_install_icons`.
- **Integration role**: Toolbar/menu/list contexts at smallest size.
- **Risks**: Palette/transparency artifacts are more likely at 16px; readability can regress if regenerated poorly.
- **Study notes**: Validate pixel-crisp edges in actual Plasma theme usage.

### FILE: `sources/desktop/plasma-desktop/kcms/touchpad/icon/22-devices-input-touchpad.png`
- **Purpose**: 22x22 icon variant (common KDE panel/action size).
- **Key data**: Indexed PNG with `PLTE/tRNS`; Inkscape metadata date `2013-10-19`.
- **Dependencies**: Installed by CMake icon install macro.
- **Integration role**: Typical action icon size in KDE components.
- **Risks**: Palette-based file may visually diverge from RGBA sizes if not regenerated from same source.
- **Study notes**: Check consistency with 16/24/32 variants.

### FILE: `sources/desktop/plasma-desktop/kcms/touchpad/icon/24-devices-input-touchpad.png`
- **Purpose**: 24x24 icon variant.
- **Key data**: Indexed PNG (`PLTE/tRNS`), Inkscape-created.
- **Dependencies**: CMake install list.
- **Integration role**: Intermediate icon size for scaling transitions and some widget layouts.
- **Risks**: Legacy palette optimization can produce inconsistent anti-aliasing vs truecolor sizes.
- **Study notes**: Compare with 22/32 to ensure identical silhouette semantics.

### FILE: `sources/desktop/plasma-desktop/kcms/touchpad/icon/256-devices-input-touchpad.png`
- **Purpose**: 256x256 large raster icon.
- **Key data**: RGBA PNG (`IHDR 256x256`, color type `6`), Inkscape metadata `2013-10-19T05:17:00+07:00`.
- **Dependencies**: Installed with other size buckets.
- **Integration role**: High-resolution fallback asset (preview/thumb contexts).
- **Risks**: Large binary in repo raises maintenance overhead; stale style compared to current Breeze assets is possible.
- **Study notes**: Prefer regenerating from SVG in reproducible pipeline when style updates occur.

### FILE: `sources/desktop/plasma-desktop/kcms/touchpad/icon/32-devices-input-touchpad.png`
- **Purpose**: 32x32 icon variant.
- **Key data**: Indexed PNG (`PLTE`, transparency chunk present), Inkscape timestamp `2013-10-19`.
- **Dependencies**: CMake icon install.
- **Integration role**: Larger action/list/icon views where 22/24 is too small.
- **Risks**: Potential mismatch if some sizes were hand-edited while others auto-generated.
- **Study notes**: Confirm alignment/optical weight against 48/64 versions.

### FILE: `sources/desktop/plasma-desktop/kcms/touchpad/icon/48-devices-input-touchpad.png`
- **Purpose**: 48x48 icon variant.
- **Key data**: RGBA PNG (`color type 6`), Inkscape metadata.
- **Dependencies**: Installed by ECM macro.
- **Integration role**: Desktop/icon-view level size.
- **Risks**: Raster source cannot adapt to theme recoloring like symbolic SVGs.
- **Study notes**: Verify if this size is actually used in current Plasma paths or mostly legacy fallback.

### FILE: `sources/desktop/plasma-desktop/kcms/touchpad/icon/64-devices-input-touchpad.png`
- **Purpose**: 64x64 icon variant.
- **Key data**: RGBA PNG with standard ancillary chunks (`gAMA/cHRM/pHYs`), Inkscape 2013 metadata.
- **Dependencies**: CMake install list.
- **Integration role**: Higher-density icon contexts, cache-friendly bitmap target.
- **Risks**: Asset age + manual binary storage can hide visual regressions across branches.
- **Study notes**: Diff rendered appearance against SVG at 64px to detect drift.

### FILE: `sources/desktop/plasma-desktop/kcms/touchpad/icon/96-devices-input-touchpad.png`
- **Purpose**: 96x96 icon variant.
- **Key data**: RGBA PNG, Inkscape metadata `2013-10-19`.
- **Dependencies**: CMake install macro.
- **Integration role**: Niche intermediate large-size fallback between 64 and 128.
- **Risks**: Rarely used size may not receive routine visual QA.
- **Study notes**: Check whether 96 is still required by current icon theme conventions or historical carryover.

### FILE: `sources/desktop/plasma-desktop/kcms/touchpad/icon/CMakeLists.txt`
- **Purpose**: Declares icon installation set for touchpad icon assets.
- **Important symbols/config**: `ecm_install_icons(ICONS ... DESTINATION ${KDE_INSTALL_ICONDIR})`; includes all PNG sizes plus `sc-devices-input-touchpad.svgz`.
- **Dependencies**: Requires KDE ECM and valid `KDE_INSTALL_ICONDIR`.
- **Integration role**: Build/install bridge from source assets to system icon directory.
- **Risks**: If filenames drift, install silently misses assets at packaging time; no validation of source-generation consistency.
- **Study notes**: Add CI check to ensure listed files exist and are regenerated from canonical SVG source.

### FILE: `sources/desktop/plasma-desktop/kcms/touchpad/icon/makeicons.sh`
- **Purpose**: Regeneration helper to produce PNG sizes from compressed SVG source.
- **Important symbols/config**: Loop sizes `16 22 24 32 48 64 96 128 256`; command `convert -background none ... -resize`.
- **Dependencies**: ImageMagick `convert`; expected SVGZ source file.
- **Integration role**: Maintainer tooling, not build-time mandatory.
- **Risks**: Source filename appears mismatched: script uses `hisc-devices-input-touchpad.svgz` but repo file is `sc-devices-input-touchpad.svgz`; likely broken regeneration path. Also no `set -e`/error handling.
- **Study notes**: Fix filename, pin ImageMagick behavior/version, and document deterministic regeneration steps.

### FILE: `sources/desktop/plasma-desktop/kcms/touchpad/icon/sc-devices-input-touchpad.svgz`
- **Purpose**: Canonical vector icon source (compressed SVG) for touchpad icon family.
- **Key data**: Gzip-compressed SVG payload (`.svgz`), likely authored with Inkscape-era toolchain.
- **Dependencies**: Used by icon regeneration tooling and installed directly via CMake as scalable icon.
- **Integration role**: Primary scalable asset; PNG variants are size-specific fallbacks/caches derived from this.
- **Risks**: Binary-compressed XML is hard to review in diffs; easy for PNGs to drift from vector source without regeneration discipline.
- **Study notes**: Decompress for semantic review (`gunzip -c ...svgz`) and verify whether SVG remains authoritative relative to shipped PNGs.

