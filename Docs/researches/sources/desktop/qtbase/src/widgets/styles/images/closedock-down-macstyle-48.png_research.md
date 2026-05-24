# Research: sources/desktop/qtbase/src/widgets/styles/images/closedock-down-macstyle-48.png

Source group: `group-014853-e647136d5ec2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/widgets/styles/images/arrow-down-128.png`
- **Purpose:** Large raster down-arrow icon for widget/style rendering.
- **Key symbols/config:** PNG asset; filename indicates `128px` variant; Inkscape export metadata present.
- **Dependencies / integration:** Loaded by Qt style/image lookup for high-DPI or large UI contexts.
- **Risks / study notes:** Binary-only in this view; visual edits should be done from vector source (`arrow-down.svg`) then re-rasterized.

### `sources/desktop/qtbase/src/widgets/styles/images/arrow-down-16.png`
- **Purpose:** Small down-arrow raster for compact controls.
- **Key symbols/config:** PNG `16px` variant; Inkscape metadata.
- **Dependencies / integration:** Used where pixel-snapped tiny glyphs are preferred.
- **Risks / study notes:** Risk of blur if scaled; keep 1:1 usage.

### `sources/desktop/qtbase/src/widgets/styles/images/arrow-down-32.png`
- **Purpose:** Medium down-arrow raster asset.
- **Key symbols/config:** PNG `32px` variant; Inkscape export marker.
- **Dependencies / integration:** Style engines can choose this by target icon size.
- **Risks / study notes:** Ensure consistency with 16/128 and SVG master.

### `sources/desktop/qtbase/src/widgets/styles/images/arrow-down.svg`
- **Purpose:** Vector master down-arrow icon.
- **Key symbols/config:** Two filled paths (`#0D0D0D`), `24x24` viewBox, even/odd fill rules.
- **Dependencies / integration:** Source-of-truth for raster derivatives and scalable rendering.
- **Risks / study notes:** Duplicate layered path structure may be intentional anti-alias tuning; preserve unless tested.

### `sources/desktop/qtbase/src/widgets/styles/images/arrow-left-128.png`
- **Purpose:** Large left-arrow raster icon.
- **Key symbols/config:** PNG `128px`; Inkscape metadata.
- **Dependencies / integration:** Navigation/back controls in larger UI scale.
- **Risks / study notes:** Regenerate from SVG for style parity.

### `sources/desktop/qtbase/src/widgets/styles/images/arrow-left-16.png`
- **Purpose:** Tiny left-arrow icon.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Used in compact list/tree/spinbox-like controls.
- **Risks / study notes:** Pixel-level alignment critical.

### `sources/desktop/qtbase/src/widgets/styles/images/arrow-left-32.png`
- **Purpose:** Medium left-arrow raster.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Selected by icon loader for medium-size requests.
- **Risks / study notes:** Keep directional geometry matching SVG.

### `sources/desktop/qtbase/src/widgets/styles/images/arrow-left.svg`
- **Purpose:** Vector master for left-arrow.
- **Key symbols/config:** Two black (`#0D0D0D`) paths, `24x24`.
- **Dependencies / integration:** Basis for scalable and derived raster usage.
- **Risks / study notes:** Path duplication likely for edge shaping; avoid simplification without visual regression check.

### `sources/desktop/qtbase/src/widgets/styles/images/arrow-right-128.png`
- **Purpose:** Large right-arrow raster icon.
- **Key symbols/config:** PNG `128px`.
- **Dependencies / integration:** Forward/navigation controls.
- **Risks / study notes:** Maintain mirror symmetry with left-arrow family.

### `sources/desktop/qtbase/src/widgets/styles/images/arrow-right-16.png`
- **Purpose:** Small right-arrow raster.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Compact control arrows.
- **Risks / study notes:** Avoid non-integer scaling in runtime.

### `sources/desktop/qtbase/src/widgets/styles/images/arrow-right-32.png`
- **Purpose:** Medium right-arrow raster.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Style icon selection by size.
- **Risks / study notes:** Validate visual weight against left/down/up variants.

### `sources/desktop/qtbase/src/widgets/styles/images/arrow-right.svg`
- **Purpose:** Vector master for right-arrow.
- **Key symbols/config:** Two black filled paths, `24x24`.
- **Dependencies / integration:** Scalable icon and raster-source role.
- **Risks / study notes:** Preserve fill rules and joins for crispness.

### `sources/desktop/qtbase/src/widgets/styles/images/arrow-up-128.png`
- **Purpose:** Large up-arrow raster icon.
- **Key symbols/config:** PNG `128px`.
- **Dependencies / integration:** Expand/collapse/up-direction affordances.
- **Risks / study notes:** Keep family consistency with down-arrow.

### `sources/desktop/qtbase/src/widgets/styles/images/arrow-up-16.png`
- **Purpose:** Small up-arrow raster.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Tiny UI controls.
- **Risks / study notes:** Aliasing is the main quality risk.

### `sources/desktop/qtbase/src/widgets/styles/images/arrow-up-32.png`
- **Purpose:** Medium up-arrow raster.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Icon-size fallback tier.
- **Risks / study notes:** Verify against SVG after any change.

### `sources/desktop/qtbase/src/widgets/styles/images/arrow-up.svg`
- **Purpose:** Vector master up-arrow.
- **Key symbols/config:** Two `#0D0D0D` paths, `24x24`.
- **Dependencies / integration:** Primary editable source for arrow-up family.
- **Risks / study notes:** Keep coordinate symmetry with down-arrow version.

### `sources/desktop/qtbase/src/widgets/styles/images/cdr-128.png`
- **Purpose:** Large CDR/media-type style icon (binary art asset).
- **Key symbols/config:** PNG `128px`; includes substantial embedded image data.
- **Dependencies / integration:** File-type/icon theming in widgets.
- **Risks / study notes:** No textual structure visible; inspect visually before edits.

### `sources/desktop/qtbase/src/widgets/styles/images/cdr-16.png`
- **Purpose:** Small CDR icon.
- **Key symbols/config:** PNG `16px`; includes `sBIT` and Inkscape metadata.
- **Dependencies / integration:** File dialogs / item views at small icon size.
- **Risks / study notes:** Tiny-size readability is primary concern.

### `sources/desktop/qtbase/src/widgets/styles/images/cdr-32.png`
- **Purpose:** Medium CDR icon.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Standard icon size in many Qt views.
- **Risks / study notes:** Keep silhouette matching 16/128.

### `sources/desktop/qtbase/src/widgets/styles/images/check_list_controller.svg`
- **Purpose:** Vector icon for checklist/list-controller visual.
- **Key symbols/config:** `16x16`; style classes `.st0` gray, `.st1` yellow (`#FACE20`), `.st2` none; layered rectangles.
- **Dependencies / integration:** Used in style-controlled list/check UI contexts.
- **Risks / study notes:** Flat geometric composition; color tokens are hardcoded.

### `sources/desktop/qtbase/src/widgets/styles/images/cleartext-128.png`
- **Purpose:** Large “clear text”/close-in-field raster icon.
- **Key symbols/config:** PNG `128px`; includes ICC profile.
- **Dependencies / integration:** Text-entry clear-action visuals at large scale/high DPI.
- **Risks / study notes:** ICC profile differences can affect color consistency.

### `sources/desktop/qtbase/src/widgets/styles/images/cleartext-16.png`
- **Purpose:** Small clear-text icon.
- **Key symbols/config:** PNG `16px`; ICC profile embedded.
- **Dependencies / integration:** Line edit clear button at compact size.
- **Risks / study notes:** Ensure hit target logic does not rely on icon pixel margins.

### `sources/desktop/qtbase/src/widgets/styles/images/cleartext-32.png`
- **Purpose:** Medium clear-text icon.
- **Key symbols/config:** PNG `32px`; ICC profile.
- **Dependencies / integration:** Alternate size for scaled UI.
- **Risks / study notes:** Keep shape and contrast aligned with SVG.

