## `sources/graphics/mesa/src/imgui/imgui_draw.cpp` (chunk `00002/00002`)

### Purpose
- Implements core text layout/rendering internals for ImGui draw lists: character classification, word wrapping, text size calculation, glyph quad emission, and small internal shape helpers.
- Includes built-in stb-based decompression plus embedded compressed default font blobs (ProggyClean, ProggyForever minimal).

### Important symbols and configuration
- Text classifier setup:
  - `ImTextInitClassifiers()`
  - `g_CharClassifierIsSeparator_0000_007f`, `g_CharClassifierIsSeparator_3000_300f`
  - `ImTextClassifierSetCharClass*` helpers and `ImTextClassifierGet` macro
- Wrapping and measuring:
  - `ImFontCalcWordWrapPositionEx(...)`
  - `ImFontCalcTextSizeEx(...)`
  - `ImFont::CalcWordWrapPosition(...)`, `ImFont::CalcTextSizeA(...)`
- Rendering:
  - `ImFont::RenderChar(...)`
  - `ImFont::RenderText(...)` (explicit warning: unstable internals, use `ImDrawList::AddText()`)
- Render helpers:
  - `ImGui::RenderArrow`, `RenderBullet`, `RenderCheckMark`, `RenderArrowPointingAt`
  - `RenderRectFilledInRangeH`, `RenderRectFilledWithHole`, `CalcRoundingFlagsForRectInRect`
  - `RenderColorRectWithAlphaCheckerboard`
- Compile-time gates:
  - `#ifndef IMGUI_DISABLE_DEFAULT_FONT`
  - `#ifndef IMGUI_DISABLE`
- Text/render flags used:
  - `ImDrawTextFlags_WrapKeepBlanks`, `ImDrawTextFlags_StopOnNewLine`, `ImDrawTextFlags_CpuFineClip`

### Dependencies
- Relies on ImGui core draw/font types and buffers:
  - `ImFont`, `ImFontBaked`, `ImFontGlyph`, `ImDrawList`, `ImDrawVert`, `ImDrawIdx`, `ImRect`, `ImVec*`
- Uses UTF-8 and text helpers:
  - `ImTextCharFromUtf8`, `ImTextCountUtf8BytesFromChar`, `ImTextCalcWordWrapNextLineStart`
- Glyph loading path:
  - `BuildLoadGlyphGetAdvanceOrFallback(...)` may trigger atlas updates while rendering
- Decompression section depends on local stb-style routines (`stb_decompress_*`, `stb_adler32`)

### Integration role
- Sits on the critical path from UI text input to final GPU-ready draw-list geometry:
  - classifies characters for wrap behavior
  - computes line breaks and text extents
  - emits clipped glyph quads directly into draw list buffers
- Supplies reusable low-level primitives used by widgets/themes (arrows, checkmarks, checkerboard alpha preview, rounded fill slicing).

### Risks and edge cases
- `RenderText()` has a retry path (`goto begin`) when missing glyphs alter draw commands; fragile but intentional.
- Large unwrapped single-line text may still over-reserve and is explicitly noted as potentially problematic.
- Word-wrap logic is intentionally simple (English-focused) with known limitations around narrow wrapping and separator customization.
- Classifier init uses global static arrays; assumes one-time init pattern.
- Decompressor uses global static state (`stb__*`), so it is not re-entrant/thread-safe by design.
- CPU fine clipping only supports axis-aligned quad clipping.

### Study notes
- Good call-chain to trace: `ImDrawList::AddText()` → `ImFont::RenderText()` → glyph quad writes.
- For wrap behavior understanding, start with `ImFontCalcWordWrapPositionEx()` and compare with comments/examples in function.
- For performance-sensitive paths, inspect:
  - pre-reserve/unreserve behavior in `RenderText()`
  - inline quad emission vs helper calls
  - fallback glyph loading branch frequency.
- Embedded font arrays are data-only; the actionable logic is in decompression + default font data accessors (`GetDefaultCompressedFontDataProggyClean/Forever`).
