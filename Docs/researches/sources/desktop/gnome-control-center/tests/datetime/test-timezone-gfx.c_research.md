# Research: sources/desktop/gnome-control-center/tests/datetime/test-timezone-gfx.c

Source group: `group-010190-eef7cfaf30e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/tests/datetime/meson.build`
- **Purpose:** Defines datetime test targets and one Python-driven test entry in Meson.
- **Important symbols/config:**
  - `test_units`: C test executables (`test-timezone`, `test-timezone-gfx`, `test-endianess`).
  - `env`: runtime vars for tests (`G_MESSAGES_DEBUG=all`, `BUILDDIR`, `TOP_BUILDDIR`, `NO_AT_BRIDGE=1`).
  - `cflags`: injects `TEST_SRCDIR` and `SRCDIR` compile-time macros for path resolution.
  - `foreach unit`: builds each unit with `common_deps + [m_dep, datetime_panel_lib_dep]`.
  - `test('test-datetime', find_program('test-datetime.py'), timeout: 60)`.
- **Dependencies:** Meson, shared project deps (`common_deps`, `datetime_panel_lib_dep`), Python 3 for harness.
- **Integration role:** Build-system glue that compiles C tests and runs a single orchestrating Python test in CI/local test runs.
- **Risks:**
  - Heavy reliance on environment/path correctness (`BUILDDIR`, `SRCDIR`).
  - `NO_AT_BRIDGE=1` is a CI workaround; hides potential accessibility bus interaction issues.
- **Study notes:** Trace where `common_deps`, `m_dep`, and `datetime_panel_lib_dep` are declared to understand ABI/symbol coverage for these tests.

## `sources/desktop/gnome-control-center/tests/datetime/test-datetime.py`
- **Purpose:** Python unittest wrapper that runs multiple compiled GTest binaries inside an X11 session test scaffold.
- **Important symbols/config:**
  - Hard dependency on `dbusmock`; exits early if unavailable.
  - `sys.path` extends to `tests/shared` for shared test helpers.
  - Test classes:
    - `EndianessTestCase` → `test-endianess`
    - `TimezoneTestCase` → `test-timezone`
    - `TimezoneGfxTestCase` → `test-timezone-gfx`
  - `BUILDDIR` env var selects executable location.
- **Dependencies:** `unittest`, `python-dbusmock`, local shared modules `gtest` and `x11session`.
- **Integration role:** Unified test launcher bridging Python infra (session/mocks) with native test executables.
- **Risks:**
  - Fragile if shared helper API changes (`GTest`, `X11SessionTestCase` contracts not shown here).
  - Fails hard when `dbusmock` missing, so packaging/CI image completeness matters.
- **Study notes:** Read `tests/shared/gtest.py` and `tests/shared/x11session.py` to confirm how subprocess output/failures are interpreted.

## `sources/desktop/gnome-control-center/tests/datetime/test-endianess.c`
- **Purpose:** Validates/inspects date endian detection logic (`date-endian.h`) across locales.
- **Important symbols/config:**
  - `print_endianess(lang)`: sets `LC_TIME` and queries `date_endian_get_for_lang()` or default.
  - `test_endianess()`: iterates locale files from `/usr/share/i18n/locales/` fallback `/usr/share/locale/`.
  - `main()`:
    - initializes locale and glib test framework,
    - sets `G_DEBUG=fatal_warnings`,
    - special CLI mode (`argv[1]`) for verbose single-locale/default output,
    - otherwise registers `/datetime/endianess`.
- **Dependencies:** GLib test framework, libc locale database layout, internal `date-endian` API.
- **Integration role:** Guards correctness of locale-derived date ordering behavior used by datetime UI logic.
- **Risks:**
  - Host-dependent filesystem assumptions (`/usr/share/...`) may vary across distros/minimal containers.
  - Behavior depends on available locale data and locale naming conventions.
- **Study notes:** Inspect `date-endian.h/.c` for mapping heuristics and fallback paths; this test mostly smoke-checks breadth, not strict expected outputs per locale.

## `sources/desktop/gnome-control-center/tests/datetime/test-timezone-gfx.c`
- **Purpose:** Ensures timezone-offset map image assets exist for all timezone locations.
- **Important symbols/config:**
  - Loads DB via `tz_load_db()` and iterates `tz_get_locations(db)`.
  - Computes `selected_offset` from UTC offset and daylight adjustment.
  - Expects file naming pattern: `timezone_<offset>.png` in `pixmap_dir`.
  - Defaults `pixmap_dir` to `SRCDIR "/data/"`; optional CLI override.
  - Registers datetime GResource (`cc_datetime_get_resource()`), then runs `/datetime/timezone-gfx`.
- **Dependencies:** GTK/GLib test framework, timezone DB API (`tz.h`), datetime resources, on-disk PNG assets.
- **Integration role:** Asset completeness test linking timezone computation to packaged visual resources.
- **Risks:**
  - Float formatting (`%g`) can be sensitive; naming must exactly match generation convention.
  - DST adjustment logic in test may drift from production rendering logic if changed elsewhere.
- **Study notes:** Compare with asset generation/source in datetime panel `data/` to verify offset naming policy (especially fractional offsets).

## `sources/desktop/gnome-control-center/tests/datetime/test-timezone.c`
- **Purpose:** Verifies timezone map widget can resolve/set every timezone from DB, with controlled exceptions.
- **Important symbols/config:**
  - Creates `CcTimezoneMap` via `cc_timezone_map_new()`.
  - Iterates `tz_db->locations`, normalizes names with `tz_info_get_clean_name()`.
  - Calls `cc_timezone_map_set_timezone(map, location->zone)`.
  - Deduplicates error prints using hash table keyed by cleaned timezone.
  - Known tolerated fallbacks: `"posixrules"` and `"Factory"` (do not fail test).
- **Dependencies:** GTK init, datetime GResource, timezone DB API, `CcTimezoneMap` widget API.
- **Integration role:** Functional compatibility check between timezone database identifiers and UI map lookup logic.
- **Risks:**
  - Depends on timezone DB content/version; newly added or renamed zones can cause failures.
  - Uses cleaned names for messaging but original names for setting; mismatch behavior may be subtle.
- **Study notes:** Review `cc_timezone_map_set_timezone()` implementation for matching rules and fallback behavior; this test is a key regression guard for timezone lookup coverage.