### `sources/desktop/qtbase/src/widgets/styles/images/cleartext.svg`
- **Purpose:** Vector master for clear-text (circle + “X”).
- **Key symbols/config:** `16x16`; dark gray circle + two white rotated rects; rich Inkscape metadata.
- **Dependencies / integration:** Source for scalable rendering and raster exports.
- **Risks / study notes:** Contains editor-specific metadata/noise; functionally harmless but large.

### `sources/desktop/qtbase/src/widgets/styles/images/closedock-10.png`
- **Purpose:** Tiny “close dock” icon raster.
- **Key symbols/config:** PNG `10px`, indexed palette.
- **Dependencies / integration:** Dock widget title controls at very small scale.
- **Risks / study notes:** Palette assets can show banding if recolored improperly.

### `sources/desktop/qtbase/src/widgets/styles/images/closedock-16.png`
- **Purpose:** Small close-dock icon.
- **Key symbols/config:** PNG `16px`, indexed.
- **Dependencies / integration:** Common control size for dock close button.
- **Risks / study notes:** Maintain parity with SVG and macstyle variants.

### `sources/desktop/qtbase/src/widgets/styles/images/closedock-20.png`
- **Purpose:** `20px` close-dock raster.
- **Key symbols/config:** Indexed PNG.
- **Dependencies / integration:** Intermediate DPI/scale target.
- **Risks / study notes:** Multiple size tiers increase drift risk.

### `sources/desktop/qtbase/src/widgets/styles/images/closedock-32.png`
- **Purpose:** Medium close-dock icon.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Larger dock titlebars/themes.
- **Risks / study notes:** Preserve contrast with titlebar backgrounds.

### `sources/desktop/qtbase/src/widgets/styles/images/closedock-48.png`
- **Purpose:** Large close-dock icon.
- **Key symbols/config:** PNG `48px`.
- **Dependencies / integration:** High-density scaling support.
- **Risks / study notes:** Verify anti-aliasing quality at this size.

### `sources/desktop/qtbase/src/widgets/styles/images/closedock-64.png`
- **Purpose:** XL close-dock icon.
- **Key symbols/config:** PNG `64px`.
- **Dependencies / integration:** Very large scale fallback.
- **Risks / study notes:** Keep geometric center consistent with lower sizes.

### `sources/desktop/qtbase/src/widgets/styles/images/closedock-down-macstyle-10.png`
- **Purpose:** Tiny mac-style “close dock down/pressed” state icon.
- **Key symbols/config:** PNG `10px`, RGBA.
- **Dependencies / integration:** Mac-style dock button pressed/alternate state.
- **Risks / study notes:** State-specific assets can desync from normal state visuals.

### `sources/desktop/qtbase/src/widgets/styles/images/closedock-down-macstyle-16.png`
- **Purpose:** Small pressed-state mac-style close-dock icon.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** UI state transition asset.
- **Risks / study notes:** Must match hover/normal state luminance behavior.

### `sources/desktop/qtbase/src/widgets/styles/images/closedock-down-macstyle-20.png`
- **Purpose:** `20px` pressed mac-style close-dock icon.
- **Key symbols/config:** PNG `20px`.
- **Dependencies / integration:** Scale-tier for macstyle titlebar controls.
- **Risks / study notes:** Consistent ring and glyph thickness across sizes.

### `sources/desktop/qtbase/src/widgets/styles/images/closedock-down-macstyle-32.png`
- **Purpose:** Medium pressed mac-style close-dock icon.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Chosen by icon loader at medium scale.
- **Risks / study notes:** Watch for soft edges from non-native scaling.

### `sources/desktop/qtbase/src/widgets/styles/images/closedock-down-macstyle-48.png`
- **Purpose:** Large pressed mac-style close-dock icon.
- **Key symbols/config:** PNG `48px`.
- **Dependencies / integration:** Retina/high-DPI support.
- **Risks / study notes:** Ensure pressed-state delta remains subtle but visible.

### `sources/desktop/qtbase/src/widgets/styles/images/closedock-down-macstyle-64.png`
- **Purpose:** XL pressed mac-style close-dock icon.
- **Key symbols/config:** PNG `64px`.
- **Dependencies / integration:** Largest pre-rendered tier.
- **Risks / study notes:** Validate visual center and margin with button frame.

### `sources/desktop/qtbase/src/widgets/styles/images/closedock-down-macstyle.svg`
- **Purpose:** Vector source for mac-style close-dock pressed variant.
- **Key symbols/config:** Circular ring with internal “X”; no explicit fill class on path.
- **Dependencies / integration:** Master source for raster series above.
- **Risks / study notes:** Keep in sync with non-pressed `closedock-macstyle.svg`.

### `sources/desktop/qtbase/src/widgets/styles/images/closedock-macstyle-10.png`
- **Purpose:** Tiny mac-style close-dock normal-state icon.
- **Key symbols/config:** PNG `10px`.
- **Dependencies / integration:** Dock title button normal rendering.
- **Risks / study notes:** Coupled with `*-down-*` assets for interaction states.

### `sources/desktop/qtbase/src/widgets/styles/images/closedock-macstyle-16.png`
- **Purpose:** Small mac-style close-dock icon.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Common titlebar control size.
- **Risks / study notes:** Palette/alpha edges should match pressed counterpart.

### `sources/desktop/qtbase/src/widgets/styles/images/closedock-macstyle-20.png`
- **Purpose:** `20px` mac-style close-dock icon.
- **Key symbols/config:** PNG RGBA.
- **Dependencies / integration:** Intermediate scale tier.
- **Risks / study notes:** Consistency across normal/pressed/hot states.

### `sources/desktop/qtbase/src/widgets/styles/images/closedock-macstyle-32.png`
- **Purpose:** Medium mac-style close-dock icon.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Used on larger titlebars.
- **Risks / study notes:** Verify ring thickness remains proportional.

### `sources/desktop/qtbase/src/widgets/styles/images/closedock-macstyle-48.png`
- **Purpose:** Large mac-style close-dock icon.
- **Key symbols/config:** PNG `48px`.
- **Dependencies / integration:** High-DPI icon selection.
- **Risks / study notes:** Anti-alias quality check recommended.

### `sources/desktop/qtbase/src/widgets/styles/images/closedock-macstyle-64.png`
- **Purpose:** XL mac-style close-dock icon.
- **Key symbols/config:** PNG `64px`.
- **Dependencies / integration:** Largest size tier for scaling.
- **Risks / study notes:** Keep pixel snapping for central glyph.

### `sources/desktop/qtbase/src/widgets/styles/images/closedock-macstyle.svg`
- **Purpose:** Vector master for mac-style close-dock icon.
- **Key symbols/config:** Gray fill class `.st0` (`#5E5E5E`), circular shape plus “X”.
- **Dependencies / integration:** Source for macstyle raster variants.
- **Risks / study notes:** Hardcoded color may limit themeability.

### `sources/desktop/qtbase/src/widgets/styles/images/closedock.svg`
- **Purpose:** Base close-dock vector icon (non-macstyle).
- **Key symbols/config:** `8x8`, two rotated rectangles form “X”, dark fill `#353637`.
- **Dependencies / integration:** Generic dock close control rendering.
- **Risks / study notes:** Very small canvas; coordinate changes can quickly break crispness.

### `sources/desktop/qtbase/src/widgets/styles/images/computer-16.png`
- **Purpose:** Small computer/device icon.
- **Key symbols/config:** PNG `16px`; Adobe ImageReady metadata.
- **Dependencies / integration:** File/device browser UI.
- **Risks / study notes:** Legacy raster pipeline differs from Inkscape-generated icons.

### `sources/desktop/qtbase/src/widgets/styles/images/computer-32.png`
- **Purpose:** Medium computer/device icon.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Medium-size item views/toolbars.
- **Risks / study notes:** Should remain visually aligned with `desktop-*`/`harddrive-*` family.

