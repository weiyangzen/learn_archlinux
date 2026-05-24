# Research: sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui/imstb_truetype.h

Source group: `group-017311-8572f5627acd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui/imstb_textedit.h`

- **Purpose**: Embedded `stb_textedit` core (v1.14) adapted for Dear ImGui text input widgets. It handles cursor movement, selection, edit operations, and fixed-capacity undo/redo for single-line and multi-line editing.
- **Important symbols/configuration**:
  - Compile-time contract macros: `STB_TEXTEDIT_STRING`, `STB_TEXTEDIT_STRINGLEN`, `STB_TEXTEDIT_LAYOUTROW`, `STB_TEXTEDIT_GETWIDTH`, `STB_TEXTEDIT_GETCHAR`, `STB_TEXTEDIT_INSERTCHARS`, `STB_TEXTEDIT_DELETECHARS`, keycode macros (`STB_TEXTEDIT_K_*`), `STB_TEXTEDIT_KEYTOTEXT`.
  - Tunables: `STB_TEXTEDIT_UNDOSTATECOUNT` (default `99`), `STB_TEXTEDIT_UNDOCHARCOUNT` (default `999`), `STB_TEXTEDIT_CHARTYPE`, `STB_TEXTEDIT_POSITIONTYPE`.
  - State/data: `STB_TexteditState`, `StbUndoState`, `StbUndoRecord`, `StbTexteditRow`.
  - Public API surface (as static functions in implementation mode): `stb_textedit_initialize_state`, `stb_textedit_click`, `stb_textedit_drag`, `stb_textedit_cut`, `stb_textedit_paste`, `stb_textedit_key`.
- **Dependencies**:
  - Requires `memmove` (`STB_TEXTEDIT_memmove` overridable).
  - Depends on host-provided string/layout/key abstractions via macros.
  - Dear ImGui patch adds `IM_ASSERT` checks in redo-discard path.
- **Integration role**:
  - Serves as the low-level editing engine beneath ImGui input handling in this test/shared UI stack.
  - Host code supplies text storage, glyph metrics/row layout, and key encoding; this file maps events to mutations/state transitions.
- **Risks**:
  - Fixed-size undo buffers can truncate history; behavior depends on macro sizing.
  - Not suitable for very large text (explicitly noted performance/scaling limits).
  - `row_count_per_page` must be set (`>0`) for multiline page up/down correctness.
  - Paste failure can delete current selection first (recoverable only via undo).
  - Local fork drift risk: `[DEAR IMGUI]` fixes differ from upstream stb and may need rebase maintenance.
- **Study notes**:
  - Best reading path: `stb_textedit_key` switch (behavior matrix) -> selection helpers -> undo/redo internals.
  - Key ImGui-local deltas: redo discard memmove bounds/assert fix; down-arrow behavior on last line guard; explicit note about upstream bugfix backport (`issue #321`).

---

## FILE: `sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui/imstb_truetype.h`

- **Purpose**: Embedded `stb_truetype` (v1.26) for font parsing, glyph metrics, curve extraction, rasterization to grayscale bitmaps, atlas packing, kerning lookup, and SDF generation.
- **Important symbols/configuration**:
  - Build mode: `STB_TRUETYPE_IMPLEMENTATION`, optional `STBTT_STATIC`.
  - Core types: `stbtt_fontinfo`, `stbtt_pack_context`, `stbtt_vertex`, `stbtt_bakedchar`, `stbtt_packedchar`.
  - Key APIs: `stbtt_InitFont`, `stbtt_FindGlyphIndex`, metric/kerning getters, bitmap/SDF creators, packing pipeline (`stbtt_PackBegin`/`PackFontRanges`/`PackEnd`).
  - Tunables/overrides: `STBTT_RASTERIZER_VERSION`, `STBTT_MAX_OVERSAMPLE`, allocator/math/memory/assert override macros (`STBTT_malloc`, `STBTT_free`, `STBTT_ifloor`, etc.).
- **Dependencies**:
  - C runtime headers (`math.h`, `stdlib.h`, `string.h`, `assert.h`) unless overridden.
  - Optional `stb_rect_pack.h`; includes internal fallback packer when absent.
  - No external Qt dependency inside the stb core itself.
- **Integration role**:
  - Provides Dear ImGui font atlas and glyph rasterization backend in this shared test environment.
  - Bridges raw font bytes to renderable quads/atlases and per-glyph metrics for UI text rendering.
- **Risks**:
  - Explicit security warning: **not safe for untrusted fonts** (insufficient bounds/range validation on font offsets).
  - Complex parser/rasterizer paths are sensitive to malformed input and precision edge cases.
  - Runtime/memory cost can be high (shape extraction, rasterization, SDF generation).
  - Local fork divergence: Dear ImGui carries warning/static-analysis fixes and targeted bug guards (e.g., divide-by-zero avoidance), so upstream sync requires care.
- **Study notes**:
  - Useful mental pipeline: init font/tables -> codepoint→glyph map -> glyph shape/metrics -> rasterizer -> optional atlas packing.
  - Kerning path prioritizes `GPOS` when present, otherwise `kern`.
  - Packing pipeline is split-capable (`GatherRects`/`PackRects`/`RenderIntoRects`) and supports oversampling plus missing-glyph policy.
  - SDF path is analytically computed and significantly slower; treat as quality-oriented, not cheap per-frame work.

