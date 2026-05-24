# Research: sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/win/format-indent-more.png

Source group: `group-017139-5347a437d6f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/win/checkbox-checked.png`
- **Purpose:** Checked checkbox icon for rich-text UI controls in the manual `textedit` example.
- **Key symbols/config:** `IHDR` is `32x32`, indexed color (`bit depth 8`, `color type 3`), with `PLTE`/`tRNS`; metadata includes Inkscape + “Gnome Symbolic Icon Theme”.
- **Dependencies:** Qt PNG decoding support (`qpng`) and whatever icon-loading path maps this filename.
- **Integration role:** Represents the “on/checked” state paired with `checkbox.png`.
- **Risks / study notes:** Indexed palette + transparency can render differently on scaling; verify checked/unchecked contrast at high DPI.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/win/checkbox.png`
- **Purpose:** Unchecked checkbox icon matching the checked variant.
- **Key symbols/config:** `32x32`, indexed PNG (`color type 3`), palette-based grayscale look, Inkscape metadata.
- **Dependencies:** Same PNG loader/icon lookup flow as the checked version.
- **Integration role:** Baseline/false state for checkbox visuals.
- **Risks / study notes:** Keep visual metrics aligned with `checkbox-checked.png` to avoid state-jump artifacts.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/win/editcopy.png`
- **Purpose:** Toolbar/menu icon for Copy action.
- **Key symbols/config:** `24x24`, RGBA PNG (`color type 6`), full alpha.
- **Dependencies:** QAction/QToolButton icon binding (filename-driven in sample assets).
- **Integration role:** Communicates clipboard copy operation in text editor actions.
- **Risks / study notes:** Non-vector raster may look soft on fractional scaling; verify with high-DPI device pixel ratios.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/win/editcut.png`
- **Purpose:** Icon for Cut action.
- **Key symbols/config:** `32x32`, RGBA PNG with rich color detail.
- **Dependencies:** Same action icon pipeline as copy/paste.
- **Integration role:** Standard edit command set in the demo.
- **Risks / study notes:** Size differs from many `24x24` assets in this folder; check runtime scaling consistency.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/win/editpaste.png`
- **Purpose:** Icon for Paste action.
- **Key symbols/config:** `24x24`, RGBA PNG.
- **Dependencies:** Clipboard-action UI wiring plus PNG plugin.
- **Integration role:** Completes copy/cut/paste action cluster.
- **Risks / study notes:** Keep style coherence with copy/cut; mixed source styles can make toolbar visually uneven.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/win/editredo.png`
- **Purpose:** Redo command icon.
- **Key symbols/config:** `32x32`, RGBA PNG; Adobe ImageReady metadata present.
- **Dependencies:** Undo stack UI actions (`Redo`) plus icon loader.
- **Integration role:** Paired behaviorally and visually with `editundo.png`.
- **Risks / study notes:** Ensure directional semantics are correct for locale/RTL expectations.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/win/editundo.png`
- **Purpose:** Undo command icon.
- **Key symbols/config:** `32x32`, RGBA PNG; Adobe ImageReady metadata.
- **Dependencies:** Undo framework action binding + PNG decoding.
- **Integration role:** Companion to redo in editor command history UX.
- **Risks / study notes:** Verify undo/redo icon pair is distinguishable at small rendered sizes.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/win/exportpdf.png`
- **Purpose:** Export-to-PDF action icon.
- **Key symbols/config:** `32x32`, RGBA PNG.
- **Dependencies:** Export action availability + icon lookup.
- **Integration role:** Signals document output workflow beyond normal save/print.
- **Risks / study notes:** If export feature is disabled on platform, guard against dead icon/action exposure.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/win/filenew.png`
- **Purpose:** New file/document icon.
- **Key symbols/config:** `24x24`, RGBA PNG; Adobe ImageReady metadata.
- **Dependencies:** File action toolbar/menu mapping.
- **Integration role:** Part of file lifecycle icon set (`new/open/save/print`).
- **Risks / study notes:** Confirm consistent visual language with other file icons from potentially different source packs.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/win/fileopen.png`
- **Purpose:** Open file action icon.
- **Key symbols/config:** `24x24`, RGBA PNG.
- **Dependencies:** Open dialog action plus icon loader.
- **Integration role:** Core file navigation affordance in example editor.
- **Risks / study notes:** Detailed icon may lose legibility when downsampled for compact toolbars.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/win/fileprint.png`
- **Purpose:** Print action icon.
- **Key symbols/config:** `24x24`, RGBA PNG.
- **Dependencies:** Print support modules (where enabled) and QAction icon assignment.
- **Integration role:** Document output command in toolbar/menu.
- **Risks / study notes:** If print backend is unavailable, keep action state synchronized to avoid misleading enabled icon.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/win/filesave.png`
- **Purpose:** Save action icon.
- **Key symbols/config:** `24x24`, RGBA PNG.
- **Dependencies:** Save action lifecycle + icon loader.
- **Integration role:** Primary persistence action in editor command set.
- **Risks / study notes:** Floppy-disk metaphor is legacy; acceptable for demo, but check modern UX expectations if reused.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/win/format-indent-less.png`
- **Purpose:** Decrease indent formatting icon.
- **Key symbols/config:** `32x32`, RGBA PNG; includes `bKGD`, `pHYs`, `tIME` chunks.
- **Dependencies:** Paragraph formatting QAction mapping.
- **Integration role:** One half of indent control pair with `format-indent-more.png`.
- **Risks / study notes:** Verify icon direction corresponds to text flow direction (LTR vs RTL).

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/win/format-indent-more.png`
- **Purpose:** Increase indent formatting icon.
- **Key symbols/config:** `32x32`, indexed PNG (`color type 3`) with explicit `PLTE` and `tRNS`; palette suggests colored arrow + text lines.
- **Dependencies:** Same formatting action infrastructure.
- **Integration role:** Complementary control to indent-less.
- **Risks / study notes:** Indexed palette transparency can show halos on non-default backgrounds; test on multiple themes.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/win/textbold.png`
- **Purpose:** Bold toggle icon.
- **Key symbols/config:** `24x24`, RGBA PNG.
- **Dependencies:** Rich-text character format actions (`QTextCharFormat`-style toggles).
- **Integration role:** Core inline style control.
- **Risks / study notes:** Confirm active/inactive state feedback is not solely icon-based (accessibility).

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/win/textcenter.png`
- **Purpose:** Center alignment icon.
- **Key symbols/config:** `24x24`, RGBA PNG.
- **Dependencies:** Paragraph alignment action group.
- **Integration role:** One item in left/center/right/justify alignment quartet.
- **Risks / study notes:** Ensure mutual exclusivity in action group to prevent ambiguous UI states.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/win/textitalic.png`
- **Purpose:** Italic toggle icon.
- **Key symbols/config:** `24x24`, RGBA PNG.
- **Dependencies:** Character formatting action handling.
- **Integration role:** Companion to bold/underline controls.
- **Risks / study notes:** Stylized glyph should remain legible on low-contrast themes.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/win/textjustify.png`
- **Purpose:** Justify alignment icon.
- **Key symbols/config:** `24x24`, RGBA PNG.
- **Dependencies:** Alignment action mapping.
- **Integration role:** Completes paragraph alignment set.
- **Risks / study notes:** Justify behavior can vary by script/language; icon meaning stays stable but output should be validated.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/win/textleft.png`
- **Purpose:** Left-align icon.
- **Key symbols/config:** `24x24`, RGBA PNG.
- **Dependencies:** Alignment action group.
- **Integration role:** Default alignment control in LTR editing contexts.
- **Risks / study notes:** In RTL contexts, semantic “start align” may be preferable to fixed “left” meaning.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/win/textright.png`
- **Purpose:** Right-align icon.
- **Key symbols/config:** `24x24`, RGBA PNG.
- **Dependencies:** Alignment action group wiring.
- **Integration role:** Counterpart to left/center/justify.
- **Risks / study notes:** Same locale-direction caveat as `textleft.png`; confirm behavior labels/tooltips are clear.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/win/textunder.png`
- **Purpose:** Underline toggle icon.
- **Key symbols/config:** `24x24`, RGBA PNG.
- **Dependencies:** Character formatting action state.
- **Integration role:** Standard text emphasis control.
- **Risks / study notes:** Underline icon can be confused with “underline color” if both are present; distinguish by color marker usage.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/win/textundercolor.png`
- **Purpose:** Underline color/icon variant (likely color-under-text tool).
- **Key symbols/config:** `24x24`, indexed PNG (`color type 3`), extensive embedded EXIF/XMP/ICC metadata from GIMP (`2.10.24`), plus profile chunks.
- **Dependencies:** Same icon loading path; larger metadata footprint than peers.
- **Integration role:** Color formatting affordance adjacent to basic underline.
- **Risks / study notes:** Metadata-heavy asset increases binary size/noise; consider stripping nonessential metadata for lean test assets.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/win/zoomin.png`
- **Purpose:** Zoom-in action icon.
- **Key symbols/config:** `24x24`, RGBA PNG.
- **Dependencies:** View scaling controls in editor UI.
- **Integration role:** Paired with zoom-out for document view control.
- **Risks / study notes:** Ensure zoom action availability tracks min/max zoom limits to avoid enabled-but-noop states.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/textedit/images/win/zoomout.png`
- **Purpose:** Zoom-out action icon.
- **Key symbols/config:** `24x24`, RGBA PNG.
- **Dependencies:** Same view scaling action pipeline as zoom-in.
- **Integration role:** Completes zoom control pair.
- **Risks / study notes:** Keep icon contrast high enough at disabled state; minus sign can disappear in low-contrast themes.

