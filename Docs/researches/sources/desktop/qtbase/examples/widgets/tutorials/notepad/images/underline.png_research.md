# Research: sources/desktop/qtbase/examples/widgets/tutorials/notepad/images/underline.png

Source group: `group-013704-9c9e436b4d90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/examples/widgets/tutorials/notepad/images/bold.png`
- **Purpose:** Toolbar/menu icon for **Bold** text action (inferred from filename).
- **Symbols/config:** PNG, IHDR `50x50`, 8-bit RGBA (`color type 6`), includes `tEXt Software=www.inkscape.org`.
- **Dependencies:** Used by Qt widget example assets (likely via resource file / icon loading path).
- **Integration role:** Visual affordance for toggling bold formatting in the tutorial notepad UI.
- **Risks:** Raster scaling blur on HiDPI; theme/style mismatch against platform-native icons.
- **Study notes:** Check where this filename is bound to `QAction` icon and whether a smaller logical size is requested.

### `sources/desktop/qtbase/examples/widgets/tutorials/notepad/images/copy.png`
- **Purpose:** **Copy** action icon.
- **Symbols/config:** PNG, likely `128x128` RGBA (IHDR shows large square), `sBIT`/`pHYs` chunks present.
- **Dependencies:** Qt resource/image loader.
- **Integration role:** Command icon for clipboard copy operation.
- **Risks:** Large bitmap may be downscaled repeatedly; inconsistent crispness at small toolbar sizes.
- **Study notes:** Verify actual render size and if Qt auto-generates pixmap variants.

### `sources/desktop/qtbase/examples/widgets/tutorials/notepad/images/create.png`
- **Purpose:** **Create/New content** icon (inferred from filename).
- **Symbols/config:** PNG `48x48`, RGBA.
- **Dependencies:** Icon path resolution in example app.
- **Integration role:** Likely alternate/new-document affordance.
- **Risks:** Potential overlap/confusion with `new.png` semantic.
- **Study notes:** Confirm whether both `create.png` and `new.png` are used or one is legacy.

### `sources/desktop/qtbase/examples/widgets/tutorials/notepad/images/cut.png`
- **Purpose:** **Cut** action icon.
- **Symbols/config:** PNG, likely `128x128`, RGBA.
- **Dependencies:** Clipboard/edit action wiring.
- **Integration role:** Standard text editing toolbar/menu icon.
- **Risks:** Heavy raster asset; visual inconsistency if mixed with smaller source icons.
- **Study notes:** Compare with `copy.png`/`paste.png` style consistency in final toolbar.

### `sources/desktop/qtbase/examples/widgets/tutorials/notepad/images/edit_redo.png`
- **Purpose:** **Redo** action icon.
- **Symbols/config:** PNG, likely `128x128`, RGBA; includes Inkscape metadata chunk.
- **Dependencies:** Undo stack action presentation.
- **Integration role:** Signals redo availability in edit controls.
- **Risks:** Directionality can conflict with RTL locales if not mirrored by app logic.
- **Study notes:** Check if Qt auto-mirrors icon in RTL or if separate asset is needed.

### `sources/desktop/qtbase/examples/widgets/tutorials/notepad/images/edit_undo.png`
- **Purpose:** **Undo** action icon.
- **Symbols/config:** PNG, likely `128x128`, RGBA.
- **Dependencies:** `QAction` for undo / document history.
- **Integration role:** Visual pairing with redo icon.
- **Risks:** Same RTL-direction concern; may appear ambiguous at very small sizes.
- **Study notes:** Validate consistent stroke/weight with redo asset after scaling.

### `sources/desktop/qtbase/examples/widgets/tutorials/notepad/images/exit.png`
- **Purpose:** **Exit/Quit** action icon.
- **Symbols/config:** PNG `48x48`, RGBA.
- **Dependencies:** File menu/toolbar quit action.
- **Integration role:** UI affordance for application termination.
- **Risks:** Quit iconography varies by platform conventions; could feel non-native.
- **Study notes:** Consider platform-conditional icon theme fallback.

### `sources/desktop/qtbase/examples/widgets/tutorials/notepad/images/font.png`
- **Purpose:** **Font** settings/action icon.
- **Symbols/config:** PNG, likely `128x128`, RGBA.
- **Dependencies:** Font dialog/action hookup.
- **Integration role:** Entry point to typography formatting in notepad example.
- **Risks:** Large raster source may downscale poorly for compact toolbars.
- **Study notes:** Verify icon remains recognizable at 16–24 px.

