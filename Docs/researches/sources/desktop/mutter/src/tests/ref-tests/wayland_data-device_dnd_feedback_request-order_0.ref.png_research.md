# Research: sources/desktop/mutter/src/tests/ref-tests/wayland_data-device_dnd_feedback_request-order_0.ref.png

Source group: `group-011683-58ddf5d1681a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_transform_3_1.ref.png`
- **Purpose**: Golden image for native-backend cursor transform scenario `3`, variant `1`.
- **Key config/symbols**: PNG `ref` artifact; naming encodes backend=`native`, feature=`cursor_transform`, case=`3_1`; IHDR indicates ~`1920x1080`.
- **Integration / risks / study notes**: Used by ref-test pixel diff; fragile to GPU/driver sampling differences and cursor hotspot math regressions.

### `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_transform_3_2.ref.png`
- **Purpose**: Golden image for native cursor transform case `3`, variant `2`.
- **Key config/symbols**: Same test family as above; case token `3_2`; ~`1920x1080`.
- **Integration / risks / study notes**: Validates second expected orientation/placement outcome for case `3`; updates likely needed when transform pipeline changes.

### `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_transform_4_0.ref.png`
- **Purpose**: Baseline output for cursor transform case `4`, variant `0`.
- **Key config/symbols**: `backends_native_cursor_transform_*`; case id `4_0`; ~`1440x1020`.
- **Integration / risks / study notes**: Confirms transform behavior under another geometry set; sensitive to scaling/rounding differences.

### `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_transform_4_1.ref.png`
- **Purpose**: Baseline output for case `4`, variant `1`.
- **Key config/symbols**: Same family; id `4_1`; ~`1440x1020`.
- **Integration / risks / study notes**: Complements `4_0`/`4_2` to cover multiple expected states; risk of false diffs from antialiasing changes.

### `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_transform_4_2.ref.png`
- **Purpose**: Baseline output for case `4`, variant `2`.
- **Key config/symbols**: Case id `4_2`; ~`1440x1020`.
- **Integration / risks / study notes**: Final expected output in case-4 set; check together with `_4_0/_4_1` when triaging failures.

### `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_transform_5_0.ref.png`
- **Purpose**: Baseline output for cursor transform case `5`, variant `0`.
- **Key config/symbols**: Case id `5_0`; ~`1440x1020`.
- **Integration / risks / study notes**: Covers another transform mode/path; likely tied to rotation/flip combinations.

### `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_transform_5_1.ref.png`
- **Purpose**: Baseline output for case `5`, variant `1`.
- **Key config/symbols**: Case id `5_1`; ~`1440x1020`.
- **Integration / risks / study notes**: Paired with `5_0/5_2` to validate multiple expected cursor positions.

### `sources/desktop/mutter/src/tests/ref-tests/backends_native_cursor_transform_5_2.ref.png`
- **Purpose**: Baseline output for case `5`, variant `2`.
- **Key config/symbols**: Case id `5_2`; ~`1440x1020`.
- **Integration / risks / study notes**: Detects regressions in final case-5 permutation; review cursor origin + clipping logic if mismatch appears.

### `sources/desktop/mutter/src/tests/ref-tests/backends_native_virtual-monitor_create_0.ref.png`
- **Purpose**: Golden output for native virtual monitor creation test, sample `0`.
- **Key config/symbols**: `virtual-monitor_create`; small image (~`80x60`) suggests synthetic/simple scene.
- **Integration / risks / study notes**: Verifies monitor creation rendering path; low-res tests are sensitive to off-by-one rounding.

### `sources/desktop/mutter/src/tests/ref-tests/backends_native_virtual-monitor_create_1.ref.png`
- **Purpose**: Second golden output for virtual monitor create flow.
- **Key config/symbols**: Variant `1`; ~`80x60`.
- **Integration / risks / study notes**: Likely captures alternate state (post-create/update); compare with `_0` during failures.

### `sources/desktop/mutter/src/tests/ref-tests/tests_ref-test_sanity_0.ref.png`
- **Purpose**: General ref-test sanity baseline frame `0`.
- **Key config/symbols**: `tests_ref-test_sanity`; ~`100x100`.
- **Integration / risks / study notes**: Smoke-check for harness/render determinism before specialized cases.