### `sources/desktop/qtbase/src/widgets/styles/images/critical-128.png`
- **Purpose:** Large critical/error status icon (red circle with cross).
- **Key symbols/config:** PNG `128px`; ICC profile present.
- **Dependencies / integration:** Message boxes, status indicators.
- **Risks / study notes:** Color-profile handling affects red tone; verify in target platform.

### `sources/desktop/qtbase/src/widgets/styles/images/critical-16.png`
- **Purpose:** Small critical/error icon.
- **Key symbols/config:** PNG `16px`; ICC profile.
- **Dependencies / integration:** Compact alerts, table/list severity markers.
- **Risks / study notes:** Tiny cross legibility is key.

### `sources/desktop/qtbase/src/widgets/styles/images/critical-32.png`
- **Purpose:** Medium critical/error icon.
- **Key symbols/config:** PNG `32px`; ICC profile.
- **Dependencies / integration:** Standard alert icon size.
- **Risks / study notes:** Keep consistent with `critical.svg`.

### `sources/desktop/qtbase/src/widgets/styles/images/critical.svg`
- **Purpose:** Vector master for critical/error icon.
- **Key symbols/config:** `32x32`, red fill `#E41E25`, circular shape + “X”.
- **Dependencies / integration:** Source for scaling/raster export.
- **Risks / study notes:** Hardcoded red may conflict with theme palettes.

### `sources/desktop/qtbase/src/widgets/styles/images/desktop-16.png`
- **Purpose:** Small desktop/device icon.
- **Key symbols/config:** PNG `16px`, Adobe ImageReady metadata.
- **Dependencies / integration:** Device/location views in file dialogs.
- **Risks / study notes:** Legacy source likely not vector-backed here.

### `sources/desktop/qtbase/src/widgets/styles/images/desktop-32.png`
- **Purpose:** Medium desktop/device icon.
- **Key symbols/config:** PNG with indexed palette.
- **Dependencies / integration:** Medium icon mode in item views.
- **Risks / study notes:** Palette constraints can hinder modern recoloring.

### `sources/desktop/qtbase/src/widgets/styles/images/dirclosed-128.png`
- **Purpose:** Large closed-folder icon.
- **Key symbols/config:** PNG `128px`.
- **Dependencies / integration:** Tree/file browser for folder-unexpanded state.
- **Risks / study notes:** Must pair with `diropen-*` for state clarity.

### `sources/desktop/qtbase/src/widgets/styles/images/dirclosed-16.png`
- **Purpose:** Small closed-folder icon.
- **Key symbols/config:** PNG `16px`, indexed.
- **Dependencies / integration:** Dense list/tree views.
- **Risks / study notes:** Shape simplification at tiny size may reduce distinction.

### `sources/desktop/qtbase/src/widgets/styles/images/dirclosed-32.png`
- **Purpose:** Medium closed-folder icon.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Standard folder icon tier.
- **Risks / study notes:** Keep color/style coherent with `diropen` and `dirlink`.

### `sources/desktop/qtbase/src/widgets/styles/images/dirlink-128.png`
- **Purpose:** Large linked-folder icon.
- **Key symbols/config:** PNG `128px`.
- **Dependencies / integration:** Indicates directory symbolic links/shortcuts.
- **Risks / study notes:** Link overlay must remain visible over base folder.

### `sources/desktop/qtbase/src/widgets/styles/images/dirlink-16.png`
- **Purpose:** Small linked-folder icon.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Small icon mode for link directories.
- **Risks / study notes:** Overlay visibility can degrade at this size.

### `sources/desktop/qtbase/src/widgets/styles/images/dirlink-32.png`
- **Purpose:** Medium linked-folder icon.
- **Key symbols/config:** PNG `32px`; Inkscape metadata.
- **Dependencies / integration:** Medium item/icon views.
- **Risks / study notes:** Ensure linked-state not confused with normal folder.

### `sources/desktop/qtbase/src/widgets/styles/images/diropen-128.png`
- **Purpose:** Large open-folder icon.
- **Key symbols/config:** PNG `128px`.
- **Dependencies / integration:** Expanded/open folder state.
- **Risks / study notes:** Must visually complement `dirclosed-*`.

### `sources/desktop/qtbase/src/widgets/styles/images/diropen-16.png`
- **Purpose:** Small open-folder icon.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Tree/list expanded-state indicator icon.
- **Risks / study notes:** At `16px`, open-vs-closed distinction can be subtle.

### `sources/desktop/qtbase/src/widgets/styles/images/diropen-32.png`
- **Purpose:** Medium open-folder icon.
- **Key symbols/config:** PNG `32px`; Inkscape metadata.
- **Dependencies / integration:** Item view icon tier.
- **Risks / study notes:** Keep with same perspective as closed-folder variant.

### `sources/desktop/qtbase/src/widgets/styles/images/dockdock-down-macstyle-10.png`
- **Purpose:** Tiny mac-style “dock” button, pressed/down state.
- **Key symbols/config:** PNG `10px`.
- **Dependencies / integration:** Dock widget title control state asset.
- **Risks / study notes:** Very state-sensitive; requires matching normal icon.

### `sources/desktop/qtbase/src/widgets/styles/images/dockdock-down-macstyle-16.png`
- **Purpose:** Small pressed-state dockdock icon.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Interaction feedback in macstyle dock controls.
- **Risks / study notes:** Ensure contrast between normal and down state.

### `sources/desktop/qtbase/src/widgets/styles/images/dockdock-down-macstyle-20.png`
- **Purpose:** `20px` pressed dockdock icon.
- **Key symbols/config:** PNG RGBA.
- **Dependencies / integration:** Scale tier for title controls.
- **Risks / study notes:** Maintain internal glyph geometry consistency.

### `sources/desktop/qtbase/src/widgets/styles/images/dockdock-down-macstyle-32.png`
- **Purpose:** Medium pressed dockdock icon.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Medium-size control rendering.
- **Risks / study notes:** Watch for softened edges after resizing.

### `sources/desktop/qtbase/src/widgets/styles/images/dockdock-down-macstyle-48.png`
- **Purpose:** Large pressed dockdock icon.
- **Key symbols/config:** PNG `48px`.
- **Dependencies / integration:** High-DPI titlebar controls.
- **Risks / study notes:** Validate visual weight against close/min/max icons.

### `sources/desktop/qtbase/src/widgets/styles/images/dockdock-down-macstyle-64.png`
- **Purpose:** XL pressed dockdock icon.
- **Key symbols/config:** PNG `64px`.
- **Dependencies / integration:** Largest pre-rendered state asset.
- **Risks / study notes:** Ensure center alignment in button frame.

### `sources/desktop/qtbase/src/widgets/styles/images/dockdock-down-macstyle.svg`
- **Purpose:** Vector source for pressed mac-style dockdock icon.
- **Key symbols/config:** `16x16`; circular border + inner rectangular “dock” motif.
- **Dependencies / integration:** Master for down-state raster exports.
- **Risks / study notes:** Keep synchronized with normal `dockdock-macstyle.svg`.

### `sources/desktop/qtbase/src/widgets/styles/images/dockdock-macstyle-10.png`
- **Purpose:** Tiny mac-style dockdock normal icon.
- **Key symbols/config:** PNG `10px`.
- **Dependencies / integration:** Dock title control in normal state.
- **Risks / study notes:** Paired-state drift with down variant is common risk.

### `sources/desktop/qtbase/src/widgets/styles/images/dockdock-macstyle-16.png`
- **Purpose:** Small normal dockdock icon.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Standard titlebar button size.
- **Risks / study notes:** Keep icon rhythm consistent with sibling controls.

### `sources/desktop/qtbase/src/widgets/styles/images/dockdock-macstyle-20.png`
- **Purpose:** `20px` normal dockdock icon.
- **Key symbols/config:** PNG RGBA.
- **Dependencies / integration:** Intermediate scaling tier.
- **Risks / study notes:** Compare directly with down-state shape.

