# Research: sources/desktop/mutter/src/tests/xcursors/default/cursors/all-scroll

Source group: `group-011688-5142bae8142a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/mutter/src/tests/xcursors/default/cursors/alias`

- **Purpose**
  - Binary Xcursor test asset for the `alias` pointer shape under Mutter’s test cursor theme.
  - Serves as Linux/X11-side cursor data (paired with `alias.cur` for Windows-format coverage).

- **Important symbols / configuration**
  - Magic header: `Xcur` (Xcursor container).
  - TOC count: 5 images.
  - Nominal sizes from TOC/chunks: `24, 32, 48, 64, 96`.
  - Parsed image chunk headers (from offsets `0x4c, 0x970, 0x1994, 0x3db8, 0x7ddc`) show width/height matching those sizes and hotspot progression:
    - 24x24 hotspot `(18,5)`
    - 32x32 hotspot `(24,6)`
    - 48x48 hotspot `(36,9)`
    - 64x64 hotspot `(48,12)`
    - 96x96 hotspot `(72,17)`
  - File size: `69120` bytes.

- **Dependencies**
  - Consumed by cursor-loading code paths that understand Xcursor format (libXcursor-style parsing / Mutter cursor backend tests).
  - Depends on theme-name lookup conventions in test harness (filename = cursor role token).

- **Integration role**
  - Acts as deterministic fixture for cursor rendering/hotspot correctness at multiple scales.
  - Cross-format pair with `alias.cur` likely validates backend portability and theme fallback behavior.

- **Risks**
  - Binary fixture with no inline metadata/comments: easy to replace accidentally with visually similar but hotspot-shifted data.
  - Hotspot mismatch across sizes would cause subtle click-target offsets in tests/UI.
  - Large opaque blobs make code review diff quality low; integrity checks rely on hashes/known-good provenance.

- **Study notes**
  - Distinct from `all-scroll` (different SHA-256 and byte content).
  - Useful quick checks when investigating regressions: magic, TOC count, per-size hotspot tuple, file hash.


### FILE: `sources/desktop/mutter/src/tests/xcursors/default/cursors/alias.cur`

- **Purpose**
  - Windows cursor resource counterpart for `alias`, used in the same test theme corpus.
  - Enables testing/parity where `.cur` parsing paths are relevant.

- **Important symbols / configuration**
  - ICO/CUR header pattern: `reserved=0`, `type=2` (cursor), `count=5`.
  - Directory entries indicate 5 images with sizes/hotspots:
    - 96x96 hotspot `(71,16)`, image data at offset `0x56`
    - 64x64 hotspot `(47,11)`, offset `0x997e`
    - 48x48 hotspot `(35,8)`, offset `0xdda6`
    - 32x32 hotspot `(23,5)`, offset `0x1046e`
    - 24x24 hotspot `(17,4)`, offset `0x11596`
  - File size: `73574` bytes.

- **Dependencies**
  - Requires Windows cursor resource decoding logic in whichever test/import path consumes `.cur`.
  - Semantically tied to sibling Xcursor file for same cursor role (`alias`).

- **Integration role**
  - Provides format-variant fixture so tests can validate both cursor raster content and hotspot semantics across parsers.
  - Helps catch conversion/import bugs between Xcursor and CUR ecosystems.

- **Risks**
  - `.cur` hotspots differ numerically from Xcursor variant; if tests assume exact parity instead of per-format truth, failures can be confusing.
  - Directory-table corruption (offset/size) breaks parsing hard and is not human-auditable in normal review.
  - Same name as Xcursor asset can hide accidental format-specific drift.

- **Study notes**
  - Not identical to `all-scroll.cur`.
  - If debugging, inspect entry table first (count, dimensions, hotspots, offsets), then BIH headers at those offsets.


### FILE: `sources/desktop/mutter/src/tests/xcursors/default/cursors/all-scroll`

- **Purpose**
  - Xcursor fixture for the `all-scroll` cursor role in Mutter test assets.
  - Represents multi-direction move/scroll pointer shape for X11/Xcursor path.

- **Important symbols / configuration**
  - Magic: `Xcur`.
  - TOC count: 5 image entries.
  - Sizes: `24, 32, 48, 64, 96`.
  - Hotspots are centered (expected for all-direction cursor):
    - 24x24 hotspot `(11,11)`
    - 32x32 hotspot `(15,15)`
    - 48x48 hotspot `(23,22)`
    - 64x64 hotspot `(30,30)`
    - 96x96 hotspot `(45,44)`
  - File size: `69120` bytes.

- **Dependencies**
  - Loaded via Xcursor-capable cursor/theme code used by tests.
  - Naming conventions map `all-scroll` role to this binary payload.

- **Integration role**
  - Complements `all-scroll.cur` for cross-format fixture coverage.
  - Critical for validating pointer-hotspot behavior where center anchoring matters.

- **Risks**
  - Center hotspot is sensitive: off-by-one errors may be visually minor but interaction-significant.
  - Binary-only artifact makes semantic drift hard to detect without explicit metadata or regression snapshots.
  - Same-size footprint as many sibling files can mask accidental copy/paste replacement.

- **Study notes**
  - Content is different from `alias` despite same container shape and byte size.
  - In this directory, many cursor pairs share fixed file-size patterns (`69120` for Xcursor, `73574` for CUR), so hash checks are better than size checks for integrity.