### `sources/desktop/mutter/src/tests/ref-tests/tests_ref-test_sanity_1.ref.png`
- **Purpose**: General ref-test sanity baseline frame `1`.
- **Key config/symbols**: Variant `1`; ~`100x100`.
- **Integration / risks / study notes**: Confirms multi-step sanity sequence; if this fails broadly, suspect test environment drift.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_buffer_shm-destroy-before-release_0.ref.png`
- **Purpose**: Wayland SHM buffer lifecycle baseline (destroy-before-release), frame `0`.
- **Key config/symbols**: Encodes protocol ordering edge case in filename; ~`640x480`.
- **Integration / risks / study notes**: Guards against use-after-free/release-order bugs; timing-dependent regressions may surface here.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_buffer_shm-destroy-before-release_1.ref.png`
- **Purpose**: Second expected frame for SHM destroy-before-release.
- **Key config/symbols**: Variant `1`; ~`640x480`.
- **Integration / risks / study notes**: Complements `_0` for sequence correctness; failures can indicate buffer refcount/cleanup issues.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_buffer_single-pixel-buffer_0.ref.png`
- **Purpose**: Reference for single-pixel-buffer protocol behavior, variant `0`.
- **Key config/symbols**: `single-pixel-buffer`; ~`640x480`; likely tests compositor expansion of 1px source.
- **Integration / risks / study notes**: Sensitive to color-space conversion and scaling rules.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_buffer_single-pixel-buffer_1.ref.png`
- **Purpose**: Single-pixel-buffer reference variant `1`.
- **Key config/symbols**: Indexed case set `_0.._8`.
- **Integration / risks / study notes**: Used to validate another transform/placement/alpha permutation.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_buffer_single-pixel-buffer_2.ref.png`
- **Purpose**: Single-pixel-buffer reference variant `2`.
- **Key config/symbols**: Same protocol family.
- **Integration / risks / study notes**: Checks compositor consistency across variant matrix.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_buffer_single-pixel-buffer_3.ref.png`
- **Purpose**: Single-pixel-buffer reference variant `3`.
- **Key config/symbols**: Case id `_3`.
- **Integration / risks / study notes**: Detects sampling/filtering regressions.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_buffer_single-pixel-buffer_4.ref.png`
- **Purpose**: Single-pixel-buffer reference variant `4`.
- **Key config/symbols**: Case id `_4`.
- **Integration / risks / study notes**: Useful when debugging viewporter-like scaling interactions.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_buffer_single-pixel-buffer_5.ref.png`
- **Purpose**: Single-pixel-buffer reference variant `5`.
- **Key config/symbols**: Case id `_5`.
- **Integration / risks / study notes**: Protects against blend/opacity mismatches from tiny source buffers.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_buffer_single-pixel-buffer_6.ref.png`
- **Purpose**: Single-pixel-buffer reference variant `6`.
- **Key config/symbols**: Case id `_6`.
- **Integration / risks / study notes**: Helps isolate backend-specific interpretation changes.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_buffer_single-pixel-buffer_7.ref.png`
- **Purpose**: Single-pixel-buffer reference variant `7`.
- **Key config/symbols**: Case id `_7`.
- **Integration / risks / study notes**: Part of full permutation coverage; compare neighboring indices for pattern.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_buffer_single-pixel-buffer_8.ref.png`
- **Purpose**: Single-pixel-buffer reference variant `8`.
- **Key config/symbols**: Case id `_8` (end of set).
- **Integration / risks / study notes**: Final guard in this matrix; if only this one fails, likely case-specific transform/anchor issue.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_buffer_transform_0.ref.png`
- **Purpose**: Wayland buffer transform baseline variant `0`.
- **Key config/symbols**: `buffer_transform`; ~`640x480`.
- **Integration / risks / study notes**: Validates compositor handling of wl_buffer transform metadata.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_buffer_transform_1.ref.png`
- **Purpose**: Buffer transform baseline variant `1`.
- **Key config/symbols**: Case id `_1`.
- **Integration / risks / study notes**: Usually another orientation/rotation expected output.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_buffer_transform_2.ref.png`
- **Purpose**: Buffer transform baseline variant `2`.
- **Key config/symbols**: Case id `_2`.
- **Integration / risks / study notes**: Detects mismatch in transform mapping matrix.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_buffer_transform_3.ref.png`
- **Purpose**: Buffer transform baseline variant `3`.
- **Key config/symbols**: Case id `_3`.
- **Integration / risks / study notes**: Useful for flip+rotate combination regressions.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_buffer_transform_4.ref.png`
- **Purpose**: Buffer transform baseline variant `4`.
- **Key config/symbols**: Case id `_4`.
- **Integration / risks / study notes**: Part of transform coverage set; watch for off-by-one edge pixels.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_buffer_transform_5.ref.png`
- **Purpose**: Buffer transform baseline variant `5`.
- **Key config/symbols**: Case id `_5`.
- **Integration / risks / study notes**: Tracks additional transform permutation output.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_buffer_transform_6.ref.png`
- **Purpose**: Buffer transform baseline variant `6`.
- **Key config/symbols**: Case id `_6`.
- **Integration / risks / study notes**: Can fail with backend-specific coordinate interpretation drift.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_buffer_transform_7.ref.png`
- **Purpose**: Buffer transform baseline variant `7`.
- **Key config/symbols**: Case id `_7` (end of transform set).
- **Integration / risks / study notes**: Final transform guard; check alongside all `_0.._7` for systemic vs isolated failures.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_buffer_ycbcr-basic_0.ref.png`
- **Purpose**: YCbCr buffer basic-path reference variant `0`.
- **Key config/symbols**: `ycbcr-basic`; ~`640x480`.
- **Integration / risks / study notes**: Verifies color conversion path correctness (YCbCr→display space).

