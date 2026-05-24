# Research: sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_transform_0_1.ref.png

Source group: `group-011682-8e59d6c35359`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_cursor-overlay_damage_0.ref.png`
- Purpose: Golden image for `/backends/cursor-overlay/damage`, validating that cursor-overlay movement only damages expected regions.
- Important symbols/configuration: `meta_test_cursor_overlay_damage()`, `meta_ref_test_verify_view_undamaged()`, virtual pointer moves `(50,50)->(50,50)->(75,75)`, 100x100 test monitor.
- Dependencies: `cursor-overlay-tests.c`, Clutter/Meta backend renderer, `meta-ref-test-utils.c` comparator.
- Integration role: CI reference for overlay-damage correctness in headless backend.
- Risks/study notes: Binary ref is opaque in review; any renderer/damage heuristic change may require controlled ref update. Metadata: `100x100`, RGB8, SHA256 `65858e...`.

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_cropping_0_0.ref.png`
- Purpose: Cropped viewport cursor baseline for case `i=0`.
- Important symbols/configuration: `/backends/native/cursor/cropping`, `CURSOR_SCALE_METHOD_VIEWPORT_CROPPED`, case `1920x1080`, scale `1.0`, `LOGICAL`, transform `NORMAL`, seq `0`.
- Dependencies: `cursor-tests.c` + `wayland-test-clients/cursor-tests-client.c` (`wp_viewport_set_source/destination`).
- Integration role: Golden for cropped cursor rendering/hotspot handling.
- Risks/study notes: Hash-identical to `cropping_1_0` (`cfb238...`), so logical vs physical layout matches at scale 1.0.

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_cropping_1_0.ref.png`
- Purpose: Cropped viewport cursor baseline for case `i=1`.
- Important symbols/configuration: case `1920x1080`, scale `1.0`, `PHYSICAL`, seq `0`.
- Dependencies: Same cropping pipeline as above.
- Integration role: Ensures physical layout path stays visually equivalent where expected.
- Risks/study notes: Exact duplicate of `cropping_0_0` (`cfb238...`); divergence would indicate layout-coordinate regression.

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_cropping_2_0.ref.png`
- Purpose: Cropped cursor baseline for high-DPI logical case.
- Important symbols/configuration: case `1920x1080`, scale `2.0`, `LOGICAL`, seq `0`.
- Dependencies: Cropped viewport path + scale fraction from test driver (`scale-num/denom`).
- Integration role: Verifies cropped source rectangle + destination sizing at scale 2.
- Risks/study notes: Unique hash `60e070...`; sensitive to rounding/hotspot math changes.

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_cropping_3_0.ref.png`
- Purpose: Cropped cursor baseline for high-DPI physical layout case.
- Important symbols/configuration: case `1920x1080`, scale `2.0`, `PHYSICAL`, seq `0`.
- Dependencies: Same as `2_0` with different pointer positioning basis.
- Integration role: Checks physical-coordinate path under cropped viewport scaling.
- Risks/study notes: Unique hash `75a8ea...`; close to `2_0` in size but not identical.

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_cropping_4_0.ref.png`
- Purpose: Cropped cursor baseline for fractional scale case.
- Important symbols/configuration: case `1440x900`, scale `1.5`, `LOGICAL`, seq `0`.
- Dependencies: Cursor theme sizing via `ceil(scale)` and viewport source/destination mapping.
- Integration role: Guards fractional-scale cropped rendering.
- Risks/study notes: Unique hash `e66c28...`, resolution `1440x900`.

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_cropping_5_0.ref.png`
- Purpose: Cropped cursor baseline for larger fractional scale case.
- Important symbols/configuration: case `1440x900`, scale `2.25`, `LOGICAL`, seq `0`.
- Dependencies: Same cropped method with stronger scaling factor.
- Integration role: Regression guard for hotspot/rounding at non-integer high scale.
- Risks/study notes: Unique hash `c2b5fd...`; likely first to fail on rounding policy changes.

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_scaling_0_0.ref.png`
- Purpose: Scaling baseline seq `0` for case `i=0`.
- Important symbols/configuration: case `1920x1080`, scale `1.0`, `LOGICAL`; seq `0` is reused by compositor cursor + client `viewport` + `shape`.
- Dependencies: `meta_ref_test_verify_view`, `test_client_cursor()` (`viewport`, `shape`).
- Integration role: Canonical expected cursor appearance for reference path.
- Risks/study notes: Hash shared with `0_1/1_0/1_1` (`b52f71...`), so several permutations intentionally collapse.

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_scaling_0_1.ref.png`
- Purpose: Scaling baseline seq `1` for case `i=0` (`buffer-scale` client method).
- Important symbols/configuration: `CURSOR_SCALE_METHOD_BUFFER_SCALE`, same monitor as `0_0`.
- Dependencies: Wayland buffer scale path (`wl_surface_set_buffer_scale`).
- Integration role: Validates buffer-scale rendering matches expected hotspot/scaling.
- Risks/study notes: Same hash as `0_0`; buffer-scale and seq0 output are currently equivalent here.

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_scaling_1_0.ref.png`
- Purpose: Scaling seq `0` for case `i=1`.
- Important symbols/configuration: `1920x1080`, scale `1.0`, `PHYSICAL`.
- Dependencies: Logical/physical pointer placement branch in `setup_test_case()`.
- Integration role: Physical-mode counterpart of case 0.
- Risks/study notes: Same hash as `0_0` and `0_1`.

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_scaling_1_1.ref.png`
- Purpose: Scaling seq `1` for case `i=1` (`buffer-scale`).
- Important symbols/configuration: physical layout, scale 1.0.
- Dependencies: same buffer-scale cursor client path.
- Integration role: Ensures physical layout does not alter expected buffer-scale visual.
- Risks/study notes: Same hash as all `scale=1.0` scaling refs above.

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_scaling_2_0.ref.png`
- Purpose: Scaling seq `0` for case `i=2`.
- Important symbols/configuration: `1920x1080`, scale `2.0`, `LOGICAL`.
- Dependencies: viewport/shape reuse seq0; screen-cast verification also runs for same seq.
- Integration role: Baseline for high-DPI logical scaling.
- Risks/study notes: Hash equals `2_1` (`38af06...`), indicating seq0 and buffer-scale align in this case.

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_scaling_2_1.ref.png`
- Purpose: Scaling seq `1` for case `i=2` (`buffer-scale`).
- Important symbols/configuration: scale 2.0 logical.
- Dependencies: buffer-scale path and cursor theme effective size calculation.
- Integration role: Confirms scale-2 buffer-scale mapping.
- Risks/study notes: Duplicate of `2_0`.

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_scaling_3_0.ref.png`
- Purpose: Scaling seq `0` for case `i=3`.
- Important symbols/configuration: `1920x1080`, scale `2.0`, `PHYSICAL`.
- Dependencies: physical pointer coordinate branch.
- Integration role: High-DPI physical counterpart baseline.
- Risks/study notes: Hash equals `3_1` (`199ebc...`).

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_scaling_3_1.ref.png`
- Purpose: Scaling seq `1` for case `i=3` (`buffer-scale`).
- Important symbols/configuration: same monitor config as `3_0`.
- Dependencies: buffer-scale client.
- Integration role: Confirms physical mode stays consistent across seq0/seq1.
- Risks/study notes: Duplicate of `3_0`.

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_scaling_4_0.ref.png`
- Purpose: Scaling seq `0` for case `i=4`.
- Important symbols/configuration: `1440x900`, scale `1.5`, `LOGICAL`.
- Dependencies: fractional scale handling and viewport/shape seq reuse.
- Integration role: Fractional-scale baseline.
- Risks/study notes: Hash equals `4_1` (`d25c2f...`).

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_scaling_4_1.ref.png`
- Purpose: Scaling seq `1` for case `i=4`.
- Important symbols/configuration: buffer-scale with fractional source scale.
- Dependencies: `ceilf(scale)` impact on theme buffer.
- Integration role: Ensures no visual drift vs seq0 at scale 1.5.
- Risks/study notes: Duplicate of `4_0`.

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_scaling_5_0.ref.png`
- Purpose: Scaling seq `0` for case `i=5`.
- Important symbols/configuration: `1440x900`, scale `2.25`, `LOGICAL`.
- Dependencies: high fractional scale math for hotspot and destination.
- Integration role: Stress case for non-integer high DPI.
- Risks/study notes: Unique hash `a999ba...`; unlike several earlier pairs, not equal to seq1.

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_scaling_5_1.ref.png`
- Purpose: Scaling seq `1` for case `i=5` (`buffer-scale`).
- Important symbols/configuration: same monitor as `5_0`, buffer-scale method.
- Dependencies: ceil-based buffer scaling path.
- Integration role: Confirms method-specific output at scale 2.25.
- Risks/study notes: Unique hash `bf08c2...`, distinct from `5_0` -> intentional method difference likely.

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_transform_0_0.ref.png`
- Purpose: Transform test seq `0` for case `i=0`.
- Important symbols/configuration: `1920x1080`, scale `1.0`, `LOGICAL`, transform `90°`, method `buffer-scale`.
- Dependencies: `wl_surface_set_buffer_transform`, transformed hotspot calculation.
- Integration role: Baseline for rotated cursor via buffer-scale.
- Risks/study notes: Hash shared with `0_1/1_0/1_1` (`b96cf0...`).

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_transform_0_1.ref.png`
- Purpose: Transform seq `1` for case `i=0`.
- Important symbols/configuration: same case, method `viewport`.
- Dependencies: viewport destination path under transform.
- Integration role: Verifies viewport method matches expected rotated output.
- Risks/study notes: Exact duplicate of `0_0`.

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_transform_0_2.ref.png`
- Purpose: Transform seq `2` for case `i=0`.
- Important symbols/configuration: method `viewport-cropped`, cursor `move`, transform `90°`.
- Dependencies: viewport source crop + transformed hotspot.
- Integration role: Validates rotated cropped-cursor path.
- Risks/study notes: Hash equals `1_2` (`fd4ea1...`).

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_transform_1_0.ref.png`
- Purpose: Transform seq `0` for case `i=1`.
- Important symbols/configuration: `1920x1080`, scale `1.0`, `PHYSICAL`, transform `90°`, buffer-scale.
- Dependencies: physical layout mode in test setup.
- Integration role: Physical counterpart for rotated buffer-scale.
- Risks/study notes: Duplicate of `0_0`.

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_transform_1_1.ref.png`
- Purpose: Transform seq `1` for case `i=1`.
- Important symbols/configuration: same case, method `viewport`.
- Dependencies: transformed viewport path.
- Integration role: Confirms physical/layout branch does not change this output.
- Risks/study notes: Duplicate of `0_1`/`1_0`.

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_transform_1_2.ref.png`
- Purpose: Transform seq `2` for case `i=1` (viewport-cropped move cursor).
- Important symbols/configuration: scale 1.0 physical, transform 90°.
- Dependencies: cropped viewport + hotspot transform.
- Integration role: Physical counterpart of `0_2`.
- Risks/study notes: Duplicate of `0_2`.

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_transform_2_0.ref.png`
- Purpose: Transform seq `0` for case `i=2`.
- Important symbols/configuration: `1920x1080`, scale `2.0`, `LOGICAL`, transform `90°`, buffer-scale.
- Dependencies: transformed hotspot + scale-2 buffer-scale rounding.
- Integration role: High-DPI rotated baseline (buffer-scale).
- Risks/study notes: Unique hash `90da5e...`; sensitive to rounding policy.

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_transform_2_1.ref.png`
- Purpose: Transform seq `1` for case `i=2`.
- Important symbols/configuration: same case, method `viewport`.
- Dependencies: transformed viewport destination sizing at scale 2.
- Integration role: Method comparison point against `2_0`.
- Risks/study notes: Unique hash `e972b9...` (not equal to `2_0`).

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_transform_2_2.ref.png`
- Purpose: Transform seq `2` for case `i=2`.
- Important symbols/configuration: same case, method `viewport-cropped`, cursor `move`.
- Dependencies: cropped source rectangle under transform + scale.
- Integration role: Rotated cropped cursor validation at high DPI.
- Risks/study notes: Unique hash `724a6a...`.

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_transform_3_0.ref.png`
- Purpose: Transform seq `0` for case `i=3`.
- Important symbols/configuration: `1920x1080`, scale `2.0`, `PHYSICAL`, transform `90°`, buffer-scale.
- Dependencies: physical layout + transformed hotspot path.
- Integration role: Physical high-DPI rotated baseline.
- Risks/study notes: Unique hash `f932e9...`.

### FILE: `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_transform_3_1.ref.png`
- Purpose: Transform seq `1` for case `i=3`.
- Important symbols/configuration: same case, method `viewport`.
- Dependencies: viewport transform path with physical layout coordinates.
- Integration role: Confirms viewport-specific expected output in case 3.
- Risks/study notes: Unique hash `4c22a2...`; if only this file fails, likely viewport transform/hotspot logic issue.

