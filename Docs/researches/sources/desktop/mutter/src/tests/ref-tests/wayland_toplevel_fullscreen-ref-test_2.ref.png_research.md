# Research: sources/desktop/mutter/src/tests/ref-tests/wayland_toplevel_fullscreen-ref-test_2.ref.png

Source group: `group-011684-7a3ba32ac927`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/src/tests/ref-tests/wayland_toplevel_fullscreen-ref-test_2.ref.png`

- **Purpose:** Golden reference frame for step `2` of Mutter Wayland fullscreen reftest (`/wayland/toplevel/fullscreen-ref-test`), used for pixel comparison in CI/local test runs.
- **Important symbols/configuration:** Sequence mapping comes from `meta_ref_test_verify_view(..., test_seq_no=2, ...)` in [wayland-fullscreen-test.c#L151](\/home\/sansha\/Github\/learn_archlinux\/sources\/desktop\/mutter\/src\/tests\/wayland-fullscreen-test.c#L151). Path generation is `ref-tests/%s_%d.ref.png` in [meta-ref-test-utils.c#L326](\/home\/sansha\/Github\/learn_archlinux\/sources\/desktop\/mutter\/src\/tests\/meta-ref-test-utils.c#L326). Update behavior is controlled by `MUTTER_REF_TEST_UPDATE` / `MUTTER_REF_TEST_ENSURE_ONLY` in [meta-ref-test.c#L19](\/home\/sansha\/Github\/learn_archlinux\/sources\/desktop\/mutter\/src\/tests\/meta-ref-test.c#L19).
- **Dependencies:** Consumed by the ref-test stack (`meta_ref_test_verify_view` → image capture via COGL/Cairo in [meta-ref-test.c#L58](\/home\/sansha\/Github\/learn_archlinux\/sources\/desktop\/mutter\/src\/tests\/meta-ref-test.c#L58) and compare logic in [meta-ref-test-utils.c#L305](\/home\/sansha\/Github\/learn_archlinux\/sources\/desktop\/mutter\/src\/tests\/meta-ref-test-utils.c#L305)).
- **Integration role:** Represents the post-`unmake_fullscreen` + moved window state (`10x10` at `x=12,y=13`) asserted in [wayland-fullscreen-test.c#L142](\/home\/sansha\/Github\/learn_archlinux\/sources\/desktop\/mutter\/src\/tests\/wayland-fullscreen-test.c#L142).
- **Verified file facts:** PNG, `640x480`, RGB 8-bit non-interlaced, size `181,533` bytes, SHA-256 `80c8f64fa9dc538b90c5ad76ed3fcb0b754b12af6349c0c00e081f9ed8b496c1`.
- **Risks:** Sensitive to compositor/rendering drift (AA, color math, backend differences). Binary artifact is large; churn can inflate repo history.
- **Study notes:** This file has high compressed payload (`IDAT` length `0x2000` first chunk shown), consistent with a visually detailed/non-uniform frame; exact pixels require image rendering tools.

## FILE: `sources/desktop/mutter/src/tests/ref-tests/wayland_toplevel_fullscreen-ref-test_3.ref.png`

- **Purpose:** Golden reference frame for step `3` of the same fullscreen reftest, validating the state after re-entering fullscreen.
- **Important symbols/configuration:** Sequence mapping from `meta_ref_test_verify_view(..., test_seq_no=3, ...)` in [wayland-fullscreen-test.c#L166](\/home\/sansha\/Github\/learn_archlinux\/sources\/desktop\/mutter\/src\/tests\/wayland-fullscreen-test.c#L166). Same ref-path/update mechanisms as above.
- **Dependencies:** Same ref-test capture/compare pipeline; mismatch handling uses fuzzy GL tolerance in [meta-ref-test-utils.c#L371](\/home\/sansha\/Github\/learn_archlinux\/sources\/desktop\/mutter\/src\/tests\/meta-ref-test-utils.c#L371).
- **Integration role:** Represents the final state after `meta_window_make_fullscreen()` and fullscreen ack loop in [wayland-fullscreen-test.c#L155](\/home\/sansha\/Github\/learn_archlinux\/sources\/desktop\/mutter\/src\/tests\/wayland-fullscreen-test.c#L155).
- **Verified file facts:** PNG, `640x480`, RGB 8-bit non-interlaced, size `1,043` bytes, SHA-256 `7a3e1dc36a8f0646b18affb1e83ef900293dbc16bfebca3cb45303543e64f352`.
- **Risks:** Very small binary indicates extremely compressible content; even tiny visual perturbations can cause ref mismatch despite small file size. Same renderer/environment sensitivity as other reftests.
- **Study notes:** The tiny `IDAT` (`0x03c8`) strongly suggests near-uniform output (inference from compression, not direct pixel inspection). Suitable as a sentinel for regressions in fullscreen transition end-state.

