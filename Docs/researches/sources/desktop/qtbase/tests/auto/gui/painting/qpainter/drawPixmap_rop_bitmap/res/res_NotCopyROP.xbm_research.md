# Research: sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop_bitmap/res/res_NotCopyROP.xbm

Source group: `group-016246-cb198a096de4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop_bitmap/res/res_AndNotROP.xbm`
- Purpose: Golden XBM output for the `AndNotROP` raster-op case (source AND NOT destination semantics).
- Important symbols/config: `res_AndNotROP_width 8`, `res_AndNotROP_height 8`, `static char res_AndNotROP_bits[]` (32 bytes in this fixture encoding).
- Dependencies: XBM text parser via Qt image loading (`QBitmap`/`QImage` paths used by painter tests).
- Integration role: One expected-result artifact under `drawPixmap_rop_bitmap/res/`, packaged as test data by CMake globbing.
- Risks: Manual byte edits are high-risk (bit order/stride-sensitive); this fixture is backend-behavior-sensitive for raster ops.
- Study notes: One of the directional asymmetric ops; compare against `res_NotAndROP.xbm` to validate src/dst operand inversion handling.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop_bitmap/res/res_AndROP.xbm`
- Purpose: Golden output for bitwise AND between source and destination.
- Important symbols/config: 8x8 defines + `res_AndROP_bits[]`.
- Dependencies: Same XBM loader path as peer fixtures.
- Integration role: Baseline binary-combine case in the raster-op expected set.
- Risks: Can pass/fail based on monochrome conversion details and raster engine support.
- Study notes: Core reference for `src AND dst`; useful anchor when triaging failures in NAND/NOR family tests.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop_bitmap/res/res_ClearROP.xbm`
- Purpose: Golden output for clear-destination behavior (force 0 in affected region).
- Important symbols/config: 8x8 size macros + `res_ClearROP_bits[]`.
- Dependencies: Runtime-loaded testdata XBM.
- Integration role: Unary destination operation baseline (source-independent clear).
- Risks: If clip/mask region changes, this fixture mismatches quickly.
- Study notes: Pair with `res_SetROP.xbm` as logical complements for destination-forced values.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop_bitmap/res/res_CopyROP.xbm`
- Purpose: Golden output for copy behavior (source propagated to destination area).
- Important symbols/config: 8x8 defines + `res_CopyROP_bits[]`.
- Dependencies: XBM resource loaded by the same helper path.
- Integration role: “Copy” baseline in the ROP suite (expected non-inverted source transfer).
- Risks: Sensitive to source mask/offset setup; any source fixture regeneration can invalidate this file.
- Study notes: Best sanity-check fixture when validating source bitmap decode correctness.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop_bitmap/res/res_NandROP.xbm`
- Purpose: Golden output for NAND-style behavior (`NOT src OR NOT dst` in Qt raster-op terminology).
- Important symbols/config: 8x8 macros + `res_NandROP_bits[]`.
- Dependencies: Same XBM runtime loading path.
- Integration role: Inverted binary op fixture for regression coverage.
- Risks: Easy to confuse with `Nor` if operand logic mapping is wrong.
- Study notes: Distinguish from NOR by checking truth-table expectations, not name similarity.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop_bitmap/res/res_NopROP.xbm`
- Purpose: Golden output for no-op destination preservation.
- Important symbols/config: 8x8 defines + `res_NopROP_bits[]`.
- Dependencies: XBM test resource loading.
- Integration role: “Do nothing” control case in the operation matrix.
- Risks: Can hide bugs if test draw region is wrong (image may look unchanged for the wrong reason).
- Study notes: Useful as a control fixture when validating that composition mode switching actually occurs.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop_bitmap/res/res_NorROP.xbm`
- Purpose: Golden output for NOR behavior (`NOT src AND NOT dst`).
- Important symbols/config: 8x8 macros + `res_NorROP_bits[]`.
- Dependencies: Standard XBM load path.
- Integration role: Inverted-op coverage peer to NAND.
- Risks: High confusion risk with NAND if enum-to-fixture mapping is miswired.
- Study notes: Compare against `res_OrROP.xbm` as logical inverse family.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop_bitmap/res/res_NotAndROP.xbm`
- Purpose: Golden output for `NOT src AND dst`.
- Important symbols/config: 8x8 defines + `res_NotAndROP_bits[]`.
- Dependencies: Same XBM runtime loading.
- Integration role: Directional asymmetric op (source inversion first, then AND).
- Risks: Operand ordering bugs can swap expected result with `AndNot`.
- Study notes: Primary differential pair is `res_AndNotROP.xbm`.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop_bitmap/res/res_NotCopyROP.xbm`
- Purpose: Golden output for inverted source copy (`NOT src`-style).
- Important symbols/config: 8x8 defines + `res_NotCopyROP_bits[]`.
- Dependencies: XBM resource loading.
- Integration role: Unary source inversion baseline.
- Risks: Breaks if source bitmap polarity interpretation changes.
- Study notes: Direct complement-style peer to `res_CopyROP.xbm`.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop_bitmap/res/res_NotOrROP.xbm`
- Purpose: Golden output for `NOT src OR dst`.
- Important symbols/config: 8x8 defines + `res_NotOrROP_bits[]`.
- Dependencies: Same testdata loading flow.
- Integration role: Asymmetric OR-family inversion case.
- Risks: Name is easy to misread as `NOT (src OR dst)`; semantics are directional.
- Study notes: Validate against formula-level expectations, not mnemonic alone.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop_bitmap/res/res_NotROP.xbm`
- Purpose: Golden output for destination inversion (`NOT dst`).
- Important symbols/config: 8x8 macros + `res_NotROP_bits[]`.
- Dependencies: XBM test fixture loading.
- Integration role: Unary destination transform case.
- Risks: Can be impacted by destination seed fixture changes (`dst.xbm` regeneration).
- Study notes: Useful to isolate destination preprocessing vs source involvement.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop_bitmap/res/res_NotXorROP.xbm`
- Purpose: Golden output for `NOT src XOR dst`.
- Important symbols/config: 8x8 defines + `res_NotXorROP_bits[]`.
- Dependencies: Same runtime XBM path.
- Integration role: Inverted XOR-family regression fixture.
- Risks: Misbinding to plain XOR is a common integration mistake.
- Study notes: Compare directly with `res_XorROP.xbm` when debugging inversion pipeline issues.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop_bitmap/res/res_OrNotROP.xbm`
- Purpose: Golden output for `src OR NOT dst`.
- Important symbols/config: 8x8 macros + `res_OrNotROP_bits[]`.
- Dependencies: XBM loader path used by painter tests.
- Integration role: Asymmetric OR-family complement to `NotOr`.
- Risks: Operand inversion side mistakes often swap this with `NotOr`.
- Study notes: Pair-analysis with `res_NotOrROP.xbm` is the fastest correctness check.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop_bitmap/res/res_OrROP.xbm`
- Purpose: Golden output for bitwise OR (`src OR dst`).
- Important symbols/config: 8x8 defines + `res_OrROP_bits[]`.
- Dependencies: Standard XBM fixture loading.
- Integration role: Fundamental binary-combine op baseline.
- Risks: Can be accidentally validated against alpha-composite OR assumptions (different operation class).
- Study notes: Together with `AndROP` and `XorROP`, forms the core binary-logic trio.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop_bitmap/res/res_SetROP.xbm`
- Purpose: Golden output for set-destination behavior (force 1 in affected region).
- Important symbols/config: 8x8 defines + `res_SetROP_bits[]`.
- Dependencies: Runtime-loaded XBM test data.
- Integration role: Unary destination-forced high-value baseline.
- Risks: Region/mask regressions show up clearly here, but only if fixture remains synchronized with source inputs.
- Study notes: Complementary control to `res_ClearROP.xbm`.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop_bitmap/res/res_XorROP.xbm`
- Purpose: Golden output for XOR (`src XOR dst`) raster op.
- Important symbols/config: 8x8 defines + `res_XorROP_bits[]`.
- Dependencies: Same XBM loading path.
- Integration role: Core non-idempotent binary operation fixture.
- Risks: Easy to confuse with `CompositionMode_Xor` (Porter-Duff alpha mode), which is different from bitwise raster XOR.
- Study notes: Use with `res_NotXorROP.xbm` to verify inversion stage placement.

---

Context used from repository integration points: [CMake testdata glob](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/painting/qpainter/CMakeLists.txt:21), [bitmap/result loader helpers](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/painting/qpainter/tst_qpainter.cpp:590), [fixture generator comments for `drawPixmap_rop_bitmap`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/painting/qpainter/utils/createImages/main.cpp:115).  
External semantic reference for RasterOp formulas: https://doc.qt.io/qt-6/qpainter.html#CompositionMode-enum

