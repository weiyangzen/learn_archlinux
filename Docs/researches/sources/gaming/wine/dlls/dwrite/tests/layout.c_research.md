# Research: sources/gaming/wine/dlls/dwrite/tests/layout.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/dwrite/tests/layout.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/dwrite/tests/layout.c/chunk-6b8b99ac56fe-00001-of-00002_research.md` |
| 2 | 262144-328189 | `Docs/researches/chunks/sources/gaming/wine/dlls/dwrite/tests/layout.c/chunk-6b8b99ac56fe-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-6b8b99ac56fe-00001-of-00002`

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

### Chunk 2: `chunk-6b8b99ac56fe-00002-of-00002`

## Chunk Notes: `sources/gaming/wine/dlls/dwrite/tests/layout.c` (chunk 2/2)

### Purpose
This chunk is the latter half of Wine’s DirectWrite `layout` test suite. It validates `IDWriteTextFormat`/`IDWriteTextLayout` behavior for tab stops, variable-font axes, range semantics, and hit-testing (`HitTestTextRange`, `HitTestTextPosition`) across LTR/RTL, trimming, inline objects, and newline cases.

### Important symbols and configuration
- `test_tab_stops()` (tail shown):
  - Confirms default tab stop is `4.0f * font_size`.
  - Rejects non-positive tab stops with `E_INVALIDARG`.
  - Verifies tab expansion width via cluster metrics.
- `test_automatic_font_axes()`:
  - Uses `IDWriteTextLayout4`/`IDWriteTextFormat3`.
  - Checks `DWRITE_AUTOMATIC_FONT_AXES_*` behavior and mismatch rules:
    - Format accepts out-of-range values.
    - Layout setter rejects out-of-range (`E_INVALIDARG`).
- `test_text_format_axes()`:
  - Uses `IDWriteFactory6`, `IDWriteTextFormat3`, `DWRITE_FONT_AXIS_VALUE`.
  - Verifies axis-value count/get/set, buffer-size errors (`E_NOT_SUFFICIENT_BUFFER`), and that classic style/weight/stretch are not auto-derived from axis values.
  - Checks default family model via `IDWriteFontCollection2_GetFontFamilyModel()` equals `TYPOGRAPHIC`.
- `test_layout_range_length()`:
  - Stress-tests `DWRITE_TEXT_RANGE` with `startPosition=10` and `length=~0u` variants across many setters.
  - Expected pattern: invalid overflow ranges -> `E_INVALIDARG`; boundary `~0u - 10` often accepted.
  - Covers font props, underline/strikethrough, locale, inline objects, drawing effects, typography, font collection, pair kerning.
- `test_HitTestTextRange()` / `test_HitTestTextPosition()`:
  - Verifies hit-test metrics fields (`textPosition`, `length`, `left/top/width/height`, `bidiLevel`, `isText`, `isTrimmed`).
  - Covers out-of-bounds positions, inline-object spans, trimmed lines, mandatory breaks (`\r`), mixed Arabic/Latin clusters, and reading-direction flips.

### Dependencies
- DirectWrite COM interfaces: `IDWriteFactory(6)`, `IDWriteTextFormat(3)`, `IDWriteTextLayout(1/4)`, font collection interfaces, typography, inline objects.
- Test infrastructure/macros: `ok`, `todo_wine`, `win_skip`, `ARRAY_SIZE/ARRAYSIZE`, helper creators (`create_factory`, `create_factory_iid`).
- Assumes system font availability for names like `Tahoma` and language tags (`en-us`, `ru`).

### Integration role
- `START_TEST(layout)` registers this file as a central conformance suite for `dwrite` layout behavior.
- This chunk adds advanced/edge-case coverage and final test registration, helping lock API compatibility with native DirectWrite semantics.

### Risks and compatibility hotspots
- Many assertions compare floating-point values directly (`==`), which can be backend-sensitive.
- `todo_wine` markers indicate known divergence or incomplete Wine behavior; these are high-value areas for future implementation work.
- Version/feature gating via `QueryInterface` means behavior differs by supported interface level (`TextLayout4`, `Factory6`).
- Range handling around `~0u` is subtle and error-prone; off-by-one/overflow bugs are likely regression points.

### Study notes
- `~0u` is used as “to end” sentinel; validity depends on `start + length` overflow rules.
- Automatic font-axis semantics differ between format objects and layout objects.
- Hit-testing behavior treats trimmed-away spans and inline objects as special metric regions (often non-text, zero height/width in specific cases).
- RTL/LTR and mixed-script cases materially affect `bidiLevel`, caret edge (`isTrailingHit`), and x-position expectations.
