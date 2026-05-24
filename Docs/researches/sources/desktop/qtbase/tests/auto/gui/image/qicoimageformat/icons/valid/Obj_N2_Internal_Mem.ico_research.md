# Research: sources/desktop/qtbase/tests/auto/gui/image/qicoimageformat/icons/valid/Obj_N2_Internal_Mem.ico

Source group: `group-016121-17c6c05ce823`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicoimageformat/icons/valid/35FLOPPY.ICO`
- **Purpose:** Baseline valid ICO fixture for classic palette+DIB decoding.
- **Important configuration:** ICO `type=1`, `count=2`; frames: `32x32 4bpp` and `16x16 4bpp` (both DIB payloads, doubled DIB heights due to XOR+AND layout).
- **Dependencies/integration:** Used by `format`, `canRead`, `SequentialFile`, `imageCount`, `jumpToNextImage`, `loopCount`, `nextImageDelay`, and `origBitDepth` (`4`) in `tst_qicoimageformat.cpp` (rows around lines 55, 72, 115, 145, 173, 205, 224, 364).
- **Risks:** Directory entries have `planes=0/bpp=0`, so parser must infer from DIB header; easy place for regressions in legacy-field handling.
- **Study notes:** Good “minimum legacy ICO” reference for sequential-device safety and multi-frame iteration.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicoimageformat/icons/valid/AddPerfMon.ico`
- **Purpose:** Additional valid 4bpp ICO sample for original-bit-depth metadata checks.
- **Important configuration:** ICO `count=2`; `16x16 4bpp` + `32x32 4bpp`, DIB payloads.
- **Dependencies/integration:** Explicitly referenced in `origBitDepth_data()` as expected depth `4` (line ~366).
- **Risks:** Not exercised by `canRead/imageCount` rows, so coverage is mostly metadata-path (`_q_icoOrigDepth`) not traversal.
- **Study notes:** Useful to verify depth tagging on older-style palette icons.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicoimageformat/icons/valid/App.ico`
- **Purpose:** Small single-image ICO sanity case.
- **Important configuration:** ICO `count=1`; `16x16 4bpp` DIB.
- **Dependencies/integration:** In `canRead`, `imageCount=1`, `jumpToNextImage`, `nextImageDelay`, `origBitDepth=4` rows (lines ~74, 147, 175, 226, 367).
- **Risks:** Single-frame files can hide off-by-one bugs in `jumpToNextImage` loops if not paired with multi-frame tests.
- **Study notes:** Simple control case against which more complex fixtures can be compared.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicoimageformat/icons/valid/Obj_N2_Internal_Mem.ico`
- **Purpose:** Broad compatibility fixture for multi-size, multi-depth ICO decoding.
- **Important configuration:** ICO `count=9`; sizes `16/32/48`, each with `4bpp`, `8bpp`, `32bpp` DIB variants.
- **Dependencies/integration:** In `canRead`, `imageCount=9`, `jumpToNextImage`, `nextImageDelay`, `origBitDepth={4,8,32}` (lines ~75, 148, 176, 227, 368).
- **Risks:** Frame selection order and mixed bit-depth decoding are high regression points.
- **Study notes:** Core fixture for validating Qt’s per-frame depth metadata and traversal logic.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicoimageformat/icons/valid/Qt.ico`
- **Purpose:** PNG-compressed ICO coverage plus 32bpp DIB variants; main modern-feature fixture.
- **Important configuration:** ICO `count=4`; includes `256x256` **PNG** frame (`index 0`) plus DIB `16/32/48` at 32bpp.
- **Dependencies/integration:** Used in `canRead`, `imageCount=4`, `jumpToNextImage`, `nextImageDelay`, `pngCompression` test (`jumpToImage(4)` in test API expects 1-based row semantics), `write` source image, and `origBitDepth=32` (lines ~83, 155, 182, 234, 262+, 305+, 369).
- **Risks:** PNG-in-ICO fallback/dispatch bugs; index/size handling mismatches between metadata and decode path.
- **Study notes:** Most important fixture for modern ICO behavior in this suite.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicoimageformat/icons/valid/Status_Play.ico`
- **Purpose:** Same-size multi-depth stress case.
- **Important configuration:** ICO `count=3`; all `16x16` but `4bpp`, `8bpp`, `32bpp` DIB.
- **Dependencies/integration:** In `canRead`, `imageCount=3`, `jumpToNextImage`, `nextImageDelay`, `origBitDepth={4,8,32}` (lines ~76, 149, 177, 228, 371).
- **Risks:** Parsers that collapse by size could ignore later depth variants.
- **Study notes:** Good check that depth variants are distinct frames, not merged.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicoimageformat/icons/valid/TIMER01.ICO`
- **Purpose:** Alternate 2-frame legacy 4bpp fixture.
- **Important configuration:** ICO `count=2`; `32x32 4bpp` + `16x16 4bpp` DIB.
- **Dependencies/integration:** In `canRead`, `imageCount=2`, `jumpToNextImage`, `nextImageDelay`, `origBitDepth=4` (lines ~77, 150, 178, 229, 372).
- **Risks:** Same as `35FLOPPY` for zeroed dir-depth fields and legacy packing.
- **Study notes:** Redundant by design; useful for guarding against sample-specific assumptions.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicoimageformat/icons/valid/WORLD.ico`
- **Purpose:** Mixed-depth/mixed-size ordering fixture.
- **Important configuration:** ICO `count=3`; `32x32 8bpp`, `32x32 4bpp`, `16x16 4bpp` DIB.
- **Dependencies/integration:** In `canRead`, `imageCount=3`, `jumpToNextImage`, `nextImageDelay`; `origBitDepth` expects `{8,4,4}` in read order (lines ~78, 151, 179, 230, 374).
- **Risks:** Frame-order bugs show up here quickly because same size appears with different depths.
- **Study notes:** Useful to study how Qt reports `_q_icoOrigDepth` per successive `read()`.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicoimageformat/icons/valid/WORLDH.ico`
- **Purpose:** Companion to `WORLD.ico` (variant pixel content).
- **Important configuration:** Also ICO `count=3`; same structural layout as `WORLD.ico` (`32x32 8bpp`, `32x32 4bpp`, `16x16 4bpp`).
- **Dependencies/integration:** Included in `canRead`, `imageCount`, `jumpToNextImage`, `nextImageDelay` rows (lines ~79, 152, 180, 231); not listed in `origBitDepth_data`.
- **Risks:** Since depth-metadata test excludes this file, regressions could pass if only this variant is affected.
- **Study notes:** Primarily redundancy/variant-asset coverage rather than new format capability.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicoimageformat/icons/valid/abcardWindow.ico`
- **Purpose:** Multi-size palette+truecolor ICO fixture.
- **Important configuration:** ICO `count=6`; `16/32/48` each at `8bpp` and `32bpp` DIB.
- **Dependencies/integration:** In `canRead`, `imageCount=6`, `jumpToNextImage`, `nextImageDelay`, `origBitDepth=8` (first frame) (lines ~73, 146, 174, 225, 365).
- **Risks:** Mixed depth across same file can expose incorrect best-frame selection.
- **Study notes:** Good file for stepping through frame ordering policy.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicoimageformat/icons/valid/semitransparent.ico`
- **Purpose:** Alpha/transparency behavior coverage with broad frame set.
- **Important configuration:** ICO `count=9`; `16/32/48` each at `4bpp`, `8bpp`, `32bpp` DIB.
- **Dependencies/integration:** Tagged in test data as “includes 32BPP w/alpha”; used by `canRead`, `imageCount=9`, `jumpToNextImage`, `nextImageDelay`; `origBitDepth` row expects first frame depth `4` (lines ~82, 154, 181, 233, 370).
- **Risks:** Easy to mis-handle AND mask vs alpha precedence; metadata row only verifies first-frame depth.
- **Study notes:** Pair with `icoMask()` tests (masked fixtures in separate folder) for transparency debugging.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicoimageformat/icons/valid/trolltechlogo_tiny.ico`
- **Purpose:** Non-square/atypical dimension coverage.
- **Important configuration:** ICO `count=1`; `103x16`, `8bpp` DIB.
- **Dependencies/integration:** In `canRead` row “103x16px, 24BPP” (label text appears stale), and `origBitDepth=8` (lines ~81, 373).
- **Risks:** Decoder assumptions of square icon sizes can fail here.
- **Study notes:** Useful edge case for header parsing and stride math.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicoimageformat/icons/valid/yellow.cur`
- **Purpose:** CUR (cursor) format compatibility via ICO plugin path.
- **Important configuration:** CUR `type=2`, `count=1`; `32x32 32bpp` DIB payload; hotspot `(x=0,y=0)`.
- **Dependencies/integration:** Used by `format` (detected as `"ico"`), `canRead`, `imageCount=1`, `jumpToNextImage`, `nextImageDelay`, `origBitDepth=32` (lines ~61, 84, 156, 183, 235, 375).
- **Risks:** CUR-specific fields (hotspot replacing planes/bpp in directory entry) can be misinterpreted by strict ICO readers.
- **Study notes:** Confirms Qt’s ICO handler intentionally accepts CUR containers through the same reader path.