### `sources/desktop/qtbase/src/widgets/styles/images/dockdock-macstyle-32.png`
- **Purpose:** Medium normal dockdock icon.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Medium-size titlebar control.
- **Risks / study notes:** Maintain stroke thickness parity across sizes.

### `sources/desktop/qtbase/src/widgets/styles/images/dockdock-macstyle-48.png`
- **Purpose:** Large normal dockdock icon.
- **Key symbols/config:** PNG `48px`.
- **Dependencies / integration:** High-DPI/macstyle controls.
- **Risks / study notes:** Anti-aliasing and color flatness checks recommended.

### `sources/desktop/qtbase/src/widgets/styles/images/dockdock-macstyle-64.png`
- **Purpose:** XL normal dockdock icon.
- **Key symbols/config:** PNG `64px`.
- **Dependencies / integration:** Largest normal-state tier.
- **Risks / study notes:** Large-size redraw should still match small-state semantics.

### `sources/desktop/qtbase/src/widgets/styles/images/dockdock-macstyle.svg`
- **Purpose:** Vector master for mac-style dockdock normal icon.
- **Key symbols/config:** Uses `.st1` fill `#5E5E5E`; circle + inner dock shapes.
- **Dependencies / integration:** Raster-source for normal state set.
- **Risks / study notes:** Hardcoded gray may limit dynamic theming.

### `sources/desktop/qtbase/src/widgets/styles/images/dvd-128.png`
- **Purpose:** Large optical-media (DVD) icon.
- **Key symbols/config:** PNG `128px`, detailed raster.
- **Dependencies / integration:** Device/file-system views for optical drives/media.
- **Risks / study notes:** High-detail binary asset; edits require careful visual QA.

### `sources/desktop/qtbase/src/widgets/styles/images/dvd-16.png`
- **Purpose:** Small DVD icon.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Compact views.
- **Risks / study notes:** Keep center-hole/disc identity legible at tiny size.

### `sources/desktop/qtbase/src/widgets/styles/images/dvd-32.png`
- **Purpose:** Medium DVD icon.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Standard icon mode.
- **Risks / study notes:** Should scale stylistically from `16px` and `128px`.

### `sources/desktop/qtbase/src/widgets/styles/images/file-128.png`
- **Purpose:** Large generic file/document icon.
- **Key symbols/config:** Indexed PNG palette; `128px`.
- **Dependencies / integration:** Default file icon fallback.
- **Risks / study notes:** Palette-based assets are harder to recolor for themes.

### `sources/desktop/qtbase/src/widgets/styles/images/file-16.png`
- **Purpose:** Small generic file icon.
- **Key symbols/config:** Indexed PNG `16px`.
- **Dependencies / integration:** Dense file lists and tree views.
- **Risks / study notes:** Must remain distinguishable from `filecontents`/`filelink`.

### `sources/desktop/qtbase/src/widgets/styles/images/file-32.png`
- **Purpose:** Medium generic file icon.
- **Key symbols/config:** Indexed PNG `32px`.
- **Dependencies / integration:** Standard icon size in file dialogs.
- **Risks / study notes:** Visual consistency with fold-corner motif across sizes.

### `sources/desktop/qtbase/src/widgets/styles/images/file_open.svg`
- **Purpose:** Vector icon for “open file/folder” action with decorative arrow motif.
- **Key symbols/config:** `22x22`; yellow folder polygon (`#FACE20`) + dark overlays (`#353637`).
- **Dependencies / integration:** Action icon in toolbars/menus/dialog controls.
- **Risks / study notes:** Mixed metaphor (folder + arrow/arc) should be validated against UX intent.

### `sources/desktop/qtbase/src/widgets/styles/images/filecontents-128.png`
- **Purpose:** Large file-with-contents icon variant.
- **Key symbols/config:** PNG `128px`.
- **Dependencies / integration:** Used where plain file icon needs richer content indication.
- **Risks / study notes:** Different from `file-*`; mapping usage should be confirmed in style code.

### `sources/desktop/qtbase/src/widgets/styles/images/filecontents-16.png`
- **Purpose:** Small filecontents icon.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Compact file listings.
- **Risks / study notes:** At this size extra internal detail can become noise.

### `sources/desktop/qtbase/src/widgets/styles/images/filecontents-32.png`
- **Purpose:** Medium filecontents icon.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Standard icon view tier.
- **Risks / study notes:** Maintain distinction from generic file icon.

### `sources/desktop/qtbase/src/widgets/styles/images/filedialog_end-128.png`
- **Purpose:** Large icon for “end” location/action in file dialog navigation.
- **Key symbols/config:** PNG `128px`; ICC profile included.
- **Dependencies / integration:** Likely mapped to file dialog nav buttons (end/right extreme).
- **Risks / study notes:** Semantics rely on naming; verify in QStyle/QFileDialog usage.

### `sources/desktop/qtbase/src/widgets/styles/images/filedialog_end-16.png`
- **Purpose:** Small filedialog-end icon.
- **Key symbols/config:** PNG `16px`; ICC profile.
- **Dependencies / integration:** Small toolbar/navigation button in file dialog.
- **Risks / study notes:** Need crisp directional cue at tiny size.

### `sources/desktop/qtbase/src/widgets/styles/images/filedialog_end-32.png`
- **Purpose:** Medium filedialog-end icon.
- **Key symbols/config:** PNG `32px`; ICC profile.
- **Dependencies / integration:** Larger UI scaling tier.
- **Risks / study notes:** Keep visual metaphor consistent with `filedialog_start-*`.

### `sources/desktop/qtbase/src/widgets/styles/images/filedialog_end.svg`
- **Purpose:** Vector source for file-dialog “end” icon.
- **Key symbols/config:** `16x16`; yellow folder shapes + dark/white file overlay.
- **Dependencies / integration:** Source for rasterized end-navigation icon set.
- **Risks / study notes:** Contains multiple layered metaphors; ensure accessibility contrast.

### `sources/desktop/qtbase/src/widgets/styles/images/filedialog_start-128.png`
- **Purpose:** Large icon for file-dialog “start” navigation/action.
- **Key symbols/config:** PNG `128px`; ICC profile.
- **Dependencies / integration:** Navigation control counterpart to `filedialog_end`.
- **Risks / study notes:** Must remain directionally opposite and unmistakable.

### `sources/desktop/qtbase/src/widgets/styles/images/filedialog_start-16.png`
- **Purpose:** Small filedialog-start icon.
- **Key symbols/config:** PNG `16px`; ICC profile.
- **Dependencies / integration:** Compact file dialog controls.
- **Risks / study notes:** Pixel-level direction cue can blur if rescaled.

### `sources/desktop/qtbase/src/widgets/styles/images/filedialog_start-32.png`
- **Purpose:** Medium filedialog-start icon.
- **Key symbols/config:** PNG `32px`; ICC profile.
- **Dependencies / integration:** Medium DPI/file-dialog toolbar usage.
- **Risks / study notes:** Keep semantic pairing with end icon.

### `sources/desktop/qtbase/src/widgets/styles/images/filedialog_start.svg`
- **Purpose:** Vector master for filedialog-start icon.
- **Key symbols/config:** Similar palette/classes to `filedialog_end.svg`; file overlay shifted for start direction.
- **Dependencies / integration:** Raster-source for start-navigation icon set.
- **Risks / study notes:** Maintain mirrored logic with end icon after edits.

### `sources/desktop/qtbase/src/widgets/styles/images/fileinfo-128.png`
- **Purpose:** Large file-info icon.
- **Key symbols/config:** PNG `128px`, high-detail raster.
- **Dependencies / integration:** File properties/info affordance in dialogs/views.
- **Risks / study notes:** Binary only; confirm meaning through runtime screenshot mapping.

