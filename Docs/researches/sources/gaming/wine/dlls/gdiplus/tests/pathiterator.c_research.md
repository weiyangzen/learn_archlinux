# Research: sources/gaming/wine/dlls/gdiplus/tests/pathiterator.c

Source group: `group-018860-612b8cdb3976`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/gdiplus/tests/metafile.c`

**Purpose**
- Large conformance/regression suite for GDI+ metafile behavior in Wine, covering recording, serialization, playback, and header/metadata semantics for both `EmfTypeEmfPlusOnly` and `EmfTypeEmfOnly`.
- Verifies both record-level structure (EMF/EMF+ opcode sequences and flags) and rendered output (pixel checks on replayed bitmaps).

**Important symbols / configuration**
- Core test harness types:
  - `emfplus_record` (expected record stream descriptor, includes `todo`, `playback_todo`, optional callback, `broken_flags`).
  - `emfplus_check_state` (enumeration/playback state machine).
- Record validators:
  - `check_record()`, `check_emfplus()`, `check_metafile()`, `play_metafile()`.
  - `enum_emf_proc()` parses `EMR_GDICOMMENT` and nested EMF+ records (`"EMF+"` comments), including recursive embedded metafile-image handling.
- Persistence/debug toggle:
  - `sync_metafile()` with CLI flags `save` / `load` to round-trip test `.emf` files.
- Broad scenario coverage:
  - Empty metafiles, `GetDC`/`ReleaseDC`, EMF-only mode, clear/fill/draw primitives, world/page transforms, containers/save-restore, clipping modes, draw image/path/ellipse/rectangle, driver string/font decoding, line gradients, custom pen caps, clip offset/reset/path, printer DC behavior.
- Runtime feature gating:
  - `GdipConvertToEmfPlus` loaded via `GetProcAddress` (Vista+ path).
  - Many `todo_wine` / `broken(...)` annotations capture known Wine-vs-Windows gaps.

**Dependencies**
- Win32/GDI/GDI+: `gdiplus.h`, EMF APIs (`EnumEnhMetaFile`, `SetEnhMetaFileBits`, `CopyEnhMetaFile*`, etc.).
- Printing API dynamically via `winspool.drv` (`GetDefaultPrinterA`, `OpenPrinterA`, `GetPrinterDriverA`, etc.).
- Wine test framework (`ok`, `todo_wine_if`, `win_skip`, `trace`).

**Integration role**
- Acts as a high-value behavioral contract for Wine’s `gdiplus` metafile pipeline.
- Guards serialization formats and playback fidelity across API layers (GDI+ objects ↔ EMF+/EMF records ↔ rasterized output).
- Helps prevent regressions in both record emission order/flags and rendering semantics.

**Risks / fragility points**
- Environment-sensitive tests:
  - Default printer availability (`test_printer_dc`), installed fonts (`Times New Roman`), resource-backed custom font file I/O.
- OS/version variability explicitly acknowledged (`todo_wine`, `broken`, alternate header versions, XP-specific bounds behavior).
- Pixel-level assertions can be brittle if rasterization/compositing implementations shift.
- Recursive parsing of embedded metafile image objects is complex and easy to break.

**Study notes**
- Start with helper pipeline (`enum_emf_proc` → `check_*` / `play_metafile`) before individual tests.
- Treat per-test `*_records[]` arrays as executable specs for expected EMF/EMF+ streams.
- When changing serializer logic, validate both record-order assertions and bitmap pixel outcomes.

---

### `sources/gaming/wine/dlls/gdiplus/tests/pathiterator.c`

**Purpose**
- Focused unit tests for `GpPathIterator` behavior and edge cases: construction/destruction, curve detection, markers, subpaths, path-type iteration, and validity semantics.

**Important symbols / configuration**
- Tests:
  - `test_constructor_destructor`, `test_hascurve`, `test_nextmarker`, `test_nextmarkerpath`,
    `test_getsubpathcount`, `test_isvalid`, `test_nextsubpathpath`, `test_nextsubpath`, `test_nextpathtype`.
- Heavy use of sentinel values (`0xdeadbeef`) to confirm whether outputs are modified or intentionally left untouched.
- `test_nextpathtype` is the most nuanced: checks iterator state interactions between `NextSubpath` and `NextPathType`, mixed line/bezier runs, and “no current subpath” behavior.

**Dependencies**
- GDI+ path/path-iterator APIs (`GdipCreatePathIter`, `GdipPathIterNext*`, marker/subpath/path-type functions).
- Wine test macros from `wine/test.h`.

**Integration role**
- Defines expected iterator-state machine behavior for Wine’s GDI+ path subsystem.
- Prevents subtle regressions in output parameter handling and iterator progression logic.

**Risks / fragility points**
- Several assertions depend on exact Windows quirks (e.g., unchanged out-params in some terminal states), so implementation “cleanups” can accidentally break compatibility.
- Iterator sequencing is stateful; off-by-one/index carryover bugs are likely regression vectors.

**Study notes**
- Read tests in iterator lifecycle order: create iterator → establish subpath context → consume markers/types.
- Use this file as reference for output-parameter contracts (especially when no more data is available).

---

### `sources/gaming/wine/dlls/gdiplus/tests/pen.c`

**Purpose**
- Unit tests for GDI+ pen initialization and pen semantics: creation, brush-backed fill, dash arrays, custom caps, fill type detection, compound arrays, and affine transform operations.

**Important symbols / configuration**
- Startup behavior:
  - `test_startup` probes accepted `GdiplusVersion` range and verifies pre-init behavior (`GdiplusNotInitialized` expectation under `todo_wine`).
- Pen API coverage:
  - Constructors: `GdipCreatePen1`, `GdipCreatePen2`.
  - Fill/brush ownership semantics: `GdipGetPenBrushFill`, `GdipSetPenBrushFill` (clone-vs-reference check).
  - Dash semantics: custom style switching, invalid dash values/count handling.
  - Custom caps and fill type introspection.
  - Compound array validation: ordering/range/count contracts.
  - Transform stack: set/reset/translate/scale/multiply/rotate with matrix-element verification (`get_pen_transform` helper).

**Dependencies**
- GDI+ pen/brush/matrix APIs.
- `math.h` for float comparisons.
- Wine test framework macros (`expect`, `expectf`, `todo_wine`).

**Integration role**
- Serves as compatibility contract for Wine’s pen object behavior and transformation math.
- Important for rendering correctness in higher-level drawing APIs that rely on pen geometry/state.

**Risks / fragility points**
- Floating-point comparisons use tolerance; matrix-order semantics (`Prepend` vs `Append`) are easy to regress.
- Some invalid-input behaviors are platform-dependent (`OutOfMemory` vs `InvalidParameter` branches).
- `todo_wine` marks unresolved parity gaps; behavior may intentionally differ until implemented.

**Study notes**
- For debugging pen regressions, prioritize `test_dasharray` and `test_transform`; they encode most nontrivial state logic.
- Keep object lifetime/clone semantics in mind when touching pen/brush internals.

