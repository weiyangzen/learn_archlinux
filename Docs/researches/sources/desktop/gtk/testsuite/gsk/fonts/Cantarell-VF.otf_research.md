# Research: sources/desktop/gtk/testsuite/gsk/fonts/Cantarell-VF.otf

Source group: `group-010751-a60bb13d0932`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/testsuite/gsk/fonts/Cantarell-VF.otf`

- **Purpose**
  - Primary real-world text face for GSK text rendering/parser tests that specify `font: "Cantarell ..."` in `.node` fixtures.
  - Acts as a deterministic local fallback via test-specific fontconfig config (`FONTCONFIG_FILE=.../fonts/fonts.conf` with `<dir prefix="relative">.</dir>`).

- **Important symbols/configuration**
  - OTF/CFF2 **variable font** (`OTTO`, `CFF2`) with variable-font tables (`fvar`, `avar`, `HVAR`, `MVAR`, `STAT`), plus shaping/layout tables (`GSUB`, `GPOS`, `cmap`).
  - Name metadata in dump indicates **Cantarell Regular v0.301**, weight axis instances (Thin/Light/Regular/Bold/Extra Bold), SIL OFL licensing text.

- **Dependencies**
  - Resolved through **fontconfig** in test env.
  - Consumed by GTK/GSK text stack (Pango/HarfBuzz/FreeType path in practice).

- **Integration role**
  - Nodeparser and compare fixtures under `testsuite/gsk` use `font: "Cantarell ..."` broadly; this file is the local face intended to satisfy those requests in CI-like runs.
  - Helps keep glyph selection/metrics stable versus host-installed fonts.

- **Risks**
  - Any change to font version, axis defaults, or OpenType tables can shift metrics/kerning/shaping and invalidate many golden `.ref.node` expectations.
  - If fontconfig resolution fails, tests may silently pick a system Cantarell variant and become non-reproducible.

- **Study notes**
  - Best next step for deep diffs: map failing text fixtures to exact glyph advances/positions before/after font changes.
  - Keep this file and `fonts.conf` treated as a coupled test fixture.

---

## FILE: `sources/desktop/gtk/testsuite/gsk/fonts/boxes.ttf`

- **Purpose**
  - Minimal synthetic test font for precise glyph rasterization behavior checks (especially hinting/subpixel behavior), rather than real typography.

- **Important symbols/configuration**
  - Very small glyph set (from `boxes.ttx`): `.notdef`, `A`, `B`, `C`, `T`; cmap only maps U+0041/U+0042/U+0043/U+0054.
  - Includes explicit TrueType hinting programs (`fpgm`, `prep`, `cvt`) and controlled metrics (`unitsPerEm=2048`, simple `hmtx`), making rendering behavior tightly constrained.

- **Dependencies**
  - Used by GSK text rendering pipeline through embedded `data:font/ttf;base64,...` in fixtures like `compare/glyph-antialias.node` and `compare/glyph-subpixel-position.node`.
  - Depends on FreeType hinting/interpreter behavior.

- **Integration role**
  - Provides a controlled font blob for tests that exercise `hint-style`, `antialias`, and fractional positioning without variability from complex production fonts.
  - `boxes.ttx` is effectively the readable source-of-truth for inspecting/editing this fixture.

- **Risks**
  - Tiny changes in outlines/hint bytecode/metrics can flip pixel-level expected outputs.
  - Renderer/library version differences can expose hinting sensitivity; this font is intentionally high-signal for such regressions.

- **Study notes**
  - When debugging text AA/subpixel regressions, start with boxes-based fixtures first; they isolate rasterizer behavior better than Cantarell-based cases.
  - If editing, regenerate and re-verify both binary/font-blob users to avoid drift between `boxes.ttf`, `boxes.ttx`, and embedded base64 fixtures.

