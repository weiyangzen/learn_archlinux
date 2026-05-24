# Research: sources/desktop/mutter/src/tests/xcursors/default/cursors/crosshair.cur

Source group: `group-011692-28720e20ca5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/src/tests/xcursors/default/cursors/crosshair`

- **Purpose**: Binary Xcursor asset for the `crosshair` cursor name in Mutter’s test cursor theme data.
- **Important symbols/configuration**:
  - Starts with `Xcur` magic, indicating Xcursor format.
  - Contains multiple image chunks/sizes (visible size markers include `0x18`, `0x20`, `0x30`, `0x40`, `0x60` => 24/32/48/64/96 px variants), which is typical for DPI/scale selection tests.
  - File name (`crosshair`) is itself the lookup key used by cursor loaders.
- **Dependencies**:
  - Consumed by cursor-loading code (libXcursor/X11-side conventions) and Mutter test harnesses that read theme directories.
  - Depends on theme directory layout correctness (`.../cursors/<name>`).
- **Integration role**:
  - Provides the Xcursor-native path for resolving `crosshair` in tests, likely paired with `.cur` fallback data in the same fixture set.
- **Risks**:
  - Binary blob is hard to review; subtle hotspot/frame corruption can slip in unnoticed.
  - Any rename/path drift breaks lookup without compile-time errors.
  - Large embedded pixel tables increase repo noise and diff opacity.
- **Study notes**:
  - Verify with `file`, `xcursorgen`/`Xcursor` tools, or conversion to PNG frames to inspect hotspot/size mapping.
  - Compare frame metadata against expected scale-factor behavior in tests.

## FILE: `sources/desktop/mutter/src/tests/xcursors/default/cursors/crosshair.cur`

- **Purpose**: Windows `.cur`-format version of `crosshair`, used to test non-Xcursor cursor parsing/compat behavior.
- **Important symbols/configuration**:
  - Begins with CUR header pattern (`00 00 02 00` + image count), matching ICO/CUR container structure.
  - Directory records indicate multiple embedded sizes; data appears to include per-image hotspot and bitmap payloads.
  - Name `crosshair.cur` provides explicit extension-based fixture coverage.
- **Dependencies**:
  - Read by cursor import/compat code paths that support CUR/ICO-style resources.
  - Used by tests validating format fallback/interoperability versus native Xcursor files.
- **Integration role**:
  - Complements `crosshair` (Xcursor) so tests can exercise both native and compatibility loaders under the same theme fixture.
- **Risks**:
  - Hotspot inconsistencies between CUR and Xcursor assets can cause test flakiness.
  - CUR parser edge cases (endianness/entry offsets) may only surface with malformed blobs; binary diffs are difficult to audit.
- **Study notes**:
  - Inspect with an ICO/CUR parser (`icotool`, custom scripts) to confirm entry table, hotspots, and image dimensions.
  - Keep parity checks between `.cur` and `.Xcur` cursor appearance/hotspot where tests assume equivalence.

## FILE: `sources/desktop/mutter/src/tests/xcursors/default/cursors/default`

- **Purpose**: Binary Xcursor asset for the `default` cursor name (primary pointer) in the test theme.
- **Important symbols/configuration**:
  - `Xcur` magic indicates native Xcursor payload.
  - Includes multi-resolution image records (again showing common cursor sizes including 24–96 px classes).
  - Filename `default` is a high-impact lookup target because many code paths request default pointer implicitly.
- **Dependencies**:
  - Loaded through theme-name + cursor-name resolution logic in test environment.
  - Relies on same cursor theme directory conventions as other fixtures.
- **Integration role**:
  - Baseline cursor fixture for tests that validate default-pointer loading, scaling, and fallback behavior.
  - Likely used more broadly than specialized names (e.g., `crosshair`) due to default cursor requests.
- **Risks**:
  - Corruption here can break many unrelated cursor tests due to centrality of `default`.
  - Binary edits are non-transparent; accidental metadata drift (size/hotspot/frame table) is hard to detect in review.
- **Study notes**:
  - Prioritize validating this asset first when cursor-theme tests fail globally.
  - Extract/visualize all frames and hotspots to document expected canonical behavior for regression debugging.

