# Research: sources/input/fcitx5/src/ui/classic/themes/default-dark/theme-dark.conf.in

Source group: `group-022634-3a77960581d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/fcitx5/src/ui/classic/themes/default-dark/CMakeLists.txt`
- **Purpose:** Build/install recipe for the `default-dark` classic UI theme assets.
- **Important symbols/config:**
  - `file(GLOB IMAGE_FILES *.png)`: collects all PNGs in this directory at configure time.
  - `fcitx5_translate_desktop_file(theme-dark.conf.in theme.conf)`: generates `theme.conf` from template.
  - `install(FILES ... DESTINATION ${FCITX_INSTALL_PKGDATADIR}/themes/default-dark COMPONENT config)`: installs images + generated config into runtime theme path.
- **Dependencies:** Requires Fcitx5 CMake macros (`fcitx5_translate_desktop_file`) and `FCITX_INSTALL_PKGDATADIR` from parent build config.
- **Integration role:** Connects authored theme resources to packaged runtime layout so classic UI can load `default-dark`.
- **Risks:**
  - `GLOB` without explicit configure dependency can miss newly added images until CMake reconfigure.
  - If macro or install vars change upstream, theme generation/install can silently break.
- **Study notes:** Confirm where `fcitx5_translate_desktop_file` is defined to understand localization behavior for metadata fields.

### FILE: `sources/input/fcitx5/src/ui/classic/themes/default-dark/arrow.png`
- **Purpose:** Submenu arrow icon (`[Menu/SubMenu] Image=arrow.png`).
- **Important symbols/config:** PNG RGBA (`IHDR` color type 6), very small size `6x12`.
- **Dependencies:** Loaded by classic UI theme engine via `theme.conf`.
- **Integration role:** Visual indicator for menu items that open submenus.
- **Risks:** Tiny raster asset may blur on high DPI/scaling despite `ScaleWithDPI=True`.
- **Study notes:** If visual quality issues appear, replacing with higher-resolution asset or vector-capable path would help.

### FILE: `sources/input/fcitx5/src/ui/classic/themes/default-dark/next.png`
- **Purpose:** Next-page button icon (`[InputPanel/NextPage] Image=next.png`).
- **Important symbols/config:** PNG RGBA, size `16x24`.
- **Dependencies:** Referenced by input panel paging config and click margins.
- **Integration role:** Candidate list pagination control (forward).
- **Risks:** Fixed-size bitmap may not match all DPI/theme scale combinations.
- **Study notes:** Should be reviewed together with click margins in config for hit-target usability.

### FILE: `sources/input/fcitx5/src/ui/classic/themes/default-dark/prev.png`
- **Purpose:** Previous-page button icon (`[InputPanel/PrevPage] Image=prev.png`).
- **Important symbols/config:** PNG RGBA, size `16x24`.
- **Dependencies:** Referenced by input panel paging config.
- **Integration role:** Candidate list pagination control (backward).
- **Risks:** Same DPI scaling and hit-target concerns as `next.png`.
- **Study notes:** Pair consistency (`prev`/`next`) is critical; any replacement should keep symmetric style and dimensions.

### FILE: `sources/input/fcitx5/src/ui/classic/themes/default-dark/radio.png`
- **Purpose:** Menu checkbox/radio marker icon (`[Menu/CheckBox] Image=radio.png`).
- **Important symbols/config:** PNG RGBA, size `24x24`; includes `tEXtSoftware=www.inkscape.org` metadata.
- **Dependencies:** Theme engine loads it for checkable menu entries.
- **Integration role:** Selection-state visual in context menus.
- **Risks:** Single raster icon may not cover distinct checked/unchecked semantics unless engine overlays/tints state elsewhere.
- **Study notes:** Verify runtime behavior for checked vs unchecked items; config exposes only one image key here.

### FILE: `sources/input/fcitx5/src/ui/classic/themes/default-dark/theme-dark.conf.in`
- **Purpose:** Main theme definition template for classic UI “Default Dark”.
- **Important symbols/config:**
  - `[Metadata]`: `Name`, `Description`, `Version=1`, `ScaleWithDPI=True`.
  - Color system: dark background (`#000000`), light text (`#e0e0e0`), highlight background (`#606060`), borders (`#404040`).
  - Layout tuning: text/content/background/highlight margins and border widths for `InputPanel` and `Menu`.
  - Paging controls: `PrevPage`/`NextPage` image bindings plus click margins.
  - Menu assets: `CheckBox=radio.png`, `SubMenu=arrow.png`.
  - `AccentColorField` index map exposes configurable color targets.
- **Dependencies:** Parsed by Fcitx5 classic theme loader; image filenames must exist beside generated `theme.conf`.
- **Integration role:** Defines visual identity and spacing behavior for input panel and popup menu in classic UI.
- **Risks:**
  - Duplicate sections (`[Menu/CheckBox]` and `[Menu/SubMenu]`) appear twice; values match, so likely harmless but increases maintenance ambiguity.
  - Any typo in section/key names may fail silently depending on parser strictness.
  - Color contrast might be borderline for some accessibility scenarios despite dark-theme intent.
- **Study notes:** Compare with other bundled themes to identify supported keys vs legacy/ignored keys; confirm whether duplicate sections are intentionally tolerated by parser precedence.

