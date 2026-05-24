# Research: sources/graphics/xserver/test/damage/primitives.c

Source group: `group-022524-680b14320f50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/test/damage/meson.build`
- Purpose: Conditionally builds and registers the `damage-primitives` test binary for XDamage primitive coverage.
- Important symbols/configuration: `xcb_dep` and `xcb_damage_dep` are optional (`required: false`); build/test only happens when `get_option('xvfb')` is enabled and both deps are found.
- Dependencies: Meson `dependency('xcb')`, `dependency('xcb-damage')`, plus test harness symbols `simple_xinit` and `xvfb_server` provided by surrounding test infrastructure.
- Integration role: Produces executable from `primitives.c` and runs it via `test('damage-primitives', simple_xinit, args: [damage_primitives, '--', xvfb_server])`, so it executes inside an Xvfb-backed X server session.
- Risks: Missing deps or disabled `xvfb` silently skip coverage; CI may appear green while this test never runs.
- Study notes: This file is only wiring. Behavioral logic, assertions, and failure modes live entirely in `primitives.c`.

## `sources/graphics/xserver/test/damage/primitives.c`
- Purpose: Verifies that X server Damage extension reports at least all actually modified pixels for several core drawing primitives.
- Important symbols/configuration: `struct test_setup` carries connection, drawable state, baseline image, and bitmasks; test image size is fixed at `32x32`; `expected[32]` and `damaged[32]` encode per-pixel damage bits (1024 pixels total).
- Important functions: `get_image()` snapshots drawable pixels; `compute_expected_damage()` diffs against baseline; `collect_damage()` drains X events; `damage_event_handle()` marks reported rectangles; `damage_test()` sets up pixmap+damage, runs primitive, compares expected vs reported; `create_start_pixmap()` seeds deterministic initial content.
- Primitive coverage: `xcb_poly_point` (origin/previous), `xcb_poly_line` (origin/previous), `xcb_poly_fill_rectangle`, `xcb_poly_rectangle`, `xcb_poly_segment`.
- Dependencies: libc (`assert`, stdio/stdlib/string), XCB core API, XCB Damage extension (`xcb/damage.h`), and an X server with Damage support.
- Integration role: Standalone executable invoked by Meson test harness under Xvfb; exits `77` when XDamage unavailable (skip), `1` on mismatch/error, `0` on pass.
- Risks: Heavy reliance on `assert` (debug-only style); assumes 24-bit depth and 4 bytes/pixel; limited runtime error checks (e.g., null replies/connection errors); uses hardcoded MORE-bit test `event->level & 0x80` due missing XCB constant; validates missed-damage only (does not fail on extra/over-reported damage); potential out-of-bounds if a damage rectangle ever arrives outside drawable bounds.
- Study notes: Good minimal oracle pattern (render-then-diff baseline vs output). If extending coverage, add more primitive ops and consider checks for false positives, bounds validation, and explicit handling of XCB error paths.