### `sources/desktop/qtbase/examples/widgets/tutorials/notepad/images/info.png`
- **Purpose:** **Info/About** icon.
- **Symbols/config:** PNG `48x48`, RGBA.
- **Dependencies:** About/help command.
- **Integration role:** Visual marker for informational dialogs.
- **Risks:** Could conflict with system info icon style if mixed with native menus.
- **Study notes:** Confirm usage path (`About`, `Help`, or status tooltip).

### `sources/desktop/qtbase/examples/widgets/tutorials/notepad/images/italic.png`
- **Purpose:** **Italic** text formatting icon.
- **Symbols/config:** PNG `50x50`, RGBA, includes Inkscape software metadata.
- **Dependencies:** Text formatting action.
- **Integration role:** Formatting toggle alongside bold/underline.
- **Risks:** Small stylistic differences across bold/italic/underline icon set may reduce cohesion.
- **Study notes:** Audit triad (`bold`,`italic`,`underline`) for visual unity.

### `sources/desktop/qtbase/examples/widgets/tutorials/notepad/images/new.png`
- **Purpose:** **New document** icon.
- **Symbols/config:** PNG, likely `128x128`, RGBA.
- **Dependencies:** New-file action.
- **Integration role:** Core file workflow icon in toolbar/menu.
- **Risks:** Possible duplication/confusion with `create.png`.
- **Study notes:** Trace which action uses which filename and remove dead asset if unused.

### `sources/desktop/qtbase/examples/widgets/tutorials/notepad/images/open.png`
- **Purpose:** **Open file** icon.
- **Symbols/config:** PNG, likely `128x128`, RGBA.
- **Dependencies:** File dialog/open action.
- **Integration role:** Standard file lifecycle icon.
- **Risks:** File/folder symbol may age versus platform icon themes.
- **Study notes:** Check fallback to `QIcon::fromTheme` for desktop-native look.

### `sources/desktop/qtbase/examples/widgets/tutorials/notepad/images/paste.png`
- **Purpose:** **Paste** action icon.
- **Symbols/config:** PNG, likely `128x128`, RGBA.
- **Dependencies:** Clipboard paste action.
- **Integration role:** Completes cut/copy/paste editing set.
- **Risks:** Dense raster details may blur at low DPI/toolbutton size.
- **Study notes:** Compare readability at target UI sizes.

### `sources/desktop/qtbase/examples/widgets/tutorials/notepad/images/pencil.png`
- **Purpose:** Pencil/edit metaphor icon (likely editing mode or compose action).
- **Symbols/config:** PNG, likely `128x128`, RGBA.
- **Dependencies:** Any action bound to “edit/create” semantics.
- **Integration role:** Supplemental edit-related iconography.
- **Risks:** Semantic overlap with `create.png`/`new.png`.
- **Study notes:** Identify exact binding; rename for clarity if used for a specific command.

### `sources/desktop/qtbase/examples/widgets/tutorials/notepad/images/print.png`
- **Purpose:** **Print** action icon.
- **Symbols/config:** PNG `48x48`, RGBA.
- **Dependencies:** Print dialog/action.
- **Integration role:** File output workflow icon.
- **Risks:** Printer icon metaphor can vary; legacy look possible.
- **Study notes:** Check if toolbar uses this or theme icon override.

### `sources/desktop/qtbase/examples/widgets/tutorials/notepad/images/save.png`
- **Purpose:** **Save** action icon.
- **Symbols/config:** PNG, likely `128x128`, RGBA.
- **Dependencies:** Save action logic and document dirty-state UI.
- **Integration role:** Primary persistence command icon.
- **Risks:** Floppy-disk metaphor may be outdated but still common.
- **Study notes:** Confirm separate visuals for enabled/disabled states handled by Qt.

### `sources/desktop/qtbase/examples/widgets/tutorials/notepad/images/save_as.png`
- **Purpose:** **Save As** action icon.
- **Symbols/config:** PNG, likely `128x128`, RGBA.
- **Dependencies:** Save-as dialog/action.
- **Integration role:** Secondary persistence command distinct from save.
- **Risks:** If too similar to `save.png`, users may miss distinction.
- **Study notes:** Validate visual differentiation and menu text clarity.

### `sources/desktop/qtbase/examples/widgets/tutorials/notepad/images/underline.png`
- **Purpose:** **Underline** text formatting icon.
- **Symbols/config:** PNG `50x50`, RGBA, includes Inkscape metadata.
- **Dependencies:** Text format action stack.
- **Integration role:** Formatting toggle with bold/italic.
- **Risks:** Thin underline details can disappear at small scale.
- **Study notes:** Verify pixel-hinting/legibility at common toolbar icon sizes (16/20/24 px).