### `sources/desktop/mutter/src/tests/ref-tests/wayland_buffer_ycbcr-basic_1.ref.png`
- **Purpose**: YCbCr basic reference variant `1`.
- **Key config/symbols**: Case id `_1`.
- **Integration / risks / study notes**: Detects conversion/range matrix differences.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_buffer_ycbcr-basic_2.ref.png`
- **Purpose**: YCbCr basic reference variant `2`.
- **Key config/symbols**: Case id `_2`.
- **Integration / risks / study notes**: Useful for limited/full range handling regressions.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_buffer_ycbcr-basic_3.ref.png`
- **Purpose**: YCbCr basic reference variant `3`.
- **Key config/symbols**: Case id `_3`.
- **Integration / risks / study notes**: May isolate chroma siting or channel-order issues.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_buffer_ycbcr-basic_4.ref.png`
- **Purpose**: YCbCr basic reference variant `4`.
- **Key config/symbols**: Case id `_4`.
- **Integration / risks / study notes**: Helps verify stability across multi-variant YCbCr inputs.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_buffer_ycbcr-basic_5.ref.png`
- **Purpose**: YCbCr basic reference variant `5`.
- **Key config/symbols**: Case id `_5`.
- **Integration / risks / study notes**: Protects conversion path against precision/rounding drift.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_buffer_ycbcr-basic_6.ref.png`
- **Purpose**: YCbCr basic reference variant `6`.
- **Key config/symbols**: Case id `_6`.
- **Integration / risks / study notes**: Valuable for cross-GPU color pipeline consistency checks.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_buffer_ycbcr-basic_7.ref.png`
- **Purpose**: YCbCr basic reference variant `7`.
- **Key config/symbols**: Case id `_7`.
- **Integration / risks / study notes**: Detects late-stage chroma/alpha blending regressions.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_buffer_ycbcr-basic_8.ref.png`
- **Purpose**: YCbCr basic reference variant `8`.
- **Key config/symbols**: Case id `_8` (end of set).
- **Integration / risks / study notes**: Final expected output in YCbCr matrix; often checked after color-management changes.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_color-representation_premult-reftest_0.ref.png`
- **Purpose**: Premultiplied-alpha color representation reference.
- **Key config/symbols**: `color-representation_premult`; ~`640x480`.
- **Integration / risks / study notes**: Guards alpha premultiplication correctness; high risk of subtle blend regressions.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_cursor_delayed_0.ref.png`
- **Purpose**: Delayed cursor update sequence reference frame `0`.
- **Key config/symbols**: `cursor_delayed`; ~`640x480`.
- **Integration / risks / study notes**: Validates timing/deferral behavior in cursor commit path.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_cursor_delayed_1.ref.png`
- **Purpose**: Delayed cursor update sequence frame `1`.
- **Key config/symbols**: Variant `1`.
- **Integration / risks / study notes**: Confirms intermediate state progression, not just final state.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_cursor_delayed_2.ref.png`
- **Purpose**: Delayed cursor update sequence frame `2`.
- **Key config/symbols**: Variant `2`.
- **Integration / risks / study notes**: Helps detect ordering bugs in frame callbacks/cursor surfaces.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_cursor_delayed_3.ref.png`
- **Purpose**: Delayed cursor update sequence frame `3`.
- **Key config/symbols**: Variant `3` (end of set).
- **Integration / risks / study notes**: Final guard for deferred-cursor state machine.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_cursor_shape_0.ref.png`
- **Purpose**: Cursor shape protocol/reference variant `0`.
- **Key config/symbols**: `cursor_shape`; ~`640x480`.
- **Integration / risks / study notes**: Verifies default shape selection/rendering.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_cursor_shape_1.ref.png`
- **Purpose**: Cursor shape reference variant `1`.
- **Key config/symbols**: Variant `1`.
- **Integration / risks / study notes**: Ensures alternate shape mapping is stable.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_cursor_shape_2.ref.png`
- **Purpose**: Cursor shape reference variant `2`.
- **Key config/symbols**: Variant `2`.
- **Integration / risks / study notes**: Detects cursor-theme/shape-ID mapping regressions.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_cursor_shape_3.ref.png`
- **Purpose**: Cursor shape reference variant `3`.
- **Key config/symbols**: Variant `3` (final).
- **Integration / risks / study notes**: Completes cursor-shape coverage matrix.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_data-device_dnd_feedback_request-order_0.ref.png`
- **Purpose**: DnD feedback request-order reference frame `0`.
- **Key config/symbols**: `data-device_dnd_feedback_request-order`; ~`640x480`.
- **Integration / risks / study notes**: Checks protocol-event ordering and visual feedback consistency.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_data-device_dnd_feedback_request-order_1.ref.png`
- **Purpose**: DnD feedback request-order reference frame `1`.
- **Key config/symbols**: Variant `1`.
- **Integration / risks / study notes**: Complements `_0` for sequence verification; race conditions often show as only-one-frame mismatch.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_data-device_dnd_feedback_reuse-icon_0.ref.png`
- **Purpose**: DnD feedback icon-reuse scenario reference frame `0`.
- **Key config/symbols**: `dnd_feedback_reuse-icon`; ~`640x480`.
- **Integration / risks / study notes**: Guards icon-surface reuse behavior (no stale/freed surface artifacts).

### `sources/desktop/mutter/src/tests/ref-tests/wayland_data-device_dnd_feedback_reuse-icon_1.ref.png`
- **Purpose**: DnD feedback icon-reuse reference frame `1`.
- **Key config/symbols**: Variant `1`.
- **Integration / risks / study notes**: Ensures state transition after icon reuse remains visually/protocol-correct.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_stable-rounding-ref-test_1.ref.png`
- **Purpose**: Stable rounding behavior reference (variant `1`).
- **Key config/symbols**: `stable-rounding-ref-test`; ~`960x720`.
- **Integration / risks / study notes**: Critical for deterministic pixel placement across fractional coordinates.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_subsurface_corner-cases_0.ref.png`
- **Purpose**: Subsurface corner-case reference variant `0`.
- **Key config/symbols**: `subsurface_corner-cases`; ~`640x480`.
- **Integration / risks / study notes**: Covers edge behavior in parent/subsurface commit + positioning rules.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_subsurface_corner-cases_1.ref.png`
- **Purpose**: Subsurface corner-case reference variant `1`.
- **Key config/symbols**: Variant `1`.
- **Integration / risks / study notes**: Likely alternate ordering/offset case; compare with neighboring indices.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_subsurface_corner-cases_10.ref.png`
- **Purpose**: Subsurface corner-case reference variant `10`.
- **Key config/symbols**: Nonlinear index within same family.
- **Integration / risks / study notes**: Indicates broad case matrix; track index-specific semantics in client test source.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_subsurface_corner-cases_11.ref.png`
- **Purpose**: Subsurface corner-case reference variant `11`.
- **Key config/symbols**: Variant `11`.
- **Integration / risks / study notes**: Helps catch regressions in less-common subsurface edge paths.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_subsurface_corner-cases_12.ref.png`
- **Purpose**: Subsurface corner-case reference variant `12`.
- **Key config/symbols**: Variant `12`.
- **Integration / risks / study notes**: Often relevant when atomic commit behavior changes.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_subsurface_corner-cases_13.ref.png`
- **Purpose**: Subsurface corner-case reference variant `13`.
- **Key config/symbols**: Variant `13`.
- **Integration / risks / study notes**: Ensures continuity near end of corner-case set.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_subsurface_corner-cases_14.ref.png`
- **Purpose**: Subsurface corner-case reference variant `14`.
- **Key config/symbols**: Variant `14`.
- **Integration / risks / study notes**: Final high-index edge case; useful for stress behavior.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_subsurface_corner-cases_2.ref.png`
- **Purpose**: Subsurface corner-case reference variant `2`.
- **Key config/symbols**: Variant `2`.
- **Integration / risks / study notes**: Part of early corner-case set; good for baseline comparisons.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_subsurface_corner-cases_3.ref.png`
- **Purpose**: Subsurface corner-case reference variant `3`.
- **Key config/symbols**: Variant `3`.
- **Integration / risks / study notes**: Can expose parent-child damage/offset propagation bugs.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_subsurface_corner-cases_4.ref.png`
- **Purpose**: Subsurface corner-case reference variant `4`.
- **Key config/symbols**: Variant `4`.
- **Integration / risks / study notes**: Useful for z-order/stacking corner behavior verification.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_subsurface_corner-cases_5.ref.png`
- **Purpose**: Subsurface corner-case reference variant `5`.
- **Key config/symbols**: Variant `5`.
- **Integration / risks / study notes**: Helps detect synchronization/desynchronization mode regressions.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_subsurface_corner-cases_6.ref.png`
- **Purpose**: Subsurface corner-case reference variant `6`.
- **Key config/symbols**: Variant `6`.
- **Integration / risks / study notes**: Covers additional attach/commit ordering scenario(s).

