# Research: sources/desktop/qtbase/tests/manual/ios_assets/AssetsXcode14.3.xcassets/Face.imageset/Contents.json

Source group: `group-017209-7d5260705c4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/ios_assets/AssetsXcode14.3.xcassets/Face.imageset/Contents.json`
- **Purpose**: Asset-catalog manifest for the `Face.imageset` image set used by the iOS manual test assets.
- **Important symbols/configuration**:
  - `images[]` declares 3 variants:
    - `Face-16.png` with `idiom: "universal"`, `scale: "1x"`
    - `Face-32.png` with `idiom: "universal"`, `scale: "2x"`
    - `Face-48.png` with `idiom: "universal"`, `scale: "3x"`
  - `info.author: "xcode"`, `info.version: 1` (standard Xcode-generated metadata).
- **Dependencies**: Depends on the three PNG files existing at the exact filenames listed; consumed by Apple/Xcode asset catalog tooling.
- **Integration role**: Connects resolution-specific image files to iOS scale factors in Qt’s manual iOS asset test fixture.
- **Risks**:
  - Filename mismatch or missing file breaks asset resolution at build/runtime.
  - Incorrect scale mapping causes blurry/downscaled UI assets.
- **Study notes**:
  - No custom logic; correctness is in metadata/file consistency.
  - This is a static declarative mapping, not Qt runtime code.

### `sources/desktop/qtbase/tests/manual/ios_assets/AssetsXcode14.3.xcassets/Face.imageset/Face-16.png`
- **Purpose**: Raster image payload for the `1x` Face asset variant.
- **Important symbols/configuration**:
  - PNG signature present.
  - IHDR indicates **16×16** dimensions.
- **Dependencies**: Referenced by `Contents.json` as `Face-16.png` (`universal`, `1x`).
- **Integration role**: Base-scale icon/image for iOS asset catalog selection.
- **Risks**:
  - Binary corruption would fail decoding/asset compilation.
  - Visual inconsistency if content does not match 2x/3x variants.
- **Study notes**:
  - Binary content only; semantic meaning of artwork not inferable from text dump.

### `sources/desktop/qtbase/tests/manual/ios_assets/AssetsXcode14.3.xcassets/Face.imageset/Face-32.png`
- **Purpose**: Raster image payload for the `2x` Face asset variant.
- **Important symbols/configuration**:
  - PNG signature present.
  - IHDR indicates **32×32** dimensions.
- **Dependencies**: Referenced by `Contents.json` as `Face-32.png` (`universal`, `2x`).
- **Integration role**: Retina-scale asset used when iOS resolves `2x` display density.
- **Risks**:
  - Wrong dimensions for declared scale can degrade rendering fidelity.
  - Compression/format corruption can break tooling or runtime image load.
- **Study notes**:
  - Should be visually equivalent to 1x/3x at proportional scaling.

### `sources/desktop/qtbase/tests/manual/ios_assets/AssetsXcode14.3.xcassets/Face.imageset/Face-48.png`
- **Purpose**: Raster image payload for the `3x` Face asset variant.
- **Important symbols/configuration**:
  - PNG signature present.
  - IHDR indicates **48×48** dimensions.
- **Dependencies**: Referenced by `Contents.json` as `Face-48.png` (`universal`, `3x`).
- **Integration role**: High-density asset for `3x` scale factor devices in iOS asset resolution.
- **Risks**:
  - If not quality-matched to lower scales, perceived sharpness/appearance diverges by device density.
  - Any binary damage invalidates this catalog entry.
- **Study notes**:
  - Appears to complete a coherent 1x/2x/3x size progression (16/32/48) for this test asset set.

