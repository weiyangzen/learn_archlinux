# Research: sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawEllipse/13x100SizeAt0x0.png

Source group: `group-016240-1ed22c591c13`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawEllipse/10x10SizeAt0x0.png`
- **Purpose**: Ellipse-render baseline asset; name suggests ellipse size `10x10` placed at `(0,0)`.
- **Important symbols/configuration**: `200x200`, PNG RGB24, non-interlaced, `243` bytes, SHA-256 `3293421d...11b8`.
- **Dependencies**: Included as test data by `tests/auto/gui/painting/qpainter/CMakeLists.txt` via `file(GLOB_RECURSE ... drawEllipse/*)` and `qt_internal_add_test(... TESTDATA ...)`.
- **Integration role**: Packaged with `tst_qpainter`; no direct filename reference found in `tst_qpainter.cpp`.
- **Risks**: Opaque binary baseline; implicit glob inclusion means stale/unused fixture risk.
- **Study notes**: Non-blank pixel content (`min=0 max=255 mean~0.093`).

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawEllipse/10x10SizeAt100x100.png`
- **Purpose**: Same nominal ellipse size (`10x10`), shifted to `(100,100)` by naming.
- **Important symbols/configuration**: `200x200` RGB24 PNG, `245` bytes, SHA-256 `381c7f46...479c`.
- **Dependencies**: Same CMake globbed test-data path as above.
- **Integration role**: Available to `tst_qpainter` runtime data set; not directly looked up in current test source.
- **Risks**: Binary diff review difficulty; potential dead fixture if no runtime loader uses it.
- **Study notes**: Non-blank (`mean~0.093`), very close density to `10x10SizeAt0x0.png` but not byte-identical.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawEllipse/10x10SizeAt200x200.png`
- **Purpose**: Named as `10x10` ellipse at `(200,200)` (edge/out-of-canvas scenario likely).
- **Important symbols/configuration**: `200x200` RGB24 PNG, `195` bytes, SHA-256 `26524ddf...1fe7`.
- **Dependencies**: Same test-data glob inclusion.
- **Integration role**: Bundled fixture; no direct code reference found.
- **Risks**: If intended as “fully clipped” oracle, semantic meaning is only in filename; easy to misinterpret.
- **Study notes**: Fully zero-valued raster (`min=max=0 mean=0`); hash is shared by all `*At200x200.png` files in this group.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawEllipse/13x100SizeAt0x0.png`
- **Purpose**: Baseline for tall ellipse (`13x100`) at `(0,0)` by naming.
- **Important symbols/configuration**: `200x200` RGB24 PNG, `461` bytes, SHA-256 `9cfb3367...2209`.
- **Dependencies**: Same drawEllipse test-data glob.
- **Integration role**: Shipped with `tst_qpainter` test assets; no explicit lookup found.
- **Risks**: Aspect-ratio-sensitive baseline but no nearby metadata/comments in file itself.
- **Study notes**: Non-blank with larger painted footprint than 10x10 variant (`mean~1.789`).

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawEllipse/13x100SizeAt100x100.png`
- **Purpose**: Same `13x100` ellipse baseline, positioned at `(100,100)` per filename.
- **Important symbols/configuration**: `200x200` RGB24 PNG, `470` bytes, SHA-256 `de50c309...16b4`.
- **Dependencies**: Same CMake TESTDATA inclusion path.
- **Integration role**: Present in fixture bundle; not directly named in test code.
- **Risks**: Similar to paired file; subtle pixel changes are hard to audit without image tools.
- **Study notes**: Non-blank (`mean~1.789`), close density to `13x100SizeAt0x0.png` but distinct bytes.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawEllipse/13x100SizeAt200x200.png`
- **Purpose**: Named extreme-offset case for `13x100`.
- **Important symbols/configuration**: `200x200` RGB24 PNG, `195` bytes, SHA-256 `26524ddf...1fe7`.
- **Dependencies**: Included through drawEllipse glob.
- **Integration role**: Fixture available to tests; no explicit file-level reference found.
- **Risks**: Meaning relies on convention only; identical binary reused across multiple cases.
- **Study notes**: All-zero image; byte-identical to other `At200x200` files.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawEllipse/200x200SizeAt0x0.png`
- **Purpose**: Large/full-canvas ellipse baseline (`200x200` at origin) by naming.
- **Important symbols/configuration**: `200x200` RGB24 PNG, `1294` bytes (largest in set), SHA-256 `cbffc57d...f242`.
- **Dependencies**: Same test-data inclusion mechanism.
- **Integration role**: Part of `tst_qpainter` bundled assets; no direct lookup in current source.
- **Risks**: High visual complexity relative to others; difficult to validate via text-only review.
- **Study notes**: Highest non-zero density in set (`mean~65.246`), consistent with large painted coverage.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawEllipse/200x200SizeAt100x100.png`
- **Purpose**: Same nominal size (`200x200`) with shifted origin `(100,100)`.
- **Important symbols/configuration**: `200x200` RGB24 PNG, `619` bytes, SHA-256 `4434cd90...e429`.
- **Dependencies**: Same globbed TESTDATA path.
- **Integration role**: Available to test runtime data bundle; not directly referenced by name.
- **Risks**: Intermediate-coverage case can hide off-by-one clipping regressions if not actively asserted.
- **Study notes**: Non-blank with moderate density (`mean~16.311`), between full-origin and off-canvas extremes.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawEllipse/200x200SizeAt200x200.png`
- **Purpose**: Named far-offset case for `200x200` ellipse.
- **Important symbols/configuration**: `200x200` RGB24 PNG, `195` bytes, SHA-256 `26524ddf...1fe7`.
- **Dependencies**: Same drawEllipse glob inclusion.
- **Integration role**: Bundled as fixture data; no direct file-name access found in `tst_qpainter.cpp`.
- **Risks**: If these fixtures are legacy, silent drift can persist because no explicit loader path is visible.
- **Study notes**: All-zero image; identical binary to `10x10SizeAt200x200.png` and `13x100SizeAt200x200.png`.

**Cross-file integration note**
- `drawEllipse/*` is collected into `TESTDATA` in [`sources/desktop/qtbase/tests/auto/gui/painting/qpainter/CMakeLists.txt`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/painting/qpainter/CMakeLists.txt), while current [`tst_qpainter.cpp`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/painting/qpainter/tst_qpainter.cpp) does not directly reference these filenames.  
- Nearby code context for ellipse behavior is programmatic assertions in `drawEllipse()` / `drawClippedEllipse()` (`tst_qpainter.cpp` around lines `1423-1512`), not image-baseline comparisons.

