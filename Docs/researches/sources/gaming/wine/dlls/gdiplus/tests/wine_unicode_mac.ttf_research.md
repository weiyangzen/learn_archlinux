# Research: sources/gaming/wine/dlls/gdiplus/tests/wine_unicode_mac.ttf

Source group: `group-018861-a63e2a656049`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/gdiplus/tests/region.c`
- **Purpose:** Comprehensive Wine GDI+ region behavior suite; validates serialization (`GdipGetRegionData`), boolean combine ops, transforms, visibility, bounds, scan extraction, HRGN conversion, and rounding semantics against Windows behavior.
- **Important symbols/config:** `RGNDATA_*` constants (`RECT/PATH/EMPTY/INFINITE`), magic signatures (`RGNDATA_MAGIC*`), helpers (`verify_region`, `test_region_data`, `get_region_type`), and many `CombineMode*` expectations. Uses `todo_wine`/`broken` for version-specific deviations.
- **Dependencies:** `gdiplus.h`, Win32 GDI (`HDC`, `HRGN`, `GetRegionData`, `CreateRectRgn`, etc.), Wine test harness (`ok`, `trace`, `winetest_push_context`), and startup/shutdown via `GdiplusStartup`.
- **Integration role:** Acts as regression guard for `dlls/gdiplus` region implementation details, including binary region-data layout and edge-case math (short vs float point encoding, huge “infinite” bounds, transform interactions).
- **Risks:** Highly brittle to implementation/layout changes; hard-coded buffer offsets and floating tolerances can fail across Windows versions/architectures; some tests intentionally accept divergent native behavior.
- **Study notes:** Start from `test_getregiondata`, `test_gethrgn`, `test_transform`, and `test_rounding` to understand serialization format + coordinate rounding pipeline end-to-end.

### `sources/gaming/wine/dlls/gdiplus/tests/resource.rc`
- **Purpose:** Resource manifest embedding test assets (fonts + icon) into the gdiplus test binary.
- **Important symbols/config:** Numeric resource IDs `1..5` mapped to `RCDATA`; `@makedep` directives ensure build-time dependency tracking.
- **Dependencies:** Consumed by tests that load resources for font/name/icon scenarios.
- **Integration role:** Central linkage point between binary fixtures (`.ttf`, `.ico`) and runtime tests.
- **Risks:** ID collisions or stale binaries can silently break test assumptions.
- **Study notes:** Keep IDs stable; add new assets with unique IDs and `@makedep` line.

### `sources/gaming/wine/dlls/gdiplus/tests/stringformat.c`
- **Purpose:** Unit tests for `GpStringFormat` defaults, setters/getters, singleton generic formats, tab stops, digit substitution, flags, and measurable character range APIs.
- **Important symbols/config:** Tests `GdipStringFormatGetGenericTypographic`/`GetGenericDefault` singleton behavior (same pointer reused), permissive flag storage (even `0xdeadbeef`), `NotImplemented` for some tab-stop paths.
- **Dependencies:** `gdiplus.h`, Wine test macros, GDI+ init/teardown in `START_TEST(stringformat)`.
- **Integration role:** Regression coverage for text-format state model and API contract fidelity versus Windows quirks.
- **Risks:** Singleton mutation tests imply global/shared state side effects; order-dependent failures possible if tests run differently.
- **Study notes:** Verify expectations around “generic” format lifetime semantics before changing gdiplus stringformat caching/ownership code.

### `sources/gaming/wine/dlls/gdiplus/tests/wine_longname.sfd`
- **Purpose:** FontForge source for a fixture font with intentionally very long `FontName/FullName/FamilyName`.
- **Important symbols/config:** Long name strings (`wine_1/2/3_this_is_a_very_long_name...`), minimal glyph set (`BeginChars: 256 1`, only `@` glyph), basic metrics.
- **Dependencies:** Source artifact for generated `wine_longname.ttf`.
- **Integration role:** Exercises font-name handling limits/paths in gdiplus/font-loading tests.
- **Risks:** Regenerating with different FontForge version may alter binary table layout/checksums and break exact expectations.
- **Study notes:** Treat as canonical editable source; regenerate `.ttf` reproducibly.

### `sources/gaming/wine/dlls/gdiplus/tests/wine_longname.ttf`
- **Purpose:** Compiled binary fixture from `wine_longname.sfd`.
- **Important symbols/config:** Embedded long name records across name table entries; tiny glyph set and simple cmap.
- **Dependencies:** Loaded through `resource.rc` as `RCDATA` id `1`.
- **Integration role:** Runtime fixture for long-name parsing/selection behavior.
- **Risks:** Binary diffs are opaque; accidental regeneration can introduce non-semantic changes.
- **Study notes:** Prefer editing `.sfd`, then regenerate; avoid hand-editing binary.

### `sources/gaming/wine/dlls/gdiplus/tests/wine_mac_win.ttf`
- **Purpose:** Compiled fixture where Mac-platform full name is intentionally invalid while Microsoft-platform full name is valid.
- **Important symbols/config:** Derived from `wine_mac_win.ttx`; name table differs by platform IDs (Mac vs Microsoft).
- **Dependencies:** Embedded via `resource.rc` id `3`.
- **Integration role:** Tests platform-priority/name-fallback logic in font metadata handling.
- **Risks:** Toolchain-dependent TTX compile output; subtle platform-name encoding differences can invalidate test intent.
- **Study notes:** Validate with paired `.ttx` before replacing binary.

### `sources/gaming/wine/dlls/gdiplus/tests/wine_mac_win.ttx`
- **Purpose:** Source TTX descriptor documenting/defining cross-platform name-table mismatch scenario.
- **Important symbols/config:** `<name>` table sets `nameID=4` to `invalid_full_name` for platform `1` (Mac) and valid `wine_mac_win` for platform `3` (Microsoft); minimal glyph/cmap tables.
- **Dependencies:** Built with `fonttools ttx` into `wine_mac_win.ttf`.
- **Integration role:** Human-readable fixture spec for platform-specific name parsing tests.
- **Risks:** Manual XML edits can create invalid font tables without obvious errors until runtime.
- **Study notes:** Keep comments and platform IDs aligned with test assertions.

### `sources/gaming/wine/dlls/gdiplus/tests/wine_test.ico`
- **Purpose:** Multi-size icon binary fixture (copied from `shell32/blank.ico` per resource comment).
- **Important symbols/config:** ICO container with multiple image entries/resolutions.
- **Dependencies:** Embedded via `resource.rc` id `5`.
- **Integration role:** Generic icon asset for gdiplus/image/resource-related test paths.
- **Risks:** Binary-only fixture; corruption hard to detect by review.
- **Study notes:** Replace only with known-good ICO preserving expected format breadth.

### `sources/gaming/wine/dlls/gdiplus/tests/wine_testfont0.sfd`
- **Purpose:** FontForge source for “Wine GDI+ Test Font 0” fixture.
- **Important symbols/config:** `FontName: winegdiptestfont0`, single glyph `uni0000` with rectangular outline, wide advance width (`2977`), permissive `FSType: 0`.
- **Dependencies:** Source for `wine_testfont0.ttf`.
- **Integration role:** Controlled custom-font behavior fixture for gdiplus text/font tests.
- **Risks:** Regeneration drift across FontForge versions; metric changes may alter rendering/measurement outputs.
- **Study notes:** Preserve single-glyph minimal design unless tests are expanded intentionally.

### `sources/gaming/wine/dlls/gdiplus/tests/wine_testfont0.ttf`
- **Purpose:** Compiled binary from `wine_testfont0.sfd`.
- **Important symbols/config:** Name table strings (`winegdiptestfont`, `Wine GDI+ Test Font 0`), minimal cmap/glyph coverage.
- **Dependencies:** Embedded via `resource.rc` id `2`.
- **Integration role:** Runtime font fixture for deterministic gdiplus font loading and metrics scenarios.
- **Risks:** Non-deterministic binary changes on regeneration.
- **Study notes:** Update via `.sfd` source and document fonttool version.

### `sources/gaming/wine/dlls/gdiplus/tests/wine_unicode_mac.ttf`
- **Purpose:** Compiled fixture where Unicode-platform full name is invalid while Mac-platform full name is valid.
- **Important symbols/config:** Derived from `wine_unicode_mac.ttx`; platform-specific name records intentionally conflict.
- **Dependencies:** Embedded via `resource.rc` id `4`.
- **Integration role:** Complements `wine_mac_win.*` to test different platform precedence/fallback branches.
- **Risks:** Same binary reproducibility and encoding pitfalls as other generated fonts.
- **Study notes:** Treat `.ttx` as authoritative intent.

### `sources/gaming/wine/dlls/gdiplus/tests/wine_unicode_mac.ttx`
- **Purpose:** TTX source specifying invalid Unicode-platform full name and valid Mac-platform full name.
- **Important symbols/config:** In `<name>`, platform `0` (`Unicode`) uses `invalid_full_name` for `nameID=4`; platform `1` (`Mac`) uses valid `wine_unicode_mac`.
- **Dependencies:** Compiles to `wine_unicode_mac.ttf` via `fonttools ttx`.
- **Integration role:** Readable fixture definition for font name selection edge-case tests.
- **Risks:** Incorrect platform/lang IDs would invert or nullify test case semantics.
- **Study notes:** Keep this paired logically with `wine_mac_win.ttx` as mirrored cases.

