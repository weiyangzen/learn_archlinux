# Research: sources/desktop/qtbase/src/printsupport/dialogs/images/view-pages-overview-32.png

Source group: `group-014674-6e61859c05c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/go-first-24.png`
- **Purpose:** 24px fallback icon for “First page” navigation in print preview.
- **Important symbols/config:** Action name key is `"go-first"`; loaded from `:/qt-project.org/dialogs/qprintpreviewdialog/images/go-first-24.png`.
- **Dependencies/integration:** Registered in `src/printsupport/CMakeLists.txt` (`qprintdialog` resource set); attached in `qprintpreviewdialog.cpp` via `qt_setupActionIcon(firstPageAction, "go-first")`.
- **Risks/study notes:** Directional semantics matter (first-page glyph must stay distinct from previous-page glyph).

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/go-first-32.png`
- **Purpose:** 32px variant of “First page” icon for larger toolbar/icon contexts.
- **Important symbols/config:** Paired with `go-first-24.png` under same `"go-first"` icon key.
- **Dependencies/integration:** Same resource/action path as above; selected by `QIcon` size matching.
- **Risks/study notes:** Missing/incorrect 32px asset causes blurry upscale from 24px.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/go-last-24.png`
- **Purpose:** 24px fallback icon for “Last page” navigation.
- **Important symbols/config:** Key `"go-last"`; resource path in preview prefix.
- **Dependencies/integration:** Declared in `CMakeLists.txt`; wired by `qt_setupActionIcon(lastPageAction, "go-last")`.
- **Risks/study notes:** Must remain visually opposite of “first” in LTR/RTL expectations.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/go-last-32.png`
- **Purpose:** 32px “Last page” icon.
- **Important symbols/config:** `go-last-32.png` paired with `-24`.
- **Dependencies/integration:** Consumed by `QIcon` for higher-size render.
- **Risks/study notes:** Check parity with 24px design to avoid inconsistent affordance.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/go-next-24.png`
- **Purpose:** 24px fallback icon for “Next page”.
- **Important symbols/config:** Key `"go-next"`; preview resource prefix.
- **Dependencies/integration:** Added in CMake resource list; set on `nextPageAction`.
- **Risks/study notes:** Arrow direction is locale-sensitive UX hotspot.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/go-next-32.png`
- **Purpose:** 32px “Next page” icon.
- **Important symbols/config:** Name-size convention `-32.png`.
- **Dependencies/integration:** Same action key as 24px.
- **Risks/study notes:** If only one size is updated, toolbar can look inconsistent on HiDPI.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/go-previous-24.png`
- **Purpose:** 24px fallback icon for “Previous page”.
- **Important symbols/config:** Key `"go-previous"`.
- **Dependencies/integration:** Resource + `prevPageAction` binding in `qprintpreviewdialog.cpp`.
- **Risks/study notes:** Should be clearly distinguishable from “first page”.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/go-previous-32.png`
- **Purpose:** 32px “Previous page” icon.
- **Important symbols/config:** Companion of `go-previous-24.png`.
- **Dependencies/integration:** Loaded through `qt_setupActionIcon`.
- **Risks/study notes:** Validate crispness and alignment at 32px.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/layout-landscape-24.png`
- **Purpose:** 24px icon for switching preview orientation to landscape.
- **Important symbols/config:** Key `"layout-landscape"`; action is checkable.
- **Dependencies/integration:** Connected to `preview->setLandscapeOrientation()` after icon setup.
- **Risks/study notes:** Must communicate orientation state quickly in compact toolbar.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/layout-landscape-32.png`
- **Purpose:** 32px landscape orientation icon.
- **Important symbols/config:** Size variant for same key/action.
- **Dependencies/integration:** Same resource prefix and action plumbing.
- **Risks/study notes:** Keep visual language consistent with portrait counterpart.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/layout-portrait-24.png`
- **Purpose:** 24px icon for portrait orientation action.
- **Important symbols/config:** Key `"layout-portrait"`.
- **Dependencies/integration:** Used by `portraitAction`; connected to `setPortraitOrientation()`.
- **Risks/study notes:** Should be unambiguous against landscape icon at small size.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/layout-portrait-32.png`
- **Purpose:** 32px portrait icon variant.
- **Important symbols/config:** Paired with `-24`.
- **Dependencies/integration:** Resolved by `QIcon` size.
- **Risks/study notes:** If style theme icon is absent, this asset is user-visible fallback.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/page-setup-24.png`
- **Purpose:** 24px icon for “Page setup” action in preview toolbar.
- **Important symbols/config:** Key `"page-setup"`.
- **Dependencies/integration:** Bound via `qt_setupActionIcon(pageSetupAction, "page-setup")`.
- **Risks/study notes:** Action may be disabled for invalid/non-native printer; icon still defines affordance.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/page-setup-32.png`
- **Purpose:** 32px page-setup icon.
- **Important symbols/config:** Same key; larger raster.
- **Dependencies/integration:** Included in preview resource bundle (`qprintdialog`).
- **Risks/study notes:** Keep recognizability at large and small scales.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/printer-24.png`
- **Purpose:** 24px icon for “Print” action in preview toolbar.
- **Important symbols/config:** Key `"printer"`.
- **Dependencies/integration:** Set by `qt_setupActionIcon(printAction, "printer")`.
- **Risks/study notes:** Printer metaphor should remain clear across platform icon themes.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/printer-32.png`
- **Purpose:** 32px print icon.
- **Important symbols/config:** `printer-32.png` fallback.
- **Dependencies/integration:** Added in same preview resource list.
- **Risks/study notes:** Theme/fallback mismatch can make print and page-setup styles diverge.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/status-color.png`
- **Purpose:** Color-print status icon used in Unix print dialog options panel.
- **Important symbols/config:** Direct path `:/qt-project.org/dialogs/qprintdialog/images/status-color.png`.
- **Dependencies/integration:** Packaged in separate `qprintdialog1` resource prefix; set on `options.color` with icon size `32x32` in `qprintdialog_unix.cpp`.
- **Risks/study notes:** Unix-specific integration in this codepath; check parity on non-Unix dialogs separately.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/status-gray-scale.png`
- **Purpose:** Grayscale-print status icon in Unix print dialog.
- **Important symbols/config:** Direct path `:/qt-project.org/dialogs/qprintdialog/images/status-gray-scale.png`.
- **Dependencies/integration:** Same `qprintdialog1` resource; applied to `options.grayscale` (`32x32`).
- **Risks/study notes:** Must remain semantically opposite to color icon for quick option scanning.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/view-pages-facing-24.png`
- **Purpose:** 24px icon for “facing pages” preview mode.
- **Important symbols/config:** Key `"view-pages-facing"`; mode actions are checkable.
- **Dependencies/integration:** Set on `facingModeAction` in preview dialog setup.
- **Risks/study notes:** Should distinguish clearly from single/overview icons.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/view-pages-facing-32.png`
- **Purpose:** 32px facing-pages icon variant.
- **Important symbols/config:** Name/size pair with 24px.
- **Dependencies/integration:** Same key under preview resource prefix.
- **Risks/study notes:** Visual ambiguity with overview mode is a regression risk.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/view-pages-overview-24.png`
- **Purpose:** 24px icon for “overview of all pages” mode.
- **Important symbols/config:** Key `"view-pages-overview"`.
- **Dependencies/integration:** Bound to `overviewModeAction`.
- **Risks/study notes:** Small raster must still communicate multi-page grid concept.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/view-pages-overview-32.png`
- **Purpose:** 32px overview-mode icon.
- **Important symbols/config:** Companion to `-24`.
- **Dependencies/integration:** Used by `QIcon` size resolution.
- **Risks/study notes:** Inconsistent pair design can confuse state toggles.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/view-pages-single-24.png`
- **Purpose:** 24px icon for single-page preview mode.
- **Important symbols/config:** Key `"view-pages-single"`.
- **Dependencies/integration:** Set on `singleModeAction`.
- **Risks/study notes:** Needs strong contrast with facing/overview icons.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/view-pages-single-32.png`
- **Purpose:** 32px single-page mode icon.
- **Important symbols/config:** Pair for same icon key.
- **Dependencies/integration:** Loaded through action icon setup helper.
- **Risks/study notes:** Verify all three mode icons form a coherent family.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/zoom-fit-page-24.png`
- **Purpose:** 24px icon for “Fit page” zoom mode.
- **Important symbols/config:** Key `"zoom-fit-page"`; fit actions are checkable/exclusive when fitting.
- **Dependencies/integration:** Set on `fitPageAction`.
- **Risks/study notes:** Must not be confused with “fit width”.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/zoom-fit-page-32.png`
- **Purpose:** 32px fit-page icon.
- **Important symbols/config:** Size variant for same key.
- **Dependencies/integration:** Packaged in `qprintdialog` resource bundle.
- **Risks/study notes:** HiDPI clarity directly affects toolbar usability.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/zoom-fit-width-24.png`
- **Purpose:** 24px icon for “Fit width” zoom mode.
- **Important symbols/config:** Key `"zoom-fit-width"`.
- **Dependencies/integration:** Set on `fitWidthAction` in preview toolbar.
- **Risks/study notes:** Misread between fit-width/fit-page causes unexpected zoom behavior.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/zoom-fit-width-32.png`
- **Purpose:** 32px fit-width icon.
- **Important symbols/config:** Pair with 24px.
- **Dependencies/integration:** Same action key/path.
- **Risks/study notes:** Keep geometry cues strong at both sizes.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/zoom-in-24.png`
- **Purpose:** 24px icon for zoom-in action.
- **Important symbols/config:** Key `"zoom-in"`; toolbar buttons are set to auto-repeat.
- **Dependencies/integration:** Used by `zoomInAction`; button click connected to `_q_zoomIn()`.
- **Risks/study notes:** Symbol legibility at 24px is important due repeat-click workflow.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/zoom-in-32.png`
- **Purpose:** 32px zoom-in icon variant.
- **Important symbols/config:** Companion `-32` fallback asset.
- **Dependencies/integration:** Resolved by `QIcon` for larger contexts.
- **Risks/study notes:** Larger asset should match 24px metaphor exactly.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/zoom-out-24.png`
- **Purpose:** 24px icon for zoom-out action.
- **Important symbols/config:** Key `"zoom-out"`; same auto-repeat button behavior as zoom-in.
- **Dependencies/integration:** Used by `zoomOutAction`, connected to `_q_zoomOut()`.
- **Risks/study notes:** Must be visually paired with zoom-in for quick recognition.

## FILE: `sources/desktop/qtbase/src/printsupport/dialogs/images/zoom-out-32.png`
- **Purpose:** 32px zoom-out icon variant.
- **Important symbols/config:** Pair for `"zoom-out"` key.
- **Dependencies/integration:** Included in preview resource list and loaded by helper.
- **Risks/study notes:** If absent/corrupt, scaling fallback may blur and hurt UX.

### Cross-file study notes (applies to this group)
- Preview icons (`go-*`, `layout-*`, `page-setup`, `printer`, `view-pages-*`, `zoom-*`) are all packed into resource name `qprintdialog` with prefix `:/qt-project.org/dialogs/qprintpreviewdialog`.
- `status-color.png` and `status-gray-scale.png` are separate (`qprintdialog1`) under `:/qt-project.org/dialogs/qprintdialog`.
- `qt_setupActionIcon()` first tries `QIcon::fromTheme(name)` then adds these PNGs as fallback; name stability is critical for both theme and resource lookup.

