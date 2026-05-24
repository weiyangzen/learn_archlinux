# Research: sources/desktop/plasma-workspace/klipper/declarative/qml/ClipboardItemDelegate.qml

Source group: `group-012628-cdc1be022227`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `BarcodePage.qml`
- **Purpose:** Dedicated page to render a clipboard item as a barcode (currently QR), with copy and drag support.
- **Important symbols/config:**
  - `required`: `expanded`, `stack`, `barcodeType`, `showHeader`.
  - `valid`/`fit` gate rendering and actions based on `Prison.Barcode` implicit size vs available space.
  - `copyAction` alias exposes header copy action externally.
  - Escape key pops current `StackView` item.
  - Uses `grabToImage()` both for copy-to-clipboard and drag mime payload.
- **Dependencies:** Qt Quick/Layouts/Templates, Kirigami, Plasma components/extras, `KQuickControlsAddons.Clipboard`, `org.kde.prison`.
- **Integration role:** Pushed from `ClipboardMenu.onBarcode`; displayed via popup stack in `KlipperPopup`.
- **Risks:**
  - `required property string barcodeType` is passed in but `Prison.Barcode.barcodeType` is hardcoded to `QRCode`, so configurability is not actually used.
  - Async `grabToImage()` could fail silently; no explicit error branch.
  - Visibility workaround (`opacity` instead of `visible`) is intentional but can complicate hit-testing assumptions.
- **Study notes:** Good example of keyboard escape semantics + size-adaptive fallback (`PlaceholderMessage`) for constrained popup UIs.

---

### `ClipboardItemDelegate.qml`
- **Purpose:** Base delegate for one clipboard history row; handles selection, keyboard navigation, hover highlight, drag state, and action buttons.
- **Important symbols/config:**
  - Required model-facing props: `model`, `uuid`, `type`, `decoration`, `imageSize`, `index`, `listMargins`.
  - Signals (`itemSelected/remove/edit/barcode/triggerAction`) proxy to parent `ClipboardMenu`.
  - `shouldUseOverflowButton` switches between inline actions and expandable action panel for touch/tablet mode.
  - Height dynamically expands when overflow action panel is opened; animated with `SmoothedAnimation`.
  - `OpacityMask` and gradient fade avoid text clashing with trailing tool buttons.
- **Dependencies:** Plasma/Kirigami UI components, `Qt5Compat.GraphicalEffects` (`OpacityMask`), `DelegateToolButtons`.
- **Integration role:** Parent class for `TextItemDelegate`, `ImageItemDelegate`, `UrlItemDelegate`; central interaction contract for all item types.
- **Risks:**
  - Heavy per-delegate behavior (masking, loaders, animations) can impact large-list performance.
  - Multiple casts like `(ListView.view.parent as ClipboardMenu)` are coupling points.
  - Logic depends on pooled item reset (`onPooled`) to prevent stale expanded state.
- **Study notes:** Key place for accessibility/keyboard behavior and cross-input-mode (mouse/touch/keyboard) consistency.

---

### `ClipboardMenu.qml`
- **Purpose:** Main clipboard history view with search/filter, tabbed “All vs Starred”, list delegates, and page navigation to edit/barcode views.
- **Important symbols/config:**
  - Required props: `expanded`, `dialogItem`, `model`, `showsClearHistoryButton`, `barcodeType`.
  - `KSortFilterProxyModel` filters by `display` role using `RegExp(filter.text, "i")`.
  - Global key handling includes filter forwarding, Home/End, PgUp/PgDn, Ctrl+PgUp/PgDn tab switching, Alt+1/2 tab shortcuts.
  - `DelegateChooser` maps string `"type"` values (`"2"`, `"4"`, `"8"`) to text/image/url delegates.
  - Exposes hidden star button metrics to delegates to avoid per-row metric widgets.
- **Dependencies:** Plasma extras/components, Kirigami, `org.kde.kitemmodels`, `Qt.labs.qmlmodels`/`QtQml.Models`, `Private.HistoryModel` API surface.
- **Integration role:** `KlipperPopup` stack initial page; routes item actions to model operations and pushes `EditPage`/`BarcodePage`.
- **Risks:**
  - Type matching uses magic string role values (`"2"`, `"4"`, `"8"`), explicitly marked TODO.
  - `RegExp(filter.text, "i")` may behave unexpectedly with unescaped regex metacharacters in user input.
  - Keyboard event routing is complex; regressions likely if shortcuts are modified without tests.
- **Study notes:** This file defines most UX behavior and should be primary target for interaction/regression testing.

---

### `DelegateToolButtons.qml`
- **Purpose:** Defines and renders per-item action buttons (invoke action, QR, edit, remove, star toggle) in row or overflow-column mode.
- **Important symbols/config:**
  - `ButtonRole` enum and `buttonDefinitions` model drive declarative button rendering.
  - `textItemType = 2` gates QR/edit visibility to text entries.
  - `trigger(actionRole)` maps button role to delegate signal/action.
  - `defaultButton` used for keyboard navigation handoff.
