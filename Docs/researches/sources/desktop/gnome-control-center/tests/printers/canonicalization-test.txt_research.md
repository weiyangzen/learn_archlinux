# Research: sources/desktop/gnome-control-center/tests/printers/canonicalization-test.txt

Source group: `group-010196-0696ccb77ddb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-control-center/tests/printers/canonicalization-test.txt`
- **Purpose**: Table-driven test vectors for printer name canonicalization.
- **Important data contract**: 6 tab-separated fields per case:
  `already_present_printers`, `device-id`, `device-make-and-model`, `device-original-name`, `device-info`, `expected-canonicalized-name`.
- **Normalization rules captured in comments**:
  trim spaces, replace disallowed chars with `-`, remove configured residue suffixes, trim/merge `-`, append numeric suffix when name already exists.
- **Integration role**: Consumed by `test-canonicalization.c` via `g_file_get_contents(TEST_SRCDIR "/canonicalization-test.txt")`.
- **Risks**:
  - Parsing is strict on tab structure; accidental spacing edits can break cases.
  - Coverage is example-based; may miss edge cases outside listed residue/character patterns.
- **Study notes**: Includes collisions (`Canon-BJ-30` -> `...-3`), punctuation cleanup, and model extraction-like cases (`MFG/MDL` style input).

### `sources/desktop/gnome-control-center/tests/printers/meson.build`
- **Purpose**: Defines printer unit tests build/run rules for Meson.
- **Important symbols/config**:
  - `test_units = [ #'test-canonicalization', 'test-shift' ]`
  - `cflags = '-DTEST_SRCDIR="@0@"'.format(meson.current_source_dir())`
  - links each test with `printers_panel_lib` and `common_deps`.
- **Dependencies**: `top_inc`, printers panel include dir, shared panel lib.
- **Integration role**: Registers each built executable with Meson `test(unit, exe)`.
- **Risks**:
  - `test-canonicalization` is commented out, so canonicalization regressions are currently not exercised in default test runs.
- **Study notes**: `TEST_SRCDIR` macro is critical; tests are data-file driven, not self-contained.

### `sources/desktop/gnome-control-center/tests/printers/shift-test.txt`
- **Purpose**: Input/output fixtures for one-character-left shift behavior.
- **Important data contract**: 2 tab-separated columns: original string, expected shifted result.
- **Dependencies**: Used by `test-shift.c`.
- **Integration role**: Validates UTF-8-aware behavior with Latin, accented text, punctuation, and leading-space cases.
- **Risks**:
  - No explicit metadata/versioning; meaning relies on reader understanding `shift_string_left`.
- **Study notes**: Includes multibyte examples (`Šípková Růženka`, ellipsis) to ensure byte-level corruption is not occurring.

### `sources/desktop/gnome-control-center/tests/printers/test-canonicalization.c`
- **Purpose**: GLib test runner validating `canonicalize_device_name(...)` against fixture rows.
- **Important symbols/configuration**:
  - `test_canonicalization(gconstpointer data)` parses lines and tab fields.
  - Builds `PpPrintDevice` with properties: `device-id`, `device-make-and-model`, `device-original-name`, `device-info`.
  - Calls `canonicalize_device_name(devices, NULL, NULL, 0, device)`.
  - Forces locale `en_US.UTF-8` to stabilize transliteration-sensitive behavior.
- **Dependencies**:
  - GLib test framework, GObject lifecycle helpers.
  - `pp-utils.h` (`canonicalize_device_name`, `PP_TYPE_PRINT_DEVICE`).
  - External fixture file via `TEST_SRCDIR`.
- **Integration role**: Regression guard for printer naming logic in GNOME Control Center printers panel utilities.
- **Risks**:
  - Test silently exits success (`return 0`) if `en_US.UTF-8` locale is unavailable; CI environments can skip coverage unintentionally.
  - Requires exactly 6 fields; malformed row fails whole test.
- **Study notes**: Good example of table-driven tests plus object construction to mirror real call sites.

### `sources/desktop/gnome-control-center/tests/printers/test-shift.c`
- **Purpose**: Validates `shift_string_left` behavior using fixture rows.
- **Important symbols/configuration**:
  - `test_shift(gconstpointer data)` reads `shift-test.txt`.
  - Duplicates input string, applies `shift_string_left(str)`, compares against expected.
  - Uses `g_locale_from_utf8` for readable debug/error output.
  - Same forced `en_US.UTF-8` locale pattern as canonicalization test.
- **Dependencies**:
  - GLib/GTest, `pp-utils.h` (`shift_string_left`), fixture file via `TEST_SRCDIR`.
- **Integration role**: Unit coverage for low-level string helper likely used by printer-name sanitation.
- **Risks**:
  - Unlike canonicalization test, no explicit field-count validation before indexing `items[1]`; malformed lines may cause undefined behavior.
  - Locale absence causes skip-by-success, potentially masking failures in minimal environments.
- **Study notes**: Fixture choices intentionally stress Unicode/multibyte handling and leading punctuation/space stripping semantics.

