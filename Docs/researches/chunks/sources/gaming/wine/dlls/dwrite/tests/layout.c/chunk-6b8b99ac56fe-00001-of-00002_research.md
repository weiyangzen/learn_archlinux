## `sources/gaming/wine/dlls/dwrite/tests/layout.c` (chunk `00001/00002`)

### Purpose
This chunk is the core DirectWrite text layout test harness for Wine. It validates behavior of `IDWriteTextFormat`, `IDWriteTextLayout` (and v1/v2/v3/v4 extensions), drawing callbacks, cluster/line metrics, typography, pixel snapping, inline objects, locale handling, and font fallback mapping.

### Important symbols and configuration
- `create_factory()` / `create_factory_iid()` create isolated DWrite factories for deterministic tests.
- Custom COM test doubles:
  - Font loading path: `resource_file_loader`, `resource_collection_loader`, `test_fontdatastream`, `test_fontenumerator`.
  - Analysis path: `analysissource`, `analysissink`, `get_script_analysis()`.
  - Rendering path: `testrenderer` + `renderer_context` + draw sequence capture utilities (`add_call`, `ok_sequence_`, expected `draw_*_seq` arrays).
  - Inline objects/effects: `test_inline_obj`, multiple vtables (`testinlineobjvtbl*`), `test_effect`.
- Reference-count assertions via `EXPECT_REF`.
- Many feature-gated checks with `QueryInterface` and `win_skip` for older/native differences.
- Tolerance helpers:
  - Floating compare: `float_eq()`.
  - Snap model: `snap_coord()` for expected baseline snapping behavior.
- Uses `todo_wine`/`broken(...)` annotations for known divergence from native Windows.

### Dependencies
- Windows/DirectWrite COM interfaces (`dwrite_3.h`, `windows.h`).
- Wine test framework (`wine/test.h`): `ok`, `todo_wine`, `win_skip`, context helpers.
- Resource APIs (`FindResource`, `LoadResource`, `LockResource`) for bundled-font fallback tests.
- C runtime (`math.h`, `assert.h`, memory allocation).

### Integration role
This file is a high-value compatibility contract for Wine’s `dwrite` implementation. It codifies expected native behavior across:
- API argument validation and default values.
- Range property application semantics (font/style/locale/effects/underline/strikethrough/etc.).
- Draw call ordering and run splitting behavior.
- Metrics correctness (cluster, line, overhang, min width, trimming).
- Newer DWrite features (`FontFallback`, `FontFallbackBuilder`, optical alignment, vertical glyph orientation, line spacing variants).

### Risks and fragility points
- Heavy platform-version variability (`vista/win7` branches, `todo_wine`).
- Some tests intentionally rely on undocumented/native quirks (e.g., out-of-range ranges, post-text positions).
- Global mutable state (`g_source`, global call-sequence buffers) is not thread-safe.
- Mock COM objects sometimes use simplified refcount behavior (`AddRef` returns constants), good for tests but easy to misuse if copied elsewhere.
- Floating-point expectations depend on tolerant comparison and can still be flaky across render/math differences.

### Study notes
- The file is organized as many focused `test_*()` units; each one captures one behavioral contract.
- For draw-path debugging, the sequence harness (`drawcall_entry` + `ok_sequence`) is the key mechanism.
- For fallback/mapping, `test_MapCharacters()`, `test_system_fallback()`, and `test_FontFallbackBuilder()` are the central references.
- This chunk ends while entering `test_tab_stops`; remaining related coverage is in chunk `00002/00002`.
