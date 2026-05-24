# Research: sources/input/fcitx5/src/ui/classic/themes/default/CMakeLists.txt

Source group: `group-022633-1be3237e92b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/fcitx5/src/ui/classic/themes/default/CMakeLists.txt`
- **Purpose**: Build/install manifest for the `default` classic UI theme assets.
- **Important symbols/configuration**:
  - `file(GLOB IMAGE_FILES *.png)`: collects all PNG files in this directory.
  - `fcitx5_translate_desktop_file(theme.conf.in theme.conf)`: generates final `theme.conf` from template.
  - `install(FILES ... DESTINATION ${FCITX_INSTALL_PKGDATADIR}/themes/default COMPONENT config)`: installs images + generated config.
- **Dependencies**:
  - CMake + Fcitx5 CMake macro `fcitx5_translate_desktop_file`.
  - Runtime expects installed files under `.../themes/default`.
- **Integration role**: Bridges theme source assets into packaged runtime data consumed by classic UI theme loader.
- **Risks**:
  - `GLOB` can silently include unintended PNGs added later.
  - If `theme.conf` generation fails, install target may still reference missing output.
- **Study notes**: Theme deployment is data-only; no code compilation path here.

### FILE: `sources/input/fcitx5/src/ui/classic/themes/default/arrow.png`
- **Purpose**: Submenu arrow icon for menu entries.
- **Important symbols/configuration**:
  - PNG with `IHDR` size **6x12**, RGBA (`8-bit`, color type 6).
  - Contains ICC profile chunk (`iCCP`) and pixel density (`pHYs`).
- **Dependencies**:
  - Referenced by `theme.conf.in` as `[Menu/SubMenu] Image=arrow.png`.
- **Integration role**: Visual indicator for nested menu items in classic theme.
- **Risks**:
  - Very small bitmap; scaling artifacts possible on high DPI if runtime scaling is imperfect.
- **Study notes**: Binary asset only; behavior defined entirely by theme config linkage.

### FILE: `sources/input/fcitx5/src/ui/classic/themes/default/next.png`
- **Purpose**: “Next page” icon for candidate pagination.
- **Important symbols/configuration**:
  - PNG `IHDR` size **16x24**, RGBA.
  - Includes ICC profile + `pHYs`.
- **Dependencies**:
  - Referenced by `[InputPanel/NextPage] Image=next.png`.
- **Integration role**: Click target visual for moving to next candidate page.
- **Risks**:
  - Bitmap fixed-size; could look blurry or misaligned under non-integer scaling.
- **Study notes**: Click area is expanded by config margins, not by image padding.

### FILE: `sources/input/fcitx5/src/ui/classic/themes/default/prev.png`
- **Purpose**: “Previous page” icon for candidate pagination.
- **Important symbols/configuration**:
  - PNG `IHDR` size **16x24**, RGBA.
  - Includes ICC profile + `pHYs`.
- **Dependencies**:
  - Referenced by `[InputPanel/PrevPage] Image=prev.png`.
- **Integration role**: Paired with `next.png` for bidirectional candidate paging controls.
- **Risks**:
  - Same fixed-size bitmap constraints as `next.png`; potential DPI scaling quality issues.
- **Study notes**: Should be visually consistent with `next.png`; both are treated symmetrically in config.

### FILE: `sources/input/fcitx5/src/ui/classic/themes/default/radio.png`
- **Purpose**: Checkbox/radio marker image in menu items.
- **Important symbols/configuration**:
  - PNG `IHDR` size **24x24**, RGBA.
  - Has `tEXt Software=www.inkscape.org` metadata.
- **Dependencies**:
  - Referenced by `[Menu/CheckBox] Image=radio.png`.
- **Integration role**: Used to show selectable/toggled menu states.
- **Risks**:
  - Larger icon footprint than arrow; may affect perceived spacing if menu metrics are tight.
- **Study notes**: Creation metadata suggests design/edit origin in Inkscape.

### FILE: `sources/input/fcitx5/src/ui/classic/themes/default/theme.conf.in`
- **Purpose**: Default classic theme definition (colors, spacing, images, and semantic accent fields).
- **Important symbols/configuration**:
  - `[Metadata]`: name/version/author + `ScaleWithDPI=True`.
  - `[InputPanel]` group: text colors, highlight color, page button alignment, margins, border/background.
  - `[InputPanel/PrevPage]` + `[InputPanel/NextPage]`: binds paging icons and click margins.
  - `[Menu]` group: background/border/highlight/separator/text margins.
  - `[Menu/CheckBox]`, `[Menu/SubMenu]`: icon bindings (`radio.png`, `arrow.png`).
  - `[AccentColorField]`: maps editable accent slots to semantic UI parts.
- **Dependencies**:
  - Consumes local image files (`prev.png`, `next.png`, `radio.png`, `arrow.png`).
  - Processed into `theme.conf` by CMake macro.
- **Integration role**: Primary runtime contract for this theme; classic UI reads this to render input panel and menus.
- **Risks**:
  - Duplicate sections for `[Menu/CheckBox]` and `[Menu/SubMenu]` appear twice; values match, so likely benign but parser-order behavior should be confirmed.
  - Hard-coded hex colors may have contrast/accessibility issues in some environments.
- **Study notes**:
  - This is the highest-value file for behavior changes; image assets are mostly passive dependencies.
  - `AccentColorField` indicates intended downstream customization points without rewriting whole theme.

