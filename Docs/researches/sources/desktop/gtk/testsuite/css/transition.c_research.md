# Research: sources/desktop/gtk/testsuite/css/transition.c

Source group: `group-010729-612b054c1803`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/css/api.c`
- **Purpose:** Regression test for `GtkCssProvider` byte-loading API when CSS input is not NUL-terminated.
- **Important symbols/config:** `gtk_css_provider_load_data_not_null_terminated`, `gtk_css_provider_load_from_bytes`, static 3-byte CSS payload `*{}` via `GBytes`.
- **Dependencies:** Public GTK/GLib testing stack (`gtk/gtk.h`, `gtk_test_init`, `g_test_add_func`, `g_test_run`).
- **Integration role:** Guards API contract that parser consumes explicit byte length, not C-string termination.
- **Risks:** Very narrow coverage; only checks “no crash/assert,” not parse diagnostics or style result correctness.
- **Study notes:** Good minimal fixture for byte-boundary handling; useful anchor when auditing parser input lifetime/ownership.

### `sources/desktop/gtk/testsuite/css/color.c`
- **Purpose:** Validates CSS Color 4 conversion and interpolation behavior across multiple color spaces and hue interpolation modes.
- **Important symbols/config:** `EPSILON` tolerance; `color_is_near`; parser helper `color_from_string`; conversion table `conversion_tests`; interpolation table `interpolation_tests`; core APIs `gtk_css_color_convert` and `gtk_css_color_interpolate`.
- **Dependencies:** GTK private CSS internals (`gtkcsscolorprivate.h`, `gtkcsscolorvalueprivate.h`, `gtkcssstylepropertyprivate.h`, etc.), GLib test framework.
- **Integration role:** Behavioral conformance tests for internal color math used by style computation/animation pipelines.
- **Risks:** Depends on private structs/fields (`GtkCssColor` internals), so refactors can break tests; fixed epsilon may hide tiny regressions or fail on platform numeric variance.
- **Study notes:** Includes spec-derived vectors (Color 4 examples) plus self-conversion/edge cases (`none` components, alpha, wide-gamut spaces).

### `sources/desktop/gtk/testsuite/css/compute.c`
- **Purpose:** Tests CSS value parsing/computation for numeric expressions (`calc`, units, trig/constants) and color values (including `currentcolor` and relative color syntax).
- **Important symbols/config:** `CssNumberValueTest` and `number_tests`; `CssColorValueTest` and `color_tests`; `GtkCssComputeContext`; `gtk_css_value_compute`; `gtk_css_value_resolve` for `currentcolor`; dummy realized widget for CSS node/context.
- **Dependencies:** GTK private CSS parser/value/node/widget internals; GLib assertions and test runner.
- **Integration role:** Verifies specified→computed→used value transitions, canonicalization, percent handling, and current-color resolution logic in style engine.
- **Risks:** Uses internal compute context assumptions (letter-spacing/color property paths); precision assertions with `FLT_EPSILON` can be brittle; parser error path intentionally asserts unreachable.
- **Study notes:** Strong examples of how GTK splits computed-vs-used semantics and tracks `contains_current_color`.

### `sources/desktop/gtk/testsuite/css/data.c`
- **Purpose:** Exercises parsing of `data:` URLs used by GTK CSS internals, including MIME type, charset decoding, base64, escaping, and invalid inputs.
- **Important symbols/config:** `Test` struct table; macro `CONTENTS`; parser under test `gtk_css_data_url_parse`; locale forced to `"C"`; optional charset converter availability check with `g_iconv_open`.
- **Dependencies:** GTK private header `gtkcssdataurlprivate.h`, GLib bytes/errors/test APIs, libc locale.
- **Integration role:** Protects CSS resource ingestion path where data URLs may embed assets/text.
- **Risks:** Relies on host iconv charset support (tests skip if unavailable); error domain/code expectation is strict (`G_IO_ERROR_INVALID_FILENAME`).
- **Study notes:** Includes deliberate malformed cases (`wrong_scheme`, `missing_comma`, `bad_escape`) and demonstrates expected fail-fast behavior.

### `sources/desktop/gtk/testsuite/css/meson.build`
- **Purpose:** Build/run wiring for CSS testsuite binaries and test environment setup.
- **Important symbols/config:** `csstest_env` with `GTK_A11Y=test`, `GSK_RENDERER=cairo`, `G_TEST_SRCDIR`, `G_TEST_BUILDDIR`; test executables `api`, `data`, `transition`, `color`, `compute`; TAP protocol and `-k`.
- **Dependencies:** Meson targets use `libgtk_dep` for public-API test and `libgtk_static_dep` + `-DGTK_COMPILATION` for private-internal tests; subdirs `parser`, `nodes`, `style`, `change`.
- **Integration role:** Encodes which tests are internal-vs-public and ensures deterministic runtime environment for CI/local runs.
- **Risks:** Private-header tests tightly coupled to internal build configuration; renderer/env pinning may mask backend-specific behavior.
- **Study notes:** Distinction between shared/public linking and static/internal linking is key to understanding test visibility boundaries.

### `sources/desktop/gtk/testsuite/css/transition.c`
- **Purpose:** Verifies interpolation/transition behavior for many CSS property value types (colors, shadows, filters, transforms, font settings, palettes, etc.).
- **Important symbols/config:** `ValueTransitionTest` table; `value_is_near`/`assert_css_value`; parse helper `value_from_string`; transition engine call `gtk_css_value_transition`; property lookup via `_gtk_css_style_property_lookup_by_id`.
- **Dependencies:** GTK private CSS value/property/style/palette internals, GLib tests, default settings/style provider.
- **Integration role:** Broad regression net for animated style transitions; checks both interpolable and non-interpolable cases (`NULL` expected).
- **Risks:** Large matrix is high-maintenance as serialization or interpolation policy evolves; comparisons mix exact equality and epsilon-based checks; depends on internal property IDs/names.
- **Study notes:** Valuable catalog of property-specific transition semantics, especially complex filter/transform and palette-key alignment behavior.

