### CHUNK Notes — `sources/gaming/wine/dlls/ddraw/tests/ddraw2.c` (chunk-7f0e238ca6db-00004-of-00004)

**Purpose**
- This chunk is a long sequential invocation list of test routines, likely the tail of the file’s top-level test entrypoint.
- It orchestrates coverage across DirectDraw/Direct3D behavior areas (surface ops, palettes, blits, overlays, caps, device/state handling, viewport/render state, etc.).

**Important symbols / configuration**
- Direct test calls like `test_flip()`, `test_blt()`, `test_caps()`, `test_clear()`, `test_enum_devices()`, etc.
- Parameterized runner calls:
  - `run_for_each_device_type(test_rt_caps);`
  - `run_for_each_device_type(test_texture_wrong_caps);`
- No explicit configuration constants are shown in this chunk; behavior appears driven by call order and helper test functions defined elsewhere.

**Dependencies**
- Depends on many local test functions (`test_*`) and at least one iteration helper (`run_for_each_device_type`).
- Implicit dependency on shared test harness/runtime setup done earlier in file (not visible in this chunk).

**Integration role**
- Acts as the integration spine for the suite: executes all targeted scenarios in a fixed order.
- Includes both feature tests and regression-style edge tests (e.g., lock invalidation, lost device, cross-device blit, clipper behavior).

**Risks / maintenance concerns**
- Strong order dependence risk: sequential calls can hide inter-test coupling if shared state is not fully reset between tests.
- Adding/removing tests here can unintentionally affect later tests due to global device/window/graphics state.
- Duplicate-domain coverage exists (many similar blit/palette/surface tests), so failures may be noisy without clear grouping.

**Study notes**
- For deeper understanding, trace:
  1. Definition of this dispatcher function (likely the test entrypoint).
  2. `run_for_each_device_type()` to understand device matrix coverage.
  3. High-value stateful tests first: `test_lost_device`, `test_d3d_state_reset`, `test_multiple_devices`, `test_clipper_in_exclusive_fullscreen`.
- Useful categorization for review: surface lifecycle, format/palette, blit/overlay, device/caps, render-state/geometry, window/cooperative-level behavior.
