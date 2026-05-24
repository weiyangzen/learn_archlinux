# Research: sources/gaming/wine/dlls/gdiplus/stringformat.c

Source group: `group-018855-546ad5124d03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/gdiplus/region.c`

- **Purpose**
  - Implements GDI+ `GpRegion` lifecycle, boolean combine operations, serialization/deserialization (`GdipGetRegionData` / `GdipCreateRegionRgnData`), geometry queries (bounds/visibility/equality), transforms/translations, and conversion to Win32 `HRGN`/scan rectangles.
  - Represents regions as a recursive tree (`region_element`) of primitives (`Rect`, `Path`, `Empty`, `Infinite`) and combine nodes (`Intersect/Union/Xor/Exclude/Complement`).

- **Important symbols/configuration**
  - Internal headers: `region_header`, `region_data_header`, `path_header`; path flag `FLAGS_INTPATH` (`0x4000` for packed short points).
  - Core helpers: `clone_element`, `fuse_region`, `get_element_size`, `write_element`, `read_element`.
  - Rounding behavior: `RGN_ROUND_OFS = 0.03` and `rgn_round()` are intentionally tuned to mimic native behavior.
  - Key conversion pipeline:
    - Path -> flattened edges (`flat_path_to_edge_list`, `line_to_edge_list`)
    - Edges -> scan rects or spans (`edge_list_to_rgndata`, `edge_list_to_spans_*`)
    - Scan data -> `HRGN` (`ExtCreateRegion`).

- **Dependencies**
  - Heavy use of Win32 region APIs (`CreateRectRgn`, `CombineRgn`, `ExtCreateRegion`, `GetRegionData`, `EqualRgn`, `RectInRegion`).
  - Depends on GDI+ path/matrix internals (`GdipFlattenPath`, `GdipTransformMatrixPoints`, `GdipCreatePath`, `GdipClonePath`, `lengthen_path`, etc.).
  - Uses private helpers/macros from `gdiplus_private.h` (`VALID_MAGIC`, buffer helpers, debug helpers).

- **Integration role**
  - Central bridge between abstract GDI+ region semantics and raster/GDI region operations expected by rendering and hit-testing paths.
  - Provides compatibility behavior against native GDI+ (multiple comments explicitly document native quirks and on-disk region format expectations).

- **Risks / edge cases**
  - `region_element_to_spans` mutates path data via `GdipFlattenPath`; comment warns objects may be modified, which can surprise callers expecting immutability during read-like operations.
  - Complex recursive trees can amplify allocation/depth risks (clone/read/combine recursion).
  - Rounding and infinite-region handling are subtle; tiny numeric differences can change hit-testing/bounds.
  - Partial format handling: unknown path flags logged as `FIXME`; unsupported element types return `InvalidParameter`/`NotImplemented`.

- **Study notes**
  - Good file to study for:
    - Region boolean algebra encoding (combine-mode truth-table logic in `get_region_bounding_box` and span combiner).
    - Serialization format interoperability with native GDI+.
    - Scanline conversion from vector paths to integer spans/rectangles under alternate vs winding fill modes.

---

## `sources/gaming/wine/dlls/gdiplus/stringformat.c`

- **Purpose**
  - Implements GDI+ `GpStringFormat` creation, cloning, mutation, querying, and generic singleton formats (default + typographic).
  - Mostly state container logic for text layout options; does not perform text rendering itself.

- **Important symbols/configuration**
  - `default_drawstring_format` constant defines baseline defaults.
  - Global singletons:
    - `generic_default_format`
    - `generic_typographic_format` (flags: `NoFitBlackBox | LineLimit | NoClip`, trimming `None`, marker `generic_typographic=TRUE`).
  - Initialization/teardown hooks: `init_generic_string_formats`, `free_generic_string_formats`.
  - Array-owned fields: `tabs` and `character_ranges` with explicit allocation/free/clone behavior.

- **Dependencies**
  - Uses GDI+/Wine core types/enums (`StringAlignment`, `StringTrimming`, `HotkeyPrefix`, digit substitution enums).
  - Minimal external coupling beyond memory mgmt and debug tracing.

- **Integration role**
  - Supplies text APIs with format objects consumed by higher-level drawing/measurement routines elsewhere in gdiplus.
  - Generic format getters return shared singleton pointers, matching expected GDI+ usage patterns.

- **Risks / edge cases**
  - API compatibility quirks intentionally preserved (for example, comment notes native crash semantics for negative tab-stop count).
  - `GdipSetStringFormatTabStops` ignores `count <= 0` updates (no reset path), which may retain stale tabs unless caller overwrites explicitly.
  - `GdipDeleteStringFormat` no-ops for singleton addresses; incorrect ownership assumptions by callers can leak or cause confusion.
  - Digit substitution is marked get/set only (`FIXME`), so behavior may diverge from full native shaping/substitution expectations.

- **Study notes**
  - Straightforward example of Wine-style object API: validate params, allocate, copy, free.
  - Useful for understanding ownership conventions (singleton vs heap object) and deep-clone patterns for optional arrays.