### `sources/desktop/qtbase/src/widgets/styles/images/fileinfo-16.png`
- **Purpose:** Small file-info icon.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Compact info buttons/list indicators.
- **Risks / study notes:** Tiny detail legibility is primary concern.

### `sources/desktop/qtbase/src/widgets/styles/images/fileinfo-32.png`
- **Purpose:** Medium file-info icon.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Standard icon-size info actions.
- **Risks / study notes:** Align stylistically with file/filecontents families.

### `sources/desktop/qtbase/src/widgets/styles/images/filelink-128.png`
- **Purpose:** Large linked-file icon.
- **Key symbols/config:** PNG `128px`.
- **Dependencies / integration:** Indicates symbolic links/aliases for files.
- **Risks / study notes:** Overlay/shortcut marker clarity is critical.

### `sources/desktop/qtbase/src/widgets/styles/images/filelink-16.png`
- **Purpose:** Small linked-file icon.
- **Key symbols/config:** Indexed PNG `16px`.
- **Dependencies / integration:** Small file lists.
- **Risks / study notes:** Link marker can disappear visually at this size.

### `sources/desktop/qtbase/src/widgets/styles/images/filelink-32.png`
- **Purpose:** Medium linked-file icon.
- **Key symbols/config:** Indexed PNG `32px`.
- **Dependencies / integration:** Standard views requiring linked-file distinction.
- **Risks / study notes:** Keep shortcut cue consistent with `dirlink-*`.

### `sources/desktop/qtbase/src/widgets/styles/images/floppy-128.png`
- **Purpose:** Large floppy/save icon.
- **Key symbols/config:** PNG `128px`.
- **Dependencies / integration:** Save action iconography where legacy metaphor retained.
- **Risks / study notes:** Legacy symbol may be culturally dated but still common UI convention.

### `sources/desktop/qtbase/src/widgets/styles/images/floppy-16.png`
- **Purpose:** Small floppy/save icon.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Toolbar/button small size.
- **Risks / study notes:** Ensure disk notch/label still recognizable.

### `sources/desktop/qtbase/src/widgets/styles/images/floppy-32.png`
- **Purpose:** Medium floppy/save icon.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Standard save action icon tier.
- **Risks / study notes:** Keep style coherent with other action icons.

### `sources/desktop/qtbase/src/widgets/styles/images/fontbitmap-16.png`
- **Purpose:** Small icon for bitmap font type.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Font/file-type presentation.
- **Risks / study notes:** Needs clear differentiation from TrueType icon at tiny size.

### `sources/desktop/qtbase/src/widgets/styles/images/fonttruetype-16.png`
- **Purpose:** Small icon for TrueType font type.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Font manager/file listings.
- **Risks / study notes:** Distinct silhouette from bitmap font icon is important.

### `sources/desktop/qtbase/src/widgets/styles/images/fusion_closedock-10.png`
- **Purpose:** Tiny Fusion-style close-dock icon.
- **Key symbols/config:** PNG `10px`; Inkscape-generated.
- **Dependencies / integration:** Fusion style title/dock controls.
- **Risks / study notes:** Fusion set is separate from generic/macstyle; avoid cross-style asset mixups.

### `sources/desktop/qtbase/src/widgets/styles/images/fusion_closedock-16.png`
- **Purpose:** Small Fusion close-dock icon.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Fusion style normal controls.
- **Risks / study notes:** Pixel-perfect alignment needed for crisp “X”.

### `sources/desktop/qtbase/src/widgets/styles/images/fusion_closedock-20.png`
- **Purpose:** `20px` Fusion close-dock icon.
- **Key symbols/config:** PNG `20px`.
- **Dependencies / integration:** Mid-scale Fusion controls.
- **Risks / study notes:** Keep line weights consistent with 10/16/32.

### `sources/desktop/qtbase/src/widgets/styles/images/fusion_closedock-32.png`
- **Purpose:** Medium Fusion close-dock icon.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Larger Fusion titlebars.
- **Risks / study notes:** Verify with Fusion palette/backgrounds.

### `sources/desktop/qtbase/src/widgets/styles/images/fusion_closedock-48.png`
- **Purpose:** Large Fusion close-dock icon.
- **Key symbols/config:** PNG `48px`.
- **Dependencies / integration:** High-DPI Fusion theme support.
- **Risks / study notes:** Ensure border and glyph remain balanced.

### `sources/desktop/qtbase/src/widgets/styles/images/fusion_closedock-64.png`
- **Purpose:** XL Fusion close-dock icon.
- **Key symbols/config:** PNG `64px`.
- **Dependencies / integration:** Largest Fusion icon tier.
- **Risks / study notes:** Centering/optical weight checks recommended.

### `sources/desktop/qtbase/src/widgets/styles/images/fusion_closedock.svg`
- **Purpose:** Vector master for Fusion close-dock icon.
- **Key symbols/config:** `8x8`; two diagonal bars + border; custom gray `#6c6a67`; Inkscape metadata.
- **Dependencies / integration:** Source for Fusion close-dock raster set.
- **Risks / study notes:** Includes editor metadata and extra frame stroke; preserve unless style redesign.

### `sources/desktop/qtbase/src/widgets/styles/images/fusion_groupbox.png`
- **Purpose:** Raster backdrop/ornament for Fusion groupbox rendering.
- **Key symbols/config:** PNG `98x38` (from IHDR `0x62 x 0x26`), RGBA.
- **Dependencies / integration:** Likely 9-slice/tile-like asset in Fusion style painting.
- **Risks / study notes:** Non-icon UI texture; scaling method (stretch/tile) should be verified in style code.

### `sources/desktop/qtbase/src/widgets/styles/images/fusion_normalizedockup-10.png`
- **Purpose:** Tiny Fusion normalize/restore-dock-up icon.
- **Key symbols/config:** PNG `10px`.
- **Dependencies / integration:** Fusion titlebar control set.
- **Risks / study notes:** Semantics close to maximize/restore; naming must match action binding.

### `sources/desktop/qtbase/src/widgets/styles/images/fusion_normalizedockup-16.png`
- **Purpose:** Small Fusion normalize icon.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Default Fusion control size.
- **Risks / study notes:** Ensure distinct from maximize icon.

### `sources/desktop/qtbase/src/widgets/styles/images/fusion_normalizedockup-20.png`
- **Purpose:** `20px` Fusion normalize icon.
- **Key symbols/config:** PNG `20px`.
- **Dependencies / integration:** Intermediate scale tier.
- **Risks / study notes:** Keep overlap-window metaphor clear.

### `sources/desktop/qtbase/src/widgets/styles/images/fusion_normalizedockup-32.png`
- **Purpose:** Medium Fusion normalize icon.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Larger Fusion titlebars.
- **Risks / study notes:** Multi-size consistency with SVG needed.

### `sources/desktop/qtbase/src/widgets/styles/images/fusion_normalizedockup-48.png`
- **Purpose:** Large Fusion normalize icon.
- **Key symbols/config:** PNG `48px`.
- **Dependencies / integration:** High-DPI Fusion controls.
- **Risks / study notes:** Verify line thickness and overlap spacing.

### `sources/desktop/qtbase/src/widgets/styles/images/fusion_normalizedockup-64.png`
- **Purpose:** XL Fusion normalize icon.
- **Key symbols/config:** PNG `64px`.
- **Dependencies / integration:** Largest Fusion normalize tier.
- **Risks / study notes:** Ensure same metaphor as smaller sizes.

### `sources/desktop/qtbase/src/widgets/styles/images/fusion_normalizedockup.svg`
- **Purpose:** Vector source for Fusion normalize/restore icon.
- **Key symbols/config:** `8x8`; outer frame + nested offset rectangles; gray stroke `#6c6a67`.
- **Dependencies / integration:** Source for Fusion normalize raster variants.
- **Risks / study notes:** Inkscape metadata-heavy; geometry edits should preserve stroke-bevel look.

