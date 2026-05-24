# Research: sources/graphics/xserver/test/bugs/meson.build

Source group: `group-022523-b5f0db438eb1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/xserver/test/bugs/bug1354.c`

**Purpose**
- Regression test for Xorg/Xephyr glamor color correctness (bug 1354 context).
- Draws solid colors in a Xephyr window, samples center pixel there, then samples corresponding pixel from a “reference” server root window, and compares.

**Important symbols / configuration**
- `WIDTH`, `HEIGHT` = `300`.
- `test_pixels[3]` = `{0xff0000, 0x00ff00, 0x0000ff}` (RGB primaries).
- CLI options:
  - `-t <display>`: test display (Xephyr).
  - `-r <display>`: reference display (e.g., Xvfb).
- Key functions:
  - `draw_display_pixel(...)`: fills full test window with `pixel_color`.
  - `get_display_pixel(...)`: grabs `WIDTH x HEIGHT` image and returns center pixel.
- Pass criterion: all 3 color comparisons match (`result == 3`).

**Dependencies**
- XCB stack: `xcb`, `xcb_aux`, `xcb_image`.
- Standard C/POSIX: `getopt`, `sleep`, stdlib/stdio.

**Integration role**
- Standalone test binary invoked by Meson test harness (via `simple_xinit`) with two X displays.
- Intended to validate end-to-end rendering/presentation behavior across nested server + reference server.

**Risks / fragility**
- Uses `sleep(1)` for synchronization; timing-based and environment-sensitive.
- `xcb_image_get` format is `XCB_IMAGE_FORMAT_XY_PIXMAP`; pixel interpretation can vary with depth/visual/endianness assumptions.
- No explicit cleanup (`xcb_disconnect`, freeing images/GC), acceptable for short-lived test but not ideal.
- Minimal argument validation (could print `(null)` displays and still attempt connect).

**Study notes**
- The comparison target on reference server is `screen2->root` center pixel; correctness depends on test harness arranging display composition so expected color appears there.
- `result += (pixel_server1 == pixel_server2)` gives partial pass count; final exit is strict all-or-nothing.

---

### FILE: `sources/graphics/xserver/test/bugs/meson.build`

**Purpose**
- Conditionally builds and registers `bug1354` test variants for Xephyr glamor backends (`-gl`, `-gles2`, `-gles3`).

**Important symbols / configuration**
- Dependencies (all optional discovery): `xcb`, `xcb-image`, `xcb-util`.
- Guard conditions before building/running:
  - `get_option('xvfb')`
  - `get_option('xephyr')`
  - `build_glamor`
  - all three XCB deps found.
- `xvfb_args` configures reference server screen: `1280x1024x24`.
- Test matrix:
  - `['-gl', ':201', ':200']`
  - `['-gles2', ':199', ':198']`
  - `['-gles3', ':203', ':202']`
- Test suite naming: `xephyr-glamor<backend>`, timeout `300s`.

**Dependencies**
- Meson test infrastructure plus external helpers/binaries implied in parent scope:
  - `simple_xinit`, `xephyr_server`, `xvfb_server`.
- Runtime requires working Xephyr/Xvfb and glamor-capable setup.

**Integration role**
- Wires the C regression program into CI/test automation with per-backend display pairs.
- Launches nested server stack and passes `-t`/`-r` display IDs to `bug1354`.

**Risks / fragility**
- Hardcoded display numbers (`:198`–`:203`) may conflict in parallel/shared CI environments.
- Test availability is highly conditional; silent skip if options/deps missing.
- Timeout is generous but still potentially flaky with slow GPU/software GL setups.

**Study notes**
- The `'----'` and `'--'` argument separators indicate multi-layer launcher parsing (`simple_xinit` plus nested server command split).
- This file is the orchestration layer; rendering correctness logic lives entirely in `bug1354.c`.

