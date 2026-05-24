# Research: sources/desktop/plasma-workspace/kcms/colors/editor/org.kde.kcolorschemeeditor.desktop

Source group: `group-012548-a4a8820b0471`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/kcms/colors/editor/CMakeLists.txt`
- **Purpose:** Builds and installs the `kcolorschemeeditor` executable and wires Qt `.ui` files into generated UI headers.
- **Important symbols/config:** `scheme_editor_SRCS`, `ki18n_wrap_ui(...)`, `target_link_libraries(...)`, install to `${KDE_INSTALL_TARGETS_DEFAULT_ARGS}` and `${KDE_INSTALL_APPDIR}`.
- **Dependencies:** Qt6 Widgets; KDE Frameworks modules (`WidgetsAddons`, `ColorScheme`, `GuiAddons`, `I18n`, `CoreAddons`, `NewStuffCore`, `WindowSystem`).
- **Integration role:** Declares all editor components (dialog, tabs, preview widgets) as one desktop utility binary.
- **Risks:** Source/UI list drift can break build; framework version/API changes can break linkage.
- **Study notes:** `*.ui` files are first-class build inputs; this file is the authoritative module boundary.

---

### `sources/desktop/plasma-workspace/kcms/colors/editor/kcolorschemeeditor.cpp`
- **Purpose:** CLI entrypoint; initializes app metadata, parses args, resolves scheme path, launches `SchemeEditorDialog`.
- **Important symbols/config:** `--overwrite`, `--attach <handle>`, positional `theme`; fallback to current scheme when lookup fails.
- **Dependencies:** `QApplication`, `QCommandLineParser`, `KAboutData`, `KWindowSystem`, `QStandardPaths`.
- **Integration role:** Connects command-line invocation and window embedding behavior to the editor dialog.
- **Risks:** `--attach` handle is passed directly; invalid handle behavior depends on window-system layer. Missing theme silently degrades to fallback (only stderr notice).
- **Study notes:** `KWindowSystem::setMainWindow(dialog.windowHandle(), attachHandle)` is key for transient embedding workflows.

---

### `sources/desktop/plasma-workspace/kcms/colors/editor/org.kde.kcolorschemeeditor.desktop`
- **Purpose:** Desktop entry metadata for launching/discoverability.
- **Important symbols/config:** `Exec=kcolorschemeeditor`, `NoDisplay=true`, `OnlyShowIn=KDE;`, `Categories=...Settings...`.
- **Dependencies:** Freedesktop desktop-entry runtime and KDE session environment.
- **Integration role:** Makes binary launchable from KDE tooling while hiding from generic app menus.
- **Risks:** `NoDisplay=true` may confuse users expecting menu visibility; translations must stay synchronized.
- **Study notes:** This is UX/distribution metadata, not runtime logic.

---

### `sources/desktop/plasma-workspace/kcms/colors/editor/preview.ui`
- **Purpose:** UI layout for common-color preview pane.
- **Important symbols/config:** Named labels for View/Selection roles (`labelView*`, `labelSelection*`), base/highlight background areas, tooltips documenting semantic role mapping.
- **Dependencies:** Qt Designer UI system; consumed by `PreviewWidget`.
- **Integration role:** Supplies the widget tree that `PreviewWidget::setPalette()` recolors dynamically.
- **Risks:** Name changes break C++ role-binding; tooltip/text semantics can drift from actual role mapping.
- **Study notes:** Label indices map directly to `KColorScheme::ForegroundRole` logic in C++.

---

### `sources/desktop/plasma-workspace/kcms/colors/editor/previewwidget.cpp`
- **Purpose:** Applies computed palette/config colors to preview UI and suppresses interaction.
- **Important symbols/config:** `setPalette(config, state)`, `copyPaletteBrush(...)`, `adjustWidgetForeground(...)`, event filter swallowing mouse/key/wheel/context events.
- **Dependencies:** `KColorScheme`, Qt palette/events, generated `ui_preview.h`.
- **Integration role:** Visual feedback engine for common/inactive/disabled previews in tabs.
- **Risks:** Recursive palette setting uses C-style cast on child widget; disabled/inactive brush copy includes acknowledged hack for Qt state limitations.
- **Study notes:** Active/Inactive/Disabled color-group normalization is explicit and central to preview fidelity.

---

### `sources/desktop/plasma-workspace/kcms/colors/editor/previewwidget.h`
- **Purpose:** Declares `PreviewWidget` API and inheritance from `Ui::preview`.
- **Important symbols/config:** `setPalette(const KSharedConfigPtr&, QPalette::ColorGroup=Active)`, `eventFilter`, `setPaletteRecursive`.
- **Dependencies:** Qt frame/palette; `KSharedConfig`; generated UI header.
- **Integration role:** Reusable custom widget embedded in multiple editor pages.
- **Risks:** Method name `setPalette` overloads `QWidget::setPalette`, so call sites must use intended signature.
- **Study notes:** Header is minimal; behavior is entirely in `.cpp`.

---

### `sources/desktop/plasma-workspace/kcms/colors/editor/scmeditorcolors.cpp`
- **Purpose:** Core color-editing logic for “Common colors” and per-colorset editing, including WM titlebar colors.
- **Important symbols/config:**  
  - `WindecoColors` reads/writes `[WM]` entries (`activeBackground`, `inactiveForeground`, etc.).  
  - `changeColor(row, color)` maps UI rows to config keys/groups.  
  - `updateColorSchemes()` rebuilds `QList<KColorScheme>` from config.  
  - `setCommonForeground/Decoration()` toggles “Varies” state.
- **Dependencies:** `KColorButton`, `KConfigGroup`, `KColorScheme`, `QColorDialog`, `QStackedWidget`.
- **Integration role:** Bridges table-based UI actions to persistent color-scheme config and live preview refresh.
- **Risks:** Heavy row-index coupling (0..25) is brittle; comments note sync requirements with upstream historical behavior; header color-set special-case changes row count dynamically.
- **Study notes:** This file is the main mapping reference for config schema (`Colors:*`, `WM`) and UI semantics.

---

### `sources/desktop/plasma-workspace/kcms/colors/editor/scmeditorcolors.h`
- **Purpose:** Declares color-tab controller, signals, and internal caches/buttons.
- **Important symbols/config:** `changed(bool)`, `WindecoColors` nested class, button lists (`m_backgroundButtons`, etc.), `m_colorKeys`.
- **Dependencies:** `KColorScheme`, `KSharedConfig`, Qt widgets, UI header.
- **Integration role:** State hub for color-tab controls and config synchronization.
- **Risks:** Multiple parallel arrays/lists require strict index consistency.
- **Study notes:** `colorSetGroupKey(int)` is the canonical mapping helper from `KColorScheme::ColorSet` to config group names.

---

### `sources/desktop/plasma-workspace/kcms/colors/editor/scmeditorcolors.ui`
- **Purpose:** Defines Colors tab UI: color-set selector, common/set tables, and two preview modes.
- **Important symbols/config:** `colorSet` combo (Common/View/Window/.../Header), `stackColors`, `stackPreview`, `commonColorTable`, `colorTable`, custom widgets `PreviewWidget` and `SetPreviewWidget`.
- **Dependencies:** Qt UI + custom widget headers.
- **Integration role:** Structural skeleton that runtime code fills with `KColorButton`s and live colors.
- **Risks:** Predefined row labels and counts must match code row-switch logic; custom widget declarations must match class names/includes.
- **Study notes:** `Common colors` is index 0; C++ frequently uses `currentIndex()-1`.

---

### `sources/desktop/plasma-workspace/kcms/colors/editor/scmeditordialog.cpp`
- **Purpose:** Top-level dialog orchestration: tab construction, dirty-state handling, reset/save/apply/close logic.
- **Important symbols/config:** `saveScheme(overwrite)`, name sanitization to filename, writable-path save to `.../color-schemes/*.colors`, unsaved-changes prompt, dynamic Inactive tab visibility.
- **Dependencies:** `KSharedConfig`, `KConfigGroup`, `KMessageBox`, `KStandardGuiItem`, Qt dialogs/IO helpers.
- **Integration role:** Central coordinator for all editor sub-tabs and persistence workflow.
- **Risks:** Filename normalization is custom and may produce unexpected collisions; recursive call in save retry path can loop if repeated user cancel/readonly paths.
- **Study notes:** Outputs saved scheme filename to stdout, likely used by caller automation.

---

### `sources/desktop/plasma-workspace/kcms/colors/editor/scmeditordialog.h`
- **Purpose:** Declares dialog API/state and slots.
- **Important symbols/config:** two constructors (path or shared config), `setShowApplyOverwriteButton`, `updateTabs(bool byUser=false)`, `m_unsavedChanges`.
- **Dependencies:** `KSharedConfig`, Qt dialog framework, generated UI.
- **Integration role:** Public control surface for startup mode (`--overwrite` behavior).
- **Risks:** `m_disableUpdates` exists but appears unused in shown implementation.
- **Study notes:** Dialog owns tab widgets and dirty-state policy.

---

### `sources/desktop/plasma-workspace/kcms/colors/editor/scmeditordialog.ui`
- **Purpose:** Base dialog layout: tab widget + button box.
- **Important symbols/config:** `QDialogButtonBox` with `Close|Reset|Apply|Save`.
- **Dependencies:** Qt UI system.
- **Integration role:** Wiring point for `on_buttonBox_clicked(...)` auto-slot in C++.
- **Risks:** Root widget class is `QWidget` while runtime class derives `QDialog`; generally works via setupUi but worth remembering when extending dialog-specific properties.
- **Study notes:** Actual tab contents are inserted dynamically in C++.

---

### `sources/desktop/plasma-workspace/kcms/colors/editor/scmeditoreffects.cpp`
- **Purpose:** Manages inactive/disabled color effects settings and preview updates.
- **Important symbols/config:** Reads/writes `ColorEffects:Inactive` / `ColorEffects:Disabled` keys (`IntensityEffect/Amount`, `ColorEffect/Amount`, `ContrastEffect/Amount`, `Color`); slider-to-config scaling formulas.
- **Dependencies:** `KConfigGroup`, Qt controls/signals, `PreviewWidget`.
- **Integration role:** Effect-tab controller feeding config and live preview.
- **Risks:** Magic scaling constants (20/40, multipliers 0.05/0.025) must stay aligned with `KColorScheme` expectations; comments call out required sync.
- **Study notes:** `m_disableUpdates` prevents write-back loops during UI population.

---

### `sources/desktop/plasma-workspace/kcms/colors/editor/scmeditoreffects.h`
- **Purpose:** Declares effect-tab controller and slots.
- **Important symbols/config:** constructor takes `QPalette::ColorGroup` to select inactive vs disabled mode; `changed(bool)` signal.
- **Dependencies:** `KSharedConfig`, Qt, UI header.
- **Integration role:** Shared implementation for two tabs (`Inactive`, `Disabled`).
- **Risks:** Unsupported palette groups are silently ignored in several methods.
- **Study notes:** Behavior branches almost entirely on `m_palette`.

---

### `sources/desktop/plasma-workspace/kcms/colors/editor/scmeditoreffects.ui`
- **Purpose:** UI for effect type/strength controls plus preview.
- **Important symbols/config:** `intensityBox/Slider`, `colorBox/Slider/Button`, `contrastBox/Slider`, embedded `PreviewWidget`.
- **Dependencies:** Qt widgets and `KColorButton`.
- **Integration role:** Input surface for config keys handled in `.cpp`.
- **Risks:** Tooltip strings say “Disabled ...” even when reused for inactive mode.
- **Study notes:** Slider ranges encode expected formula domains (max 40 for intensity/color, 20 for contrast).

---

### `sources/desktop/plasma-workspace/kcms/colors/editor/scmeditoroptions.cpp`
- **Purpose:** Handles general non-per-role options (contrast, inactive effects toggle, accent titlebars, tinting).
- **Important symbols/config:**  
  - `General`: `shadeSortColumn`, `TitlebarIsAccentColored`, `TintFactor`  
  - `KDE`: `Contrast` (legacy integer), `frameContrast` (double)  
  - `ColorEffects:Inactive`: `Enable`, `ChangeSelectionColor`
  - delayed update via single-shot `QTimer` for smoother spinbox edits.
- **Dependencies:** `KConfigGroup`, `KColorUtils`, Qt timer/widgets, `colorsapplicator.h` (for defaults/constants).
- **Integration role:** System-wide behavioral options tab connected to dialog dirty-state/update cycle.
- **Risks:** Dual-write of old/new contrast keys can diverge if downstream stops honoring one key; several settings rely on historical compatibility comments.
- **Study notes:** `updateContrastExample()` also enforces UX warning threshold (<15%).

---

### `sources/desktop/plasma-workspace/kcms/colors/editor/scmeditoroptions.h`
- **Purpose:** Declares options-tab logic and option slots.
- **Important symbols/config:** slots for each checkbox/slider/spinbox; `updateContrastExample()`; `m_spinboxUpdateTimer`.
- **Dependencies:** `KColorScheme`, `KSharedConfig`, Qt, UI header.
- **Integration role:** Interface contract between UI controls and config writes.
- **Risks:** Declares `setCommonForeground`/`setCommonDecoration` private methods not shown in `.cpp` (likely stale declarations or elsewhere), which is maintenance debt.
- **Study notes:** Emits `changed(true)` as primary integration signal.

---

### `sources/desktop/plasma-workspace/kcms/colors/editor/scmeditoroptions.ui`
- **Purpose:** UI layout for options tab and contrast preview/warning.
- **Important symbols/config:** checkboxes for inactive effects, selection behavior, sorted-column shade, accent titlebar, tint options; tint slider; contrast group with `KMessageWidget` warning.
- **Dependencies:** Qt widgets, `KMessageWidget`.
- **Integration role:** Exposes global scheme behavior toggles edited by `SchemeEditorOptions`.
- **Risks:** Warning text is static UX guidance; threshold logic is in C++ and must remain consistent.
- **Study notes:** Contrast spinbox is percentage-facing, while config stores normalized values.

---

### `sources/desktop/plasma-workspace/kcms/colors/editor/setpreview.ui`
- **Purpose:** UI for per-color-set preview (foreground/background/decorations).
- **Important symbols/config:** `labelFore*`, `labelBack*`, `widgetBack*`; tooltips describe derived backgrounds for active/link/visited/semantic states.
- **Dependencies:** Qt UI system; consumed by `SetPreviewWidget`.
- **Integration role:** Visualizes a single selected `KColorScheme::ColorSet`.
- **Risks:** Strong naming/index assumptions used by macro-based C++ assignment.
- **Study notes:** Includes two decoration indicators (`hover`, `focus`) shown via text brush changes.

---

### `sources/desktop/plasma-workspace/kcms/colors/editor/setpreviewwidget.cpp`
- **Purpose:** Applies per-colorset foreground/background/decoration colors to set preview.
- **Important symbols/config:** `setPalette(config, set)`, macros `SET_ROLE_PALETTE` and `SET_DECO_PALETTE`, `KColorScheme::adjustForeground/adjustBackground`.
- **Dependencies:** `KColorScheme`, `KSharedConfig`, generated `ui_setpreview.h`.
- **Integration role:** Live preview widget used when non-common color set is selected.
- **Risks:** Macro-heavy mapping is concise but brittle; some commented legacy code indicates earlier design leftovers.
- **Study notes:** Event filter intentionally makes preview non-interactive, matching `PreviewWidget` behavior.

---

### `sources/desktop/plasma-workspace/kcms/colors/editor/setpreviewwidget.h`
- **Purpose:** Declares `SetPreviewWidget` custom preview component.
- **Important symbols/config:** `setPalette(const KSharedConfigPtr&, KColorScheme::ColorSet)`, `eventFilter`.
- **Dependencies:** Qt frame/palette; `KColorScheme`; UI header.
- **Integration role:** Companion preview class for set-specific color editing.
- **Risks:** Declares `setPaletteRecursive` but implementation not shown/used in provided source (potential stale API).
- **Study notes:** Inherits directly from `Ui::setpreview`, same pattern as other editor widgets.