### `sources/desktop/qtbase/src/widgets/styles/images/fusion_titlebar-min-10.png`
- **Purpose:** Tiny Fusion minimize icon.
- **Key symbols/config:** PNG `10px`.
- **Dependencies / integration:** Fusion titlebar minimize control.
- **Risks / study notes:** Should correspond exactly to single-bar glyph from SVG.

### `sources/desktop/qtbase/src/widgets/styles/images/fusion_titlebar-min-16.png`
- **Purpose:** Small Fusion minimize icon.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Common titlebar button size in Fusion style.
- **Risks / study notes:** Bar thickness and vertical offset matter for perceived centering.

### `sources/desktop/qtbase/src/widgets/styles/images/fusion_titlebar-min-20.png`
- **Purpose:** `20px` Fusion minimize icon.
- **Key symbols/config:** PNG `20px`.
- **Dependencies / integration:** Intermediate scaling tier.
- **Risks / study notes:** Keep same optical weight as close/normalize peers.

### `sources/desktop/qtbase/src/widgets/styles/images/fusion_titlebar-min-32.png`
- **Purpose:** Medium Fusion minimize icon.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Medium button rendering.
- **Risks / study notes:** Avoid blur from runtime scaling by using native size assets.

### `sources/desktop/qtbase/src/widgets/styles/images/fusion_titlebar-min-48.png`
- **Purpose:** Large Fusion minimize icon.
- **Key symbols/config:** PNG `48px`.
- **Dependencies / integration:** High-DPI Fusion titlebars.
- **Risks / study notes:** Ensure horizontal bar remains crisp.

### `sources/desktop/qtbase/src/widgets/styles/images/fusion_titlebar-min-64.png`
- **Purpose:** XL Fusion minimize icon.
- **Key symbols/config:** PNG `64px`.
- **Dependencies / integration:** Largest minimize glyph tier.
- **Risks / study notes:** Check center alignment against control hitbox.

### `sources/desktop/qtbase/src/widgets/styles/images/fusion_titlebar-min.svg`
- **Purpose:** Vector master for Fusion minimize icon.
- **Key symbols/config:** `8x8`; single rect (`x=1,y=5.5,w=5.5,h=1.5`) in `#6c6a67`.
- **Dependencies / integration:** Raster-source for Fusion titlebar-min series.
- **Risks / study notes:** Minimal geometry; small coordinate shifts are visually significant.

### `sources/desktop/qtbase/src/widgets/styles/images/harddrive-128.png`
- **Purpose:** Large hard-drive/storage icon.
- **Key symbols/config:** PNG `128px`.
- **Dependencies / integration:** Device browser and storage indicators.
- **Risks / study notes:** Detailed raster; verify visual consistency with `networkdrive`/`dvd`.

### `sources/desktop/qtbase/src/widgets/styles/images/harddrive-16.png`
- **Purpose:** Small hard-drive icon.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Compact device lists.
- **Risks / study notes:** Drive silhouette and LED/details can be lost at tiny scale.

### `sources/desktop/qtbase/src/widgets/styles/images/harddrive-32.png`
- **Purpose:** Medium hard-drive icon.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Standard icon-size device representation.
- **Risks / study notes:** Keep with same perspective as 128 variant.

### `sources/desktop/qtbase/src/widgets/styles/images/information-128.png`
- **Purpose:** Large informational status icon.
- **Key symbols/config:** PNG `128px`; ICC profile.
- **Dependencies / integration:** Dialog/info banners.
- **Risks / study notes:** Profile/blue color appearance may vary by platform.

### `sources/desktop/qtbase/src/widgets/styles/images/information-16.png`
- **Purpose:** Small information icon.
- **Key symbols/config:** PNG `16px`; ICC profile.
- **Dependencies / integration:** Small inline info indicators.
- **Risks / study notes:** “i” glyph must stay legible.

### `sources/desktop/qtbase/src/widgets/styles/images/information-32.png`
- **Purpose:** Medium information icon.
- **Key symbols/config:** PNG `32px`; ICC profile.
- **Dependencies / integration:** Standard message icon size.
- **Risks / study notes:** Keep hue/shape consistent with SVG.

### `sources/desktop/qtbase/src/widgets/styles/images/information.svg`
- **Purpose:** Vector master for information icon.
- **Key symbols/config:** Blue circle `#46A2DA`, `24x24` circle-equivalent composition with `i` bars.
- **Dependencies / integration:** Scalable info icon source.
- **Risks / study notes:** Hardcoded color may bypass theme accent settings.

### `sources/desktop/qtbase/src/widgets/styles/images/media-pause-128.png`
- **Purpose:** Large pause media-control icon.
- **Key symbols/config:** PNG `128px`.
- **Dependencies / integration:** Media widgets/control buttons.
- **Risks / study notes:** Keep bar spacing aligned with play/stop family.

### `sources/desktop/qtbase/src/widgets/styles/images/media-pause-16.png`
- **Purpose:** Small pause icon.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Compact media controls.
- **Risks / study notes:** Bar thickness can alias at tiny resolution.

### `sources/desktop/qtbase/src/widgets/styles/images/media-pause-32.png`
- **Purpose:** Medium pause icon.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Standard control size.
- **Risks / study notes:** Should correspond to vector `media-pause.svg`.

### `sources/desktop/qtbase/src/widgets/styles/images/media-pause.svg`
- **Purpose:** Vector pause icon.
- **Key symbols/config:** Two rounded-rectangle bars, black `#0D0D0D`, `24x24`.
- **Dependencies / integration:** Master for scalable media pause glyph.
- **Risks / study notes:** Keep corner rounding and spacing for visual parity at all sizes.

### `sources/desktop/qtbase/src/widgets/styles/images/media-play-128.png`
- **Purpose:** Large play icon.
- **Key symbols/config:** PNG `128px`.
- **Dependencies / integration:** Media playback controls.
- **Risks / study notes:** Triangle centering and balance against pause/stop.

### `sources/desktop/qtbase/src/widgets/styles/images/media-play-16.png`
- **Purpose:** Small play icon.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Tiny media controls.
- **Risks / study notes:** Triangle tip anti-aliasing is critical.

### `sources/desktop/qtbase/src/widgets/styles/images/media-play-32.png`
- **Purpose:** Medium play icon.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Standard playback button rendering.
- **Risks / study notes:** Maintain weight consistency with pause/stop icons.

### `sources/desktop/qtbase/src/widgets/styles/images/media-play.svg`
- **Purpose:** Vector play icon.
- **Key symbols/config:** Triangular play shape with duplicate path layers, black fill.
- **Dependencies / integration:** Source for raster and scalable usage.
- **Risks / study notes:** Duplicate path may intentionally improve rasterization; preserve unless validated.

### `sources/desktop/qtbase/src/widgets/styles/images/media-seek-backward-128.png`
- **Purpose:** Large seek-backward icon.
- **Key symbols/config:** PNG `128px`.
- **Dependencies / integration:** Media timeline controls.
- **Risks / study notes:** Must remain distinct from skip-backward icon.

### `sources/desktop/qtbase/src/widgets/styles/images/media-seek-backward-16.png`
- **Purpose:** Small seek-backward icon.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Compact media controls.
- **Risks / study notes:** Direction and “seek vs skip” distinction can blur at tiny size.

### `sources/desktop/qtbase/src/widgets/styles/images/media-seek-backward-32.png`
- **Purpose:** Medium seek-backward icon.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Standard seek control rendering.
- **Risks / study notes:** Validate with SVG semantics.

### `sources/desktop/qtbase/src/widgets/styles/images/media-seek-backward.svg`
- **Purpose:** Vector seek-backward icon.
- **Key symbols/config:** Two left-pointing triangles + vertical bar (added path); black fill.
- **Dependencies / integration:** Media control icon source.
- **Risks / study notes:** Mixed naming/shape may overlap “skip-backward”; confirm intended UX mapping.