- **Dependencies:** Kirigami units/theme, Plasma `ToolButton`, host `ClipboardItemDelegate`.
- **Integration role:** Loaded by `ClipboardItemDelegate` as trailing action area.
- **Risks:**
  - Another hardcoded enum value mirror (`2`) tied to C++ history item type contract.
  - Depends on dynamic `menuItem.model` shape (`starred` mutability).
- **Study notes:** Good pattern for data-driven toolbutton composition; centralize future action additions here.

---

### `EditPage.qml`
- **Purpose:** Stack page for editing text clipboard entries and saving back into history.
- **Important symbols/config:**
  - Required: `dialogItem`, `historyModel`, `modelData`.
  - `saveAndExit()` updates `modelData.display`, moves item to top, pops page, resets list index to 0.
  - Enter/Return saves (unless Shift held); `StandardKey.Save` shortcut also saves.
  - Focus is explicitly set when page becomes active.
- **Dependencies:** Plasma components/extras, Kirigami, Qt Templates `StackView`, `Private.HistoryModel`.
- **Integration role:** Pushed by `ClipboardMenu.onEdit`.
- **Risks:**
  - Save enable condition uses `textArea.canUndo`; this couples “has undo history” with “is saveable”, which may not always match semantic “changed”.
  - Direct mutation of `modelData.display` assumes writable model role object semantics.
- **Study notes:** Short file; behavior mostly around input ergonomics and focus/stack transitions.

---

### `ImageItemDelegate.qml`
- **Purpose:** Specialized delegate body for image clipboard items with scaled preview and URI drag payload.
- **Important symbols/config:**
  - Inherits `ClipboardItemDelegate`.
  - `Drag.mimeData` exports `"text/uri-list"` from `previewImage.source`.
  - Preview size keeps aspect ratio and caps thumbnail height to a small grid-based max.
- **Dependencies:** Kirigami units; base delegate drag handler.
- **Integration role:** Selected by `ClipboardMenu` delegate chooser for type `"4"`.
- **Risks:**
  - Drag payload uses image source URL, not raw image bytes; depends on URI validity/consumer support.
  - `cache: false` may increase repeated rendering cost.
- **Study notes:** Minimal specialization; most behavior inherited from base delegate.

---

### `KlipperPopup.qml`
- **Purpose:** Top-level popup representation that owns stack navigation and clipboard model instance.
- **Important symbols/config:**
  - Exposes `requestHidePopup` signal and binds `header` to `stack.currentItem.header`.
  - Utility methods: `editClipboardContent(index)`, `showBarcode(index)`, `updateContentSize(screenSize)`.
  - `Connections` on window visibility resets list position/current index when popup hides.
  - Initializes `Private.HistoryModel` and loads `Private.ClipboardMenu` as stack initial item.
- **Dependencies:** Plasma `Representation`, Kirigami sizing units, Qt Quick Controls `StackView`, private clipboard QML types.
- **Integration role:** Root declarative entry for Klipper popup UI composition and view transitions.
- **Risks:**
  - Assumes `stack.initialItem` and nested casts are always valid during visibility changes.
  - Size heuristics (`screen/4`, `screen/2`, grid caps) may need tuning across DPI/form factors.
- **Study notes:** Useful index-based API surface for external triggers (e.g., shortcuts invoking edit/QR on current selection).

---

### `TextItemDelegate.qml`
- **Purpose:** Specialized delegate for text entries with safe preview formatting and whitespace visualization.
- **Important symbols/config:**
  - Escapes HTML entities before styling to avoid rendering raw markup.
  - Highlights leading/trailing whitespace with visible glyphs (`␣`, `⇥`, `↵`) and highlight color.
  - Truncates preview to first 100 chars and allows up to 3 lines.
  - Drag payload exports `"text/plain"` full model display.
- **Dependencies:** Plasma label, Kirigami theme/colors, base delegate behavior.
- **Integration role:** Delegate for type `"2"` entries.
- **Risks:**
  - Styled text transformation may diverge from exact raw content perception (intentional but UX-sensitive).
  - Uses Unicode control symbols; ensure font fallback/rendering consistency.
- **Study notes:** Strong privacy/safety detail: explicit HTML escaping before injecting styled tags.

---

### `UrlItemDelegate.qml`
- **Purpose:** Specialized delegate for URL-list entries with horizontal thumbnail previews and overflow count.
- **Important symbols/config:**
  - Splits `model.display` by spaces to derive URLs and drag `"text/uri-list"` payload.
  - `maximumNumberOfPreviews` derived from delegate width.
  - Loads thumbnails via `image://klipperpreview/<url>` provider.
  - Shows `+N` indicator for additional URLs not previewed.
- **Dependencies:** Plasma label, Kirigami, `Private` image provider.
- **Integration role:** Delegate for type `"8"` entries.
- **Risks:**
  - Space-splitting URLs is simplistic; fails for edge cases with encoded/quoted separators.
  - `decodeURIComponent` on filename segment can throw if malformed encoding (no guard shown).
  - Thumbnail provider latency/failure behavior not surfaced to user.
- **Study notes:** Integrates QML image provider pattern; review provider-side sanitization and caching for robustness.