### `sources/desktop/mutter/src/tests/ref-tests/wayland_subsurface_corner-cases_7.ref.png`
- **Purpose**: Subsurface corner-case reference variant `7`.
- **Key config/symbols**: Variant `7`.
- **Integration / risks / study notes**: Part of mid-matrix corner-case coverage.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_subsurface_corner-cases_8.ref.png`
- **Purpose**: Subsurface corner-case reference variant `8`.
- **Key config/symbols**: Variant `8`.
- **Integration / risks / study notes**: Useful when damage clipping behavior changes.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_subsurface_corner-cases_9.ref.png`
- **Purpose**: Subsurface corner-case reference variant `9`.
- **Key config/symbols**: Variant `9`.
- **Integration / risks / study notes**: Bridges early and high-index case groups; aids bisecting.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_toplevel_fixed-size-fullscreen_0.ref.png`
- **Purpose**: Toplevel fixed-size fullscreen behavior reference frame `0`.
- **Key config/symbols**: `toplevel_fixed-size-fullscreen`; ~`640x480`.
- **Integration / risks / study notes**: Verifies fullscreen handling when client size constraints are fixed.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_toplevel_fixed-size-fullscreen_1.ref.png`
- **Purpose**: Second frame for fixed-size fullscreen scenario.
- **Key config/symbols**: Variant `1`.
- **Integration / risks / study notes**: Confirms post-transition or alternate expected state.

### `sources/desktop/mutter/src/tests/ref-tests/wayland_toplevel_fullscreen-ref-test_1.ref.png`
- **Purpose**: General toplevel fullscreen reference frame `1`.
- **Key config/symbols**: `fullscreen-ref-test`; ~`640x480`.
- **Integration / risks / study notes**: Baseline for fullscreen compositing path; often impacted by monitor mode and geometry rounding changes.