### `sources/desktop/qtbase/src/widgets/styles/images/media-seek-forward-128.png`
- **Purpose:** Large seek-forward icon.
- **Key symbols/config:** PNG `128px`.
- **Dependencies / integration:** Media timeline forward-seek action.
- **Risks / study notes:** Distinguish from skip-forward set.

### `sources/desktop/qtbase/src/widgets/styles/images/media-seek-forward-16.png`
- **Purpose:** Small seek-forward icon.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Small media controls.
- **Risks / study notes:** Tiny directional cues require crisp pixel-art handling.

### `sources/desktop/qtbase/src/widgets/styles/images/media-seek-forward-32.png`
- **Purpose:** Medium seek-forward icon.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Standard control tier.
- **Risks / study notes:** Match backward counterpart spacing and weight.

### `sources/desktop/qtbase/src/widgets/styles/images/media-seek-forward.svg`
- **Purpose:** Vector seek-forward icon.
- **Key symbols/config:** Two right-pointing triangles; black fill.
- **Dependencies / integration:** Media seek-forward scalable source.
- **Risks / study notes:** Name/shape consistency with skip-forward should be verified in calling code.

### `sources/desktop/qtbase/src/widgets/styles/images/media-skip-backward-128.png`
- **Purpose:** Large skip-backward icon.
- **Key symbols/config:** PNG `128px`.
- **Dependencies / integration:** Media controls (jump previous track/chapter).
- **Risks / study notes:** Differentiate from seek-backward in UI tests.

### `sources/desktop/qtbase/src/widgets/styles/images/media-skip-backward-16.png`
- **Purpose:** Small skip-backward icon.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Compact transport controls.
- **Risks / study notes:** Vertical-bar cue must remain visible.

### `sources/desktop/qtbase/src/widgets/styles/images/media-skip-backward-32.png`
- **Purpose:** Medium skip-backward icon.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Standard transport controls.
- **Risks / study notes:** Keep pairing with skip-forward iconography.

### `sources/desktop/qtbase/src/widgets/styles/images/media-skip-backward.svg`
- **Purpose:** Vector skip-backward icon.
- **Key symbols/config:** Two left triangles + left vertical bar (`Layer01` path), black.
- **Dependencies / integration:** Source for skip-backward raster/scalable usage.
- **Risks / study notes:** File includes Inkscape metadata; functional paths are clear.

### `sources/desktop/qtbase/src/widgets/styles/images/media-skip-forward-128.png`
- **Purpose:** Large skip-forward icon.
- **Key symbols/config:** PNG `128px`.
- **Dependencies / integration:** Next-track/chapter media controls.
- **Risks / study notes:** Should mirror skip-backward with right-side bar.

### `sources/desktop/qtbase/src/widgets/styles/images/media-skip-forward-16.png`
- **Purpose:** Small skip-forward icon.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Compact control bars.
- **Risks / study notes:** Directional clarity at tiny size is key.

### `sources/desktop/qtbase/src/widgets/styles/images/media-skip-forward-32.png`
- **Purpose:** Medium skip-forward icon.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Standard media transport controls.
- **Risks / study notes:** Match proportions with backward variant.

### `sources/desktop/qtbase/src/widgets/styles/images/media-skip-forward.svg`
- **Purpose:** Vector skip-forward icon.
- **Key symbols/config:** Two right triangles + right vertical bar (`Layer01`), black.
- **Dependencies / integration:** Master for skip-forward rendering.
- **Risks / study notes:** Includes editor metadata; keep bar width consistent with backward file.

### `sources/desktop/qtbase/src/widgets/styles/images/media-stop-128.png`
- **Purpose:** Large stop icon.
- **Key symbols/config:** PNG `128px`.
- **Dependencies / integration:** Media stop control.
- **Risks / study notes:** Square block should align with play/pause style family.

### `sources/desktop/qtbase/src/widgets/styles/images/media-stop-16.png`
- **Purpose:** Small stop icon.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Compact transport controls.
- **Risks / study notes:** Keep square edge crispness.

### `sources/desktop/qtbase/src/widgets/styles/images/media-stop-32.png`
- **Purpose:** Medium stop icon.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Standard media control size.
- **Risks / study notes:** Ensure visual weight comparable to pause bars.

### `sources/desktop/qtbase/src/widgets/styles/images/media-stop.svg`
- **Purpose:** Vector stop icon.
- **Key symbols/config:** `14x14` rounded rect within `24x24`; black fill.
- **Dependencies / integration:** Source for scalable stop button glyph.
- **Risks / study notes:** Corner radius (`rx=1`) impacts style tone; keep consistent across sets.

### `sources/desktop/qtbase/src/widgets/styles/images/media-volume-128.png`
- **Purpose:** Large volume icon (speaker + waves).
- **Key symbols/config:** PNG `128px`.
- **Dependencies / integration:** Volume controls/status.
- **Risks / study notes:** Arc/wave visibility and stroke smoothness important.

### `sources/desktop/qtbase/src/widgets/styles/images/media-volume-16.png`
- **Purpose:** Small volume icon.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Tiny volume indicators.
- **Risks / study notes:** Multi-wave detail may collapse at this size.

### `sources/desktop/qtbase/src/widgets/styles/images/media-volume-32.png`
- **Purpose:** Medium volume icon.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Standard UI volume controls.
- **Risks / study notes:** Balance with muted counterpart.

### `sources/desktop/qtbase/src/widgets/styles/images/media-volume-muted-128.png`
- **Purpose:** Large muted-volume icon.
- **Key symbols/config:** PNG `128px`.
- **Dependencies / integration:** Mute state indicators.
- **Risks / study notes:** “X” overlay must dominate to prevent ambiguity.

### `sources/desktop/qtbase/src/widgets/styles/images/media-volume-muted-16.png`
- **Purpose:** Small muted icon.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Compact mute indicators.
- **Risks / study notes:** Cross mark can become too thin at tiny sizes.

### `sources/desktop/qtbase/src/widgets/styles/images/media-volume-muted-32.png`
- **Purpose:** Medium muted icon.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Standard mute control icon size.
- **Risks / study notes:** Keep parity with non-muted volume icon.

### `sources/desktop/qtbase/src/widgets/styles/images/media-volume-muted.svg`
- **Purpose:** Vector muted-volume icon.
- **Key symbols/config:** Speaker path + “X” cross using even/odd rule; black fill.
- **Dependencies / integration:** Source for scalable mute icon.
- **Risks / study notes:** Ensure overlay scale remains legible when rasterized small.

### `sources/desktop/qtbase/src/widgets/styles/images/media-volume.svg`
- **Purpose:** Vector volume icon.
- **Key symbols/config:** Speaker body with stroke + wave paths; black `#0D0D0D`.
- **Dependencies / integration:** Master for non-muted volume assets.
- **Risks / study notes:** Mixed fill+stroke design requires careful rasterization at low sizes.

### `sources/desktop/qtbase/src/widgets/styles/images/networkdrive-128.png`
- **Purpose:** Large network-drive icon.
- **Key symbols/config:** PNG `128px`.
- **Dependencies / integration:** Device/location lists to denote network storage.
- **Risks / study notes:** Semantic distinction from local hard drive must remain obvious.

### `sources/desktop/qtbase/src/widgets/styles/images/networkdrive-16.png`
- **Purpose:** Small network-drive icon.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Compact file/device lists.
- **Risks / study notes:** Network indicator detail can disappear at tiny size.

### `sources/desktop/qtbase/src/widgets/styles/images/networkdrive-32.png`
- **Purpose:** Medium network-drive icon.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Standard icon tier for network storage.
- **Risks / study notes:** Ensure relation to harddrive icon family.

### `sources/desktop/qtbase/src/widgets/styles/images/newdirectory-128.png`
- **Purpose:** Large “new directory” action icon.
- **Key symbols/config:** PNG `128px`.
- **Dependencies / integration:** File dialog and folder-creation actions.
- **Risks / study notes:** Action cue (often plus/folder) must remain explicit.

