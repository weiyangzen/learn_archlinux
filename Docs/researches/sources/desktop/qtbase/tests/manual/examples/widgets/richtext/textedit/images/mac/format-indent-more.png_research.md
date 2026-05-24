# Research: sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/mac/format-indent-more.png

Source group: `group-017138-18a9c67bfa07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/mac/checkbox-checked.png`
- **Purpose**: Mac-style checked checkbox icon for the rich text editor example UI.
- **Important symbols/config**: PNG `IHDR` indicates ~32x32, indexed (`color type 3`), with `PLTE` + `tRNS`; metadata includes `tEXt Software=www.inkscape.org` and `Title=Gnome Symbolic Icon Theme`.
- **Dependencies**: Consumed as a static resource by Qt resource packaging (`.qrc`) and loaded via `QIcon/QPixmap`.
- **Integration role**: Represents toggled checkbox state in toolbar/content demo assets.
- **Risks**: Indexed palette + fixed-size asset can look soft on HiDPI; origin/license tracking should stay documented.
- **Study notes**: Verify checked/unchecked pair visual consistency against `checkbox.png`.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/mac/checkbox.png`
- **Purpose**: Mac-style unchecked checkbox icon.
- **Important symbols/config**: PNG ~32x32 indexed (`type 3`) with palette/transparency chunks; same Inkscape/Gnome-theme style metadata lineage.
- **Dependencies**: Qt resource system; raster icon loading.
- **Integration role**: Base state paired with checked variant.
- **Risks**: State mismatch risk if replacement touches only one of the pair.
- **Study notes**: Keep both checkbox assets updated together.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/mac/editcopy.png`
- **Purpose**: Copy action toolbar/menu icon.
- **Important symbols/config**: PNG ~32x32 RGBA (`type 6`), single raster `IDAT`.
- **Dependencies**: Qt icon assignment to edit actions.
- **Integration role**: Visual affordance for copy operation in text editor demo.
- **Risks**: Non-vector asset may blur under scaling.
- **Study notes**: Check color/contrast parity with cut/paste/undo/redo icons.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/mac/editcut.png`
- **Purpose**: Cut action icon.
- **Important symbols/config**: PNG ~32x32 RGBA; includes `gAMA` and `tEXt Software=Adobe ImageReady`.
- **Dependencies**: Qt resource icon loading.
- **Integration role**: Edit command visual set.
- **Risks**: Gamma metadata differences can produce subtle cross-platform color shifts.
- **Study notes**: Normalize export pipeline if icons come from mixed tools.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/mac/editpaste.png`
- **Purpose**: Paste action icon.
- **Important symbols/config**: PNG ~32x32 RGBA.
- **Dependencies**: `.qrc` embedding and action icon binding.
- **Integration role**: Completes copy/cut/paste cluster.
- **Risks**: Style drift if modified independently.
- **Study notes**: Validate at 1x/2x rendering.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/mac/editredo.png`
- **Purpose**: Redo action icon.
- **Important symbols/config**: PNG ~32x32 RGBA; Adobe ImageReady metadata present.
- **Dependencies**: Undo/redo action icon mapping.
- **Integration role**: Paired with undo for edit history controls.
- **Risks**: Directional semantics must match locale expectations.
- **Study notes**: Compare shape direction with `editundo.png`.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/mac/editundo.png`
- **Purpose**: Undo action icon.
- **Important symbols/config**: PNG ~32x32 RGBA; Adobe ImageReady metadata.
- **Dependencies**: QAction icon assignment.
- **Integration role**: History navigation UI.
- **Risks**: Pair inconsistency with redo harms usability.
- **Study notes**: Test icon clarity at small toolbar sizes.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/mac/exportpdf.png`
- **Purpose**: Export-to-PDF action icon.
- **Important symbols/config**: PNG appears larger than others (likely 128x128 RGBA); includes large `Raw profile type exif`, `bKGD`, `pHYs`, `tIME`.
- **Dependencies**: Qt resource embedding; downscaled display likely.
- **Integration role**: File/export command icon.
- **Risks**: Oversized bitmap increases resource size; inconsistent resolution vs 32px set.
- **Study notes**: Confirm runtime target size and whether a smaller source would suffice.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/mac/filenew.png`
- **Purpose**: New document action icon.
- **Important symbols/config**: PNG ~32x32 RGBA; Adobe ImageReady metadata.
- **Dependencies**: File action icon mapping.
- **Integration role**: Core file-operation icon set.
- **Risks**: Potential visual mismatch with open/save/print if edited alone.
- **Study notes**: Evaluate cohesion of all `file*.png` assets.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/mac/fileopen.png`
- **Purpose**: Open document icon.
- **Important symbols/config**: PNG ~32x32 RGBA.
- **Dependencies**: Qt resource + file-open action.
- **Integration role**: File workflow entry point.
- **Risks**: Raster-only scaling limits.
- **Study notes**: Check icon distinguishability from save/export icons.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/mac/fileprint.png`
- **Purpose**: Print action icon.
- **Important symbols/config**: PNG ~32x32 RGBA.
- **Dependencies**: Print QAction and resource path.
- **Integration role**: File/output operation.
- **Risks**: Low-contrast printer glyphs can be hard to parse on dark/light themes.
- **Study notes**: Verify contrast in both palette modes if app supports theme changes.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/mac/filesave.png`
- **Purpose**: Save action icon.
- **Important symbols/config**: PNG appears larger (likely 128x128 RGBA), includes `sBIT`/`pHYs`.
- **Dependencies**: Qt resource bundling and icon scaling.
- **Integration role**: Core file operation.
- **Risks**: Resource bloat + inconsistent source dimensions within same toolbar set.
- **Study notes**: Audit all icon dimensions for consistency.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/mac/format-indent-less.png`
- **Purpose**: Decrease indent command icon.
- **Important symbols/config**: PNG ~32x32 RGBA with `bKGD/pHYs/tIME`.
- **Dependencies**: Paragraph-format action binding.
- **Integration role**: Formatting controls group.
- **Risks**: Directional ambiguity in RTL contexts.
- **Study notes**: Validate semantics against editor behavior in LTR/RTL docs.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/mac/format-indent-more.png`
- **Purpose**: Increase indent command icon.
- **Important symbols/config**: PNG ~32x32 indexed (`type 3`) with `PLTE`/`tRNS`.
- **Dependencies**: Formatting action icon pipeline.
- **Integration role**: Pair for indent controls.
- **Risks**: Different color model than most icons may render slightly differently.
- **Study notes**: Compare anti-alias quality vs RGBA peers.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/mac/textbold.png`
- **Purpose**: Bold toggle icon.
- **Important symbols/config**: PNG ~32x32 RGBA.
- **Dependencies**: Font-style QAction.
- **Integration role**: Text style toolbar cluster.
- **Risks**: Style icon must remain legible at small sizes.
- **Study notes**: Test alongside italic/underline for visual balance.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/mac/textcenter.png`
- **Purpose**: Align center icon.
- **Important symbols/config**: PNG ~32x32 RGBA; Adobe ImageReady metadata.
- **Dependencies**: Alignment action group.
- **Integration role**: Paragraph alignment controls.
- **Risks**: Misalignment glyph ambiguity if too stylized.
- **Study notes**: Verify grouping with left/right/justify icons.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/mac/textitalic.png`
- **Purpose**: Italic toggle icon.
- **Important symbols/config**: PNG ~32x32 RGBA.
- **Dependencies**: Font-style actions.
- **Integration role**: Rich text inline formatting.
- **Risks**: Thin strokes may lose clarity on low DPI.
- **Study notes**: Check hover/disabled state rendering if tinted by style engine.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/mac/textjustify.png`
- **Purpose**: Justify alignment icon.
- **Important symbols/config**: PNG ~32x32 RGBA.
- **Dependencies**: Alignment command mapping.
- **Integration role**: Completes alignment quartet.
- **Risks**: Can be confused with center icon if line pattern not distinct.
- **Study notes**: Inspect pixel-level differentiation among alignment icons.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/mac/textleft.png`
- **Purpose**: Align left icon.
- **Important symbols/config**: PNG ~32x32 RGBA.
- **Dependencies**: Alignment action.
- **Integration role**: Paragraph formatting.
- **Risks**: Locale-specific expectations in RTL documents.
- **Study notes**: Ensure command behavior and icon semantics match in RTL mode.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/mac/textright.png`
- **Purpose**: Align right icon.
- **Important symbols/config**: PNG ~32x32 RGBA.
- **Dependencies**: Alignment action group.
- **Integration role**: Paired with left/center/justify.
- **Risks**: Directional confusion if mirrored unintentionally in UI toolkit style.
- **Study notes**: Validate final icon orientation at runtime.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/mac/textunder.png`
- **Purpose**: Underline toggle icon.
- **Important symbols/config**: PNG ~32x32 RGBA.
- **Dependencies**: Character-format action.
- **Integration role**: Text emphasis controls.
- **Risks**: Underline indicator can be too subtle at small size.
- **Study notes**: Compare with `textundercolor.png` for feature distinction.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/mac/textundercolor.png`
- **Purpose**: Underline color or text-color-related icon (naming implies underline color control).
- **Important symbols/config**: PNG 24x24 indexed (`type 3`), includes extensive metadata: EXIF raw profile, ICC profile, and XMP (GIMP 2.10 history, 2021 timestamps).
- **Dependencies**: Formatting color action, Qt resource parsing for indexed PNG + profiles.
- **Integration role**: Advanced formatting tool alongside underline/bold/italic.
- **Risks**: Rich metadata inflates file size; mixed creation pipeline may cause inconsistency.
- **Study notes**: Candidate for metadata stripping if reproducibility/licensing policy allows.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/mac/zoomin.png`
- **Purpose**: Zoom-in action icon.
- **Important symbols/config**: PNG ~32x32 RGBA.
- **Dependencies**: View/zoom controls.
- **Integration role**: Document view scaling UI.
- **Risks**: Plus/minus legibility at small rendered size.
- **Study notes**: Validate visual pair coherence with `zoomout.png`.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/mac/zoomout.png`
- **Purpose**: Zoom-out action icon.
- **Important symbols/config**: PNG ~32x32 RGBA.
- **Dependencies**: Zoom action mapping.
- **Integration role**: Completes zoom control pair.
- **Risks**: Pair mismatch or low contrast reduces usability.
- **Study notes**: Check consistent stroke weight with zoom-in icon.

**Cross-file integration summary**
- These are static toolbar/command icons for the Qt richtext `textedit` manual example, packaged through Qt resources and mapped to editor actions.
- Main technical risks across the set are mixed source resolutions, mixed color models (indexed vs RGBA), and metadata/toolchain inconsistency (Inkscape, ImageReady, GIMP/XMP).

