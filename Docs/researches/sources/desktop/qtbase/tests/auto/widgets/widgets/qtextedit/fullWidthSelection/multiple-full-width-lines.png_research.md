# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qtextedit/fullWidthSelection/multiple-full-width-lines.png

Source group: `group-016841-2fcf29fbb0b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/qtbase/tests/auto/widgets/widgets/qtextedit/fullWidthSelection/centered-fully-selected.png](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/widgets/qtextedit/fullWidthSelection/centered-fully-selected.png)
- **Purpose**: Golden image for `tst_QTextEdit::fullWidthSelection()` row `"centered fully selected"` (`cursorFrom=0`, `cursorTo=15`), validating full-width highlight behavior when the centered first line is fully selected.
- **Important symbols/configuration**: Bound in `fullWidthSelection_data()` to this filename; rendered with custom style returning `SH_RichText_FullWidthSelection=1`, transparent text, highlight color `(239,221,85)`, fixed test font `__Qt__Box__Engine__` size 11, widget size `300x390`.
- **Dependencies**: `QTextEdit`, `QTextCursor`, `QCommonStyle`, `QPalette`, `QImageReader`; compared via `compareWidgetAndImage()` with per-channel tolerance `<=20`.
- **Integration role**: Visual regression baseline for centered-line full-span selection path plus coexistence with `ExtraSelection{FullWidthSelection=true}` use case.
- **Risks**: Fragile to rendering changes (font metrics, DPI behavior, antialiasing, style/palette tweaks).
- **Study notes**: This file is only meaningful with `QT_BUILD_INTERNAL` tests enabled and with `ForceSystemDpiHelper` disabling `Qt::AA_Use96Dpi`.

### [sources/desktop/qtbase/tests/auto/widgets/widgets/qtextedit/fullWidthSelection/centered-partly-selected.png](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/widgets/qtextedit/fullWidthSelection/centered-partly-selected.png)
- **Purpose**: Golden image for row `"centered partly selected"` (`cursorFrom=2`, `cursorTo=15`), stressing right-side fill behavior on a centered line when selection starts mid-line.
- **Important symbols/configuration**: Same full-width style hint and palette setup as above; filename wired in `fullWidthSelection_data()`.
- **Dependencies**: Same render/compare path (`viewport()->render` into `QImage`, then PNG compare).
- **Integration role**: Guards centered alignment edge case where selection rectangle should extend to full line width, not only glyph bounds.
- **Risks**: Small horizontal shifts from layout/font changes can break baseline.
- **Study notes**: Useful as the counterpart to `centered-fully-selected.png` for centered-block partial-vs-full selection semantics.

### [sources/desktop/qtbase/tests/auto/widgets/widgets/qtextedit/fullWidthSelection/last-char-on-line.png](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/widgets/qtextedit/fullWidthSelection/last-char-on-line.png)
- **Purpose**: Golden image for row `"last char on line"` (`cursorFrom=42`, `cursorTo=44`), targeting selection around a visual line end.
- **Important symbols/configuration**: Driven by long inserted paragraph in `fullWidthSelection()`; line wrapping is active (default mode).
- **Dependencies**: QText layout line breaking + full-width style hint + image comparator.
- **Integration role**: Regression check for boundary behavior at wrapped line endings.
- **Risks**: Highly sensitive to line-break recalculation from text/layout engine changes.
- **Study notes**: Distinct from paragraph-end case; isolates line-end geometry rather than block-end geometry.

### [sources/desktop/qtbase/tests/auto/widgets/widgets/qtextedit/fullWidthSelection/last-char-on-parag.png](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/widgets/qtextedit/fullWidthSelection/last-char-on-parag.png)
- **Purpose**: Golden image for row `"last char on parag"` (`cursorFrom=545`, `cursorTo=548`), validating full-width selection near paragraph boundary.
- **Important symbols/configuration**: Uses same inserted demo text containing newline-separated trailing content (`...\nfoo\n`).
- **Dependencies**: Paragraph/block handling in `QTextDocument` + full-width paint logic.
- **Integration role**: Ensures block-end selection rendering does not regress relative to line-end rendering.
- **Risks**: Block boundary or newline handling changes can invalidate this baseline even without visible behavior intent change.
- **Study notes**: Pairs naturally with `last-char-on-line.png` to separate line-wrap and paragraph-end failure modes.

### [sources/desktop/qtbase/tests/auto/widgets/widgets/qtextedit/fullWidthSelection/multiple-full-width-lines.png](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/widgets/qtextedit/fullWidthSelection/multiple-full-width-lines.png)
- **Purpose**: Golden image for row `"multiple full width lines"` (`cursorFrom=20`, `cursorTo=60`), verifying highlight continuation across multiple wrapped lines.
- **Important symbols/configuration**: Same style/palette/font setup; selection span intentionally long.
- **Dependencies**: Multi-line selection painting in `QTextEdit` viewport rendering.
- **Integration role**: Catches regressions where full-width fill is applied inconsistently line-to-line.
- **Risks**: Wrapping algorithm changes can shift which lines are covered and fail comparison.
- **Study notes**: Complements single-line baseline to cover continuity across visual lines.

### [sources/desktop/qtbase/tests/auto/widgets/widgets/qtextedit/fullWidthSelection/nowrap_long.png](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/widgets/qtextedit/fullWidthSelection/nowrap_long.png)
- **Purpose**: Golden image for `tst_QTextEdit::fullWidthSelection2()` (not table-driven), testing `ExtraSelection` full-width marker under `QTextEdit::NoWrap`.
- **Important symbols/configuration**: `widget.setLineWrapMode(QTextEdit::NoWrap)`, base color forced white, text `"foo"`, cursor position `1`, `FullWidthSelection=true`, red background in extra selection.
- **Dependencies**: `fullWidthSelection2()` setup + same `compareWidgetAndImage()` pipeline.
- **Integration role**: Isolates no-wrap behavior and extra-selection path independent of the style-hint-driven normal text selection cases.
- **Risks**: No-wrap paint path differences across platforms/backends can cause false positives.
- **Study notes**: This is the only baseline in this folder tied to `fullWidthSelection2()`.

### [sources/desktop/qtbase/tests/auto/widgets/widgets/qtextedit/fullWidthSelection/single-full-width-line.png](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/widgets/qtextedit/fullWidthSelection/single-full-width-line.png)
- **Purpose**: Golden image for row `"single full width line"` (`cursorFrom=20`, `cursorTo=30`), verifying a one-line full-width highlight span.
- **Important symbols/configuration**: Same `fullWidthSelection()` fixtures as other table rows; shorter range than multi-line case.
- **Dependencies**: Line-level selection geometry and full-width background painting.
- **Integration role**: Baseline for minimal non-centered line span, acts as control against multi-line case.
- **Risks**: Minor glyph metric changes can alter whether selection remains single-line.
- **Study notes**: Useful for quickly triaging whether a failure is line-breaking-related or full-width fill logic-related.

### Cross-file notes
- All files are PNG RGB, `300x390`, used as strict visual baselines in `tst_qtextedit.cpp`.
- Comparator allows small per-channel tolerance (`20`) but otherwise enforces pixel-level consistency and writes `failed_*.png` on mismatch.
- Main shared risk is environment/render drift; test mitigations include forced test font and temporary DPI attribute override.