### `sources/desktop/qtbase/src/widgets/styles/images/newdirectory-16.png`
- **Purpose:** Small new-directory icon.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Toolbar/action buttons in compact dialogs.
- **Risks / study notes:** Addition marker may be hard to read at small size.

### `sources/desktop/qtbase/src/widgets/styles/images/newdirectory-32.png`
- **Purpose:** Medium new-directory icon.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Standard action icon in file management UI.
- **Risks / study notes:** Keep consistent with folder icon color language.

### `sources/desktop/qtbase/src/widgets/styles/images/normalizedockup-10.png`
- **Purpose:** Tiny generic normalize/restore icon (non-Fusion).
- **Key symbols/config:** PNG `10x1` style glyph family element.
- **Dependencies / integration:** Dock/titlebar normalize control.
- **Risks / study notes:** Minimal dimensions indicate strict pixel usage expectations.

### `sources/desktop/qtbase/src/widgets/styles/images/normalizedockup-16.png`
- **Purpose:** Small normalize/restore icon.
- **Key symbols/config:** Indexed PNG `16px`.
- **Dependencies / integration:** Standard titlebar controls.
- **Risks / study notes:** Distinguish clearly from maximize icon.

### `sources/desktop/qtbase/src/widgets/styles/images/normalizedockup-20.png`
- **Purpose:** `20px` normalize/restore icon.
- **Key symbols/config:** 1-bit/palette PNG.
- **Dependencies / integration:** Mid-scale title controls.
- **Risks / study notes:** Very simple palette can restrict anti-alias quality.

### `sources/desktop/qtbase/src/widgets/styles/images/normalizedockup-32.png`
- **Purpose:** Medium normalize/restore icon.
- **Key symbols/config:** Indexed PNG `32px`.
- **Dependencies / integration:** Larger titlebars.
- **Risks / study notes:** Consistency across palette variants.

### `sources/desktop/qtbase/src/widgets/styles/images/normalizedockup-48.png`
- **Purpose:** Large normalize/restore icon.
- **Key symbols/config:** Indexed PNG `48px`.
- **Dependencies / integration:** High-DPI title controls.
- **Risks / study notes:** Keep edge sharpness despite palette format.

### `sources/desktop/qtbase/src/widgets/styles/images/normalizedockup-64.png`
- **Purpose:** XL normalize/restore icon.
- **Key symbols/config:** Indexed PNG `64px`.
- **Dependencies / integration:** Largest non-Fusion restore icon tier.
- **Risks / study notes:** Validate against style-specific alternatives.

### `sources/desktop/qtbase/src/widgets/styles/images/parentdir-128.png`
- **Purpose:** Large “parent directory” navigation icon.
- **Key symbols/config:** PNG `128px`.
- **Dependencies / integration:** Up-folder navigation in file dialogs.
- **Risks / study notes:** Must not be confused with generic up-arrow icon.

### `sources/desktop/qtbase/src/widgets/styles/images/parentdir-16.png`
- **Purpose:** Small parent-directory icon.
- **Key symbols/config:** PNG `16px`.
- **Dependencies / integration:** Compact file dialog toolbar.
- **Risks / study notes:** Folder+up cue readability critical at tiny scale.

### `sources/desktop/qtbase/src/widgets/styles/images/parentdir-32.png`
- **Purpose:** Medium parent-directory icon.
- **Key symbols/config:** PNG `32px`.
- **Dependencies / integration:** Standard navigation icon tier.
- **Risks / study notes:** Maintain same metaphor as 16/128.

### `sources/desktop/qtbase/src/widgets/styles/images/qt_close.svg`
- **Purpose:** Qt titlebar close button glyph.
- **Key symbols/config:** `10x10`; two rotated rectangles create “X”; dark fill `#353637`.
- **Dependencies / integration:** Window decoration buttons in Qt style.
- **Risks / study notes:** Small geometry; preserve centering and thickness.

### `sources/desktop/qtbase/src/widgets/styles/images/qt_help.svg`
- **Purpose:** Qt titlebar/help button glyph with question mark semantics.
- **Key symbols/config:** Multiple path elements for dot and hook, dark fill.
- **Dependencies / integration:** Help context action in window decorations.
- **Risks / study notes:** At `10x10`, tiny path changes can hurt recognizability.

### `sources/desktop/qtbase/src/widgets/styles/images/qt_maximize.svg`
- **Purpose:** Qt maximize button glyph.
- **Key symbols/config:** `10x10`; outer square border plus top bar.
- **Dependencies / integration:** Window titlebar controls.
- **Risks / study notes:** Should pair precisely with normalize glyph behavior.

### `sources/desktop/qtbase/src/widgets/styles/images/qt_menu.svg`
- **Purpose:** Qt-branded menu/icon asset.
- **Key symbols/config:** `16x16`; green panel (`#41CD52`) with white “Qt”-like lettering and dark accent.
- **Dependencies / integration:** Likely app/window menu emblem.
- **Risks / study notes:** Brand colors hardcoded; review if theme-driven rendering needed.

### `sources/desktop/qtbase/src/widgets/styles/images/qt_minimize.svg`
- **Purpose:** Qt minimize button glyph.
- **Key symbols/config:** `10x10`; horizontal rect at bottom (`x=1,y=7,w=7,h=2`).
- **Dependencies / integration:** Titlebar minimize control.
- **Risks / study notes:** Vertical placement is style-specific; keep consistent with maximize/close set.

### `sources/desktop/qtbase/src/widgets/styles/images/qt_normalizeup.svg`
- **Purpose:** Qt restore/normalize-up glyph.
- **Key symbols/config:** `10x10`; overlapping window rectangles and top bar.
- **Dependencies / integration:** Titlebar restore action after maximize.
- **Risks / study notes:** Must be semantically distinct from maximize icon.

### `sources/desktop/qtbase/src/widgets/styles/images/qt_shade.svg`
- **Purpose:** Qt shade/collapse glyph.
- **Key symbols/config:** Upward triangle polygon.
- **Dependencies / integration:** Window shade action where supported.
- **Risks / study notes:** Action semantics vary by platform; icon meaning may be non-obvious.

### `sources/desktop/qtbase/src/widgets/styles/images/qt_unshade.svg`
- **Purpose:** Qt unshade/expand glyph.
- **Key symbols/config:** Downward triangle polygon.
- **Dependencies / integration:** Opposite of shade action.
- **Risks / study notes:** Needs pairing logic with `qt_shade.svg`.

### `sources/desktop/qtbase/src/widgets/styles/images/question-128.png`
- **Purpose:** Large help/question status icon.
- **Key symbols/config:** PNG `128px`; ICC profile.
- **Dependencies / integration:** Help dialogs and contextual question prompts.
- **Risks / study notes:** Color and shape should align with `information`/`critical` family semantics.

### `sources/desktop/qtbase/src/widgets/styles/images/question-16.png`
- **Purpose:** Small question/help icon.
- **Key symbols/config:** PNG `16px`; ICC profile.
- **Dependencies / integration:** Compact help indicators.
- **Risks / study notes:** Dot/hook clarity at tiny size.

### `sources/desktop/qtbase/src/widgets/styles/images/question-32.png`
- **Purpose:** Medium question/help icon.
- **Key symbols/config:** PNG `32px`; ICC profile.
- **Dependencies / integration:** Standard message/help icon tier.
- **Risks / study notes:** Keep in sync with vector source.

### `sources/desktop/qtbase/src/widgets/styles/images/question.svg`
- **Purpose:** Vector master for question/help icon.
- **Key symbols/config:** Blue circular badge (`#46A2DA`) with question-mark paths and dot.
- **Dependencies / integration:** Source for rasterized help icons.
- **Risks / study notes:** Hardcoded palette; evaluate if theme adaptation is required.



