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
