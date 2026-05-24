# Research: sources/desktop/qtbase/src/gui/doc/images/qpainter-concentriccircles.png

Source group: `group-014291-ca2cb6d0a592`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/gui/doc/images/qpainter-compositiondemo.png`
- **Purpose:** Demo image for QPainter composition/blending behavior.
- **Important symbols/configuration:** PNG, `262x230`, `8-bit RGB`.
- **Dependencies:** QDoc image inclusion in QPainter docs.
- **Integration role:** Referenced from [`qpainter.cpp:1278`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qpainter.cpp:1278) via `\inlineimage qpainter-compositiondemo.png`.
- **Risks:** If composition rules/examples in code/docs change, this visual can become semantically stale.
- **Study notes:** Verify nearby composition-mode prose still matches what the screenshot depicts.

### `sources/desktop/qtbase/src/gui/doc/images/qpainter-compositionmode1.png`
- **Purpose:** First composition-mode illustration set (Source/SourceOver/etc).
- **Important symbols/configuration:** PNG, `600x127`, `4-bit colormap`.
- **Dependencies:** QDoc `\image` rendering.
- **Integration role:** Referenced at [`qpainter.cpp:2186`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qpainter.cpp:2186).
- **Risks:** Palette/4-bit asset may show banding if reused in different doc themes/scales.
- **Study notes:** Check the mode labels in image align with current `QPainter::CompositionMode` descriptions.

### `sources/desktop/qtbase/src/gui/doc/images/qpainter-compositionmode2.png`
- **Purpose:** Second composition-mode illustration set (SourceOut/... families).
- **Important symbols/configuration:** PNG, `600x126`, `4-bit colormap`.
- **Dependencies:** QDoc `\image` rendering.
- **Integration role:** Referenced at [`qpainter.cpp:2189`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qpainter.cpp:2189).
- **Risks:** Same staleness risk as mode1; subtle mislabeling would misteach blending semantics.
- **Study notes:** Validate mode ordering and naming consistency across both compositionmode images.

### `sources/desktop/qtbase/src/gui/doc/images/qpainter-concentriccircles.png`
- **Purpose:** Visual for concentric-circles drawing / transformation explanation.
- **Important symbols/configuration:** PNG, `400x398`, `8-bit RGB`.
- **Dependencies:** QDoc inline image loading.
- **Integration role:** Referenced at [`qpainter.cpp:1145`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qpainter.cpp:1145).
- **Risks:** High-detail bitmap; scaling in docs may reduce legibility.
- **Study notes:** Confirm it still matches the transformation narrative around that section.

### `sources/desktop/qtbase/src/gui/doc/images/qpainter-ellipse.png`
- **Purpose:** Basic ellipse outline example for drawing primitives.
- **Important symbols/configuration:** PNG, `92x92`, `8-bit colormap`.
- **Dependencies:** QDoc inline image.
- **Integration role:** Referenced at [`qpainter.cpp:4043`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qpainter.cpp:4043).
- **Risks:** Tiny icon-sized asset can blur on HiDPI scaling.
- **Study notes:** Compare with `drawEllipse` docs to ensure style (outline/fill) is still accurate.

### `sources/desktop/qtbase/src/gui/doc/images/qpainter-gradients.png`
- **Purpose:** Example output for gradient painting.
- **Important symbols/configuration:** PNG, `154x175`, `8-bit RGB`.
- **Dependencies:** QDoc inline image.
- **Integration role:** Referenced at [`qpainter.cpp:1085`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qpainter.cpp:1085).
- **Risks:** Color-management differences across viewers can slightly alter perceived gradient quality.
- **Study notes:** Keep in sync with gradient API examples and stop/interpolation descriptions.

### `sources/desktop/qtbase/src/gui/doc/images/qpainter-line.png`
- **Purpose:** Basic diagonal line primitive illustration.
- **Important symbols/configuration:** PNG, `87x86`, `8-bit colormap`.
- **Dependencies:** QDoc inline image.
- **Integration role:** Referenced at [`qpainter.cpp:3223`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qpainter.cpp:3223).
- **Risks:** Minimal asset; easy for antialiasing expectations to diverge from modern defaults.
- **Study notes:** Verify docs around pen width/cap/join mention what this image does not show.

### `sources/desktop/qtbase/src/gui/doc/images/qpainter-painterpaths.png`
- **Purpose:** High-level painter paths concept/demo image.
- **Important symbols/configuration:** PNG, `209x256`, `8-bit RGB`.
- **Dependencies:** QDoc inline image.
- **Integration role:** Referenced at [`qpainter.cpp:1060`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qpainter.cpp:1060).
- **Risks:** If path APIs evolve (fill rule, stroking semantics), image may underrepresent behavior.
- **Study notes:** Cross-check with `QPainterPath` section terminology and examples.

### `sources/desktop/qtbase/src/gui/doc/images/qpainter-path.png`
- **Purpose:** Bezier/path primitive illustration.
- **Important symbols/configuration:** PNG, `69x70`, `8-bit colormap`.
- **Dependencies:** QDoc inline image.
- **Integration role:** Referenced at [`qpainter.cpp:3178`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qpainter.cpp:3178).
- **Risks:** Small size limits clarity for control-point intuition.
- **Study notes:** Ensure nearby text explains control points since image alone is compact.

### `sources/desktop/qtbase/src/gui/doc/images/qpainter-pathstroking.png`
- **Purpose:** Path stroking demo (stroke expansion/joins/caps style context).
- **Important symbols/configuration:** PNG, `158x168`, `8-bit RGBA`.
- **Dependencies:** QDoc inline image with alpha channel support.
- **Integration role:** Referenced at [`qpainter.cpp:1086`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qpainter.cpp:1086).
- **Risks:** Transparency blending may appear differently on non-white doc backgrounds.
- **Study notes:** Recheck against current stroke options (`QPen`, cosmetic pens, joins/caps).

### `sources/desktop/qtbase/src/gui/doc/images/qpainter-pie.png`
- **Purpose:** Pie-slice primitive illustration.
- **Important symbols/configuration:** PNG, `84x84`, `8-bit colormap`.
- **Dependencies:** QDoc inline image.
- **Integration role:** Referenced at [`qpainter.cpp:4238`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qpainter.cpp:4238).
- **Risks:** Angle direction/zero-angle conventions can be misunderstood if image is outdated.
- **Study notes:** Verify consistency with `drawPie` angle-unit explanation.

### `sources/desktop/qtbase/src/gui/doc/images/qpainter-polygon.png`
- **Purpose:** Polygon primitive illustration (four-sided sample).
- **Important symbols/configuration:** PNG, `96x97`, `8-bit colormap`.
- **Dependencies:** QDoc inline image.
- **Integration role:** Referenced at [`qpainter.cpp:4633`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qpainter.cpp:4633) and [`qpainter.cpp:4746`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qpainter.cpp:4746).
- **Risks:** Shared image for multiple polygon APIs can hide API-specific nuance.
- **Study notes:** Confirm both call sites intentionally reuse the same visual semantics.

### `sources/desktop/qtbase/src/gui/doc/images/qpainter-rectangle.png`
- **Purpose:** Rectangle outline primitive illustration.
- **Important symbols/configuration:** PNG, `92x72`, `4-bit colormap`.
- **Dependencies:** QDoc inline image.
- **Integration role:** Referenced at [`qpainter.cpp:3269`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qpainter.cpp:3269).
- **Risks:** Very low-color asset; possible visual mismatch with anti-aliased modern rendering.
- **Study notes:** Check docs clarify this is a conceptual example, not pixel-exact output.

### `sources/desktop/qtbase/src/gui/doc/images/qpainter-rotation.png`
- **Purpose:** Clock example with rotation transform applied.
- **Important symbols/configuration:** PNG, `116x115`, `8-bit RGB`.
- **Dependencies:** QDoc inline image use in both overview and API docs.
- **Integration role:** Referenced in [`coordsys.qdoc:178`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/doc/src/coordsys.qdoc:178) and [`qpainter.cpp:1174`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qpainter.cpp:1174).
- **Risks:** Transform-order explanations can drift if image isn’t regenerated with current example code.
- **Study notes:** Validate it still pairs correctly with scale/translation/rotation narrative.

### `sources/desktop/qtbase/src/gui/doc/images/qpainter-roundrect.png`
- **Purpose:** Rounded rectangle outline primitive illustration.
- **Important symbols/configuration:** PNG, `91x75`, `8-bit colormap`.
- **Dependencies:** QDoc inline image.
- **Integration role:** Referenced at [`qpainter.cpp:3979`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qpainter.cpp:3979).
- **Risks:** Corner-radius interpretation (absolute vs relative APIs) may be underexplained by image alone.
- **Study notes:** Ensure docs around radius parameters cover what the picture simplifies.

### `sources/desktop/qtbase/src/gui/doc/images/qpainter-scale.png`
- **Purpose:** Clock example with scale transform applied.
- **Important symbols/configuration:** PNG, `116x115`, `8-bit RGB`.
- **Dependencies:** QDoc inline image.
- **Integration role:** Referenced in [`coordsys.qdoc:179`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/doc/src/coordsys.qdoc:179) and [`qpainter.cpp:1175`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qpainter.cpp:1175).
- **Risks:** Same conceptual drift risk as `qpainter-rotation.png`.
- **Study notes:** Confirm both files still represent distinct transforms clearly at current display size.

### `sources/desktop/qtbase/src/gui/doc/images/qpainter-text-bounds.png`
- **Purpose:** Text rendering with bounding rectangles.
- **Important symbols/configuration:** PNG, `115x55`, `8-bit RGBA`.
- **Dependencies:** QDoc inline image, alpha-aware rendering.
- **Integration role:** Referenced at [`qpainter.cpp:5800`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qpainter.cpp:5800), [`qpainter.cpp:5862`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qpainter.cpp:5862), [`qpainter.cpp:5905`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qpainter.cpp:5905).
- **Risks:** Font/rendering engine changes can desync glyph metrics from drawn bounds.
- **Study notes:** Revalidate whenever default font metrics or text-layout behavior changes.

