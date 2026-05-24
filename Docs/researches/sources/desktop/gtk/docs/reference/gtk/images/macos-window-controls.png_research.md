# Research: sources/desktop/gtk/docs/reference/gtk/images/macos-window-controls.png

Source group: `group-010432-5dc6ed6c5680`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/docs/reference/gtk/images/macos-window-controls.png`
- **Purpose:** Binary PNG asset for GTK docs, likely illustrating macOS-style window controls.
- **Important config/symbols:** Embedded XMP/EXIF-like metadata shows a screenshot origin (`UserComment=Screenshot`) and dimensions around `1380x840`.
- **Dependencies/integration:** Used as a static documentation image; no paired `.ui` file shown in this work item.
- **Risks:** Naming does not match the Meson `ui -> png` pattern, so this may be manually captured and easier to drift/stale.

### `sources/desktop/gtk/docs/reference/gtk/images/media-controls-dark.png`
- **Purpose:** Dark-theme screenshot artifact for “Media Controls”.
- **Important config/symbols:** PNG output (280x120 class-sized docs image family).
- **Dependencies/integration:** Generated from `media-controls.ui` via `gtk4-builder-tool screenshot` with `GTK_THEME=Default-dark` (per `meson.build`).
- **Risks:** Theme/render differences across environments can produce visual diffs.

### `sources/desktop/gtk/docs/reference/gtk/images/media-controls.png`
- **Purpose:** Light-theme screenshot for “Media Controls”.
- **Dependencies/integration:** Generated from `media-controls.ui` + `style.css`.
- **Risks:** Must stay in sync with `.ui`; binary diffs are hard to review semantically.
- **Study note:** Compare directly with `media-controls-dark.png` to verify dark/light parity.

### `sources/desktop/gtk/docs/reference/gtk/images/media-controls.ui`
- **Purpose:** Builder definition for the media-controls docs screenshot.
- **Important symbols/config:** `GtkWindow` undecorated/resizable=0 (`280x120`), `GtkVideo id="video"` (hidden), `GtkMediaControls` bound to video `media-stream` via `<binding><lookup ...>video</lookup>`.
- **Dependencies:** GTK Builder XML, `GtkVideo`, `GtkMediaControls`, CSS classes (`nobackground`, `shadow`, `background`, `frame`), local video file path.
- **Integration role:** Source of screenshot generation in Meson.
- **Risks:** Hardcoded absolute file URI (`/home/mclasen/.../gtk-logo.webm`) is non-portable; hidden video may mask runtime stream issues.

### `sources/desktop/gtk/docs/reference/gtk/images/menu-button-dark.png`
- **Purpose:** Dark-theme screenshot for menu button widget docs.
- **Dependencies/integration:** Generated from `menu-button.ui` with dark theme env override.
- **Risks:** Screenshot-only validation; behavior/action wiring is not exercised here.

### `sources/desktop/gtk/docs/reference/gtk/images/menu-button.png`
- **Purpose:** Light-theme screenshot for menu button docs.
- **Integration role:** Visual companion to `menu-button-dark.png`.
- **Risks:** Binary-only review; accessibility/icon regressions may be missed without UI source checks.

### `sources/desktop/gtk/docs/reference/gtk/images/menu-button.ui`
- **Purpose:** Builder source for menu button screenshot.
- **Important symbols/config:** `GtkMenuButton` with `icon-name="open-menu-symbolic"`, inline empty `GtkPopover`, centered in framed container.
- **Dependencies:** GTK Builder widgets + style classes.
- **Integration role:** Rendered by screenshot pipeline.
- **Risks:** Popover has no model/content; validates look, not real menu interactions.

### `sources/desktop/gtk/docs/reference/gtk/images/menu-dark.png`
- **Purpose:** Dark-theme screenshot for popover menu docs.
- **Dependencies/integration:** Generated from `menu.ui` in dark mode.
- **Risks:** Theme-dependent rendering churn.

### `sources/desktop/gtk/docs/reference/gtk/images/menu.png`
- **Purpose:** Light-theme screenshot for popover menu docs.
- **Integration role:** Visual pair with dark variant.
- **Risks:** Visual drift if menu model/action labels in `.ui` change without regen.

### `sources/desktop/gtk/docs/reference/gtk/images/menu.ui`
- **Purpose:** Defines a `GMenuModel` plus a `GtkPopoverMenu` for docs screenshot.
- **Important symbols/config:** `<menu id="model">` with sections/submenu/items; actions include `misc.toggle-visibility` and `text.redo`; `GtkPopoverMenu` has `autohide=0` and `menu-model=model`.
- **Dependencies:** GTK menu model/actions; host widget object (`GtkText`) containing the popover.
- **Integration role:** Source for menu screenshots.
- **Risks:** Action names may not exist in isolated screenshot context; good for visuals, weak for behavior correctness.

### `sources/desktop/gtk/docs/reference/gtk/images/menubar-dark.png`
- **Purpose:** Dark-theme screenshot of `GtkPopoverMenuBar`.
- **Dependencies/integration:** Generated from `menubar.ui` under dark theme.
- **Risks:** Cosmetic drift across theme/style changes.

### `sources/desktop/gtk/docs/reference/gtk/images/menubar.png`
- **Purpose:** Light-theme screenshot of menu bar docs sample.
- **Integration role:** Baseline visual in docs.
- **Risks:** Binary artifact; semantics reviewed via `.ui`.

### `sources/desktop/gtk/docs/reference/gtk/images/menubar.ui`
- **Purpose:** Builder source for menu bar screenshot.
- **Important symbols/config:** `menu id="model"` with `File/Edit/View` submenus; `GtkPopoverMenuBar menu-model=model`; undecorated fixed-size window and framed container.
- **Dependencies:** GTK menu model + `GtkPopoverMenuBar`.
- **Integration role:** Screenshot input listed in Meson.
- **Risks:** Static labels only; no action wiring, so interactive coverage is minimal.

### `sources/desktop/gtk/docs/reference/gtk/images/meson.build`
- **Purpose:** Build orchestration for generating docs screenshots from `.ui` files.
- **Important symbols/config:** `ui_files` array includes `media-controls.ui`, `menu.ui`, `menubar.ui`, `menu-button.ui`, `messagedialog.ui`, `multiline-text.ui`, `notebook.ui`, `overlay.ui`, etc.; `gtk4-builder-tool` used via `custom_target`.
- **Dependencies:** `gtk4-builder-tool`, `style.css`, Meson option `screenshots`.
- **Integration role:** Produces both light (`*.png`) and dark (`*-dark.png`, with `GTK_THEME=Default-dark`) image assets.
- **Risks:** Non-deterministic screenshot diffs across GTK/theme/font versions; commented-out UI files indicate known incomplete coverage.

### `sources/desktop/gtk/docs/reference/gtk/images/messagedialog-dark.png`
- **Purpose:** Dark-theme screenshot for message dialog docs.
- **Dependencies/integration:** Generated from `messagedialog.ui`.
- **Risks:** Screenshot may not reflect full runtime dialog behavior (responses, mnemonics, accessibility).

### `sources/desktop/gtk/docs/reference/gtk/images/messagedialog.png`
- **Purpose:** Light-theme message dialog screenshot.
- **Integration role:** Documentation visual output.
- **Risks:** Binary-only reviews hide small text/icon regressions.

### `sources/desktop/gtk/docs/reference/gtk/images/messagedialog.ui`
- **Purpose:** Builder definition for a message dialog sample.
- **Important symbols/config:** `GtkMessageDialog` (`280x120` default), `icon-name=edit-copy`, primary/secondary text, action button `button_ok`, `<action-widget response="ok" default="true">`.
- **Dependencies:** GTK dialog/action response mapping.
- **Integration role:** Source of screenshot generation.
- **Risks:** “Ok” casing/localization and icon choice are static; behavior of response handling is not validated in screenshot build.

### `sources/desktop/gtk/docs/reference/gtk/images/multiline-text-dark.png`
- **Purpose:** Dark-theme screenshot for multiline text sample.
- **Dependencies/integration:** Generated from `multiline-text.ui`.
- **Risks:** Cursor/selection behavior not captured visually.

### `sources/desktop/gtk/docs/reference/gtk/images/multiline-text.png`
- **Purpose:** Light-theme multiline text screenshot.
- **Integration role:** Docs visual asset.
- **Risks:** Content text formatting is static; internationalization/wrapping edge cases not shown.

### `sources/desktop/gtk/docs/reference/gtk/images/multiline-text.ui`
- **Purpose:** Builder source showing a framed `GtkTextView` with multiline content.
- **Important symbols/config:** Window fixed-size; frame margins; `GtkTextBuffer` text includes line breaks (`Multiline\nText`), `cursor-visible=0`.
- **Dependencies:** GTK text view/buffer widgets and style classes.
- **Integration role:** Screenshot input in Meson pipeline.
- **Risks:** Hidden cursor avoids caret rendering issues but may conceal focus/edit-state bugs.

### `sources/desktop/gtk/docs/reference/gtk/images/navigation-sidebar.png`
- **Purpose:** Static PNG docs asset for navigation sidebar visuals.
- **Important config/symbols:** PNG includes embedded EXIF profile block; dimensions indicate a larger screenshot-style image.
- **Dependencies/integration:** Referenced as a prebuilt image; corresponding `.ui` source is not included in this work item.
- **Risks:** Harder to regenerate/review if source UI is outside this group.

### `sources/desktop/gtk/docs/reference/gtk/images/notebook-dark.png`
- **Purpose:** Dark-theme screenshot for notebook/tabs docs sample.
- **Dependencies/integration:** Generated from `notebook.ui`.
- **Risks:** Only visual tab state captured; interaction (tab switching, keyboard nav) not covered.

### `sources/desktop/gtk/docs/reference/gtk/images/notebook.png`
- **Purpose:** Light-theme notebook screenshot.
- **Integration role:** Visual pair with dark variant.
- **Risks:** Drift if tab labels/content change without screenshot refresh.

### `sources/desktop/gtk/docs/reference/gtk/images/notebook.ui`
- **Purpose:** Builder sample for `GtkNotebook` with three pages.
- **Important symbols/config:** Undecorated fixed window; notebook styled with `frame` and `shadow`; each page is centered `GtkLabel` “Content” with tab labels “Tab”.
- **Dependencies:** GTK notebook/page/tab child structure.
- **Integration role:** Screenshot source in Meson.
- **Risks:** Repeated generic labels can hide tab-order/content mapping mistakes.

### `sources/desktop/gtk/docs/reference/gtk/images/options.png`
- **Purpose:** Small standalone PNG asset (likely toolbar/options control visual).
- **Important config/symbols:** Contains `gnome-screenshot` metadata tag; appears manually captured rather than generated from listed `.ui`.
- **Dependencies/integration:** Static docs asset.
- **Risks:** No paired builder source in this work item; regeneration path unclear.

### `sources/desktop/gtk/docs/reference/gtk/images/overlay-dark.png`
- **Purpose:** Dark-theme screenshot for overlay widget docs sample.
- **Dependencies/integration:** Generated from `overlay.ui`.
- **Risks:** Layering visuals can regress subtly with theme/CSS updates.

### `sources/desktop/gtk/docs/reference/gtk/images/overlay.png`
- **Purpose:** Light-theme overlay screenshot.
- **Integration role:** Docs visual baseline for overlay sample.
- **Risks:** Overlay placement/notification style depends on CSS class interpretation.

### `sources/desktop/gtk/docs/reference/gtk/images/overlay.ui`
- **Purpose:** Builder source demonstrating `GtkOverlay`.
- **Important symbols/config:** `GtkOverlay` with `child type="overlay"` frame (`app-notification`, top-center) labeled “Overlay”, plus main centered content label; container margins and frame styling.
- **Dependencies:** GTK overlay stacking semantics + style classes (`view`, `app-notification`, etc.).
- **Integration role:** Screenshot generation input.
- **Risks:** Overlay collision/clipping behaviors are not exercised in static screenshot mode.

### `sources/desktop/gtk/docs/reference/gtk/images/pagesetupdialog-dark.png`
- **Purpose:** Dark-theme screenshot asset for page setup dialog docs.
- **Dependencies/integration:** By naming and Meson patterns, likely generated from `pagesetupdialog.ui` (listed in `ui_files`).
- **Risks:** Corresponding `.ui` is not in this item, so behavior/config validation is indirect only.

