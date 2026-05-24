# Research: sources/desktop/plasma-desktop/emojier/app/ui/CategoryPage.qml

Source group: `group-011817-7f93d592a551`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/emojier/app/ui/CategoryPage.qml`

- **Purpose**: Main emoji browsing/search page UI. It renders a filtered emoji grid, handles keyboard/mouse/touch interactions, supports skin-tone switching and two-tone variant selection, and emits app-level signals (`copyRequested`, `addToRecentsRequested`, etc.) instead of directly performing persistence/clipboard work.
- **Important symbols/configuration**:
  - `Kirigami.ScrollablePage` root with aliases:
    - `model` → `emojiModel.sourceModel`
    - `category` → `CategoryModelFilter.category`
    - `searchText` string, `showClearHistoryButton` bool.
  - Action bar:
    - Search action with `Kirigami.SearchField` driving `emojiModel.search`.
    - Optional “Clear History” action.
    - Skin tone submenu bound to `view.model.skinTone` with exclusive `QQC2.ActionGroup` and `ctrl+1..6` shortcuts.
  - Filtering pipeline: `CategoryModelFilter { sourceModel: SearchModelFilter { ... } }`.
  - `GridView` navigation behavior:
    - `currentIndex` management during search and arrow-key traversal.
    - `Keys.onUpPressed` exits grid focus (`currentIndex = -1`) when near top row.
  - Variant flow:
    - Delegate detects `hasVariants` from `model.twoToneIndex`.
    - Variant button sets `emoji.twoToneEmojiModel.twoToneIndex` and opens `variantDialog`.
  - Context menu (`menuComponent`) supports copying character or description.
  - Accessibility hooks: `Accessible.name`, `Accessible.onPressAction`, tooltips, keyboard menu/enter support.
- **Dependencies**:
  - Qt Quick/Layouts/Controls (`QtQuick`, `QQC2`, handlers, `GridView`, `Shortcut`).
  - Kirigami (`ScrollablePage`, `Action`, `Dialog`, placeholder, units).
  - `org.kde.plasma.emoji` types/enums (`SearchModelFilter`, `CategoryModelFilter`, `SkinTone`, global `emoji` model object expected in context).
- **Integration role**:
  - Acts as reusable page managed by `Emojier.qml`.
  - Emits signals for host window to handle clipboard and recent-history side effects.
  - Relies on parent context for `emoji` object and model assignment (`EmojiModel` vs `RecentEmojiModel`).
- **Risks / edge cases**:
  - `Keys.onEscapePressed: Qt.quit()` at page level may exit app unexpectedly if focus routing changes.
  - Search fallback (`allDataRequested`) fires when no hit; this can silently broaden scope and alter expected category context.
  - Placeholder visibility condition only shows for empty recent list (`showClearHistoryButton` true), so “no matching emoji” text is defined but effectively hidden in other empty states.
  - `view.model.skinTone` assumes assigned model exposes `skinTone`; mismatched models could break skin-tone actions.
- **Study notes**:
  - Focus/keyboard forwarding is central; trace `view.Keys.forwardTo`, delegate key handlers, and search field behavior together.
  - Two interaction layers coexist in delegate (`TapHandler` + `MouseArea` + long-press handler); useful area for input-conflict testing.
  - Z-order logic around hovered/current items is intentionally custom to prevent overlap artifacts with variant button.

---

### `sources/desktop/plasma-desktop/emojier/app/ui/Emojier.qml`

- **Purpose**: Top-level application window orchestration. It wires models, navigation drawer actions, category switching, startup state, clipboard feedback, and persistence of window state.
- **Important symbols/configuration**:
  - Root `Kirigami.ApplicationWindow` with `pageStack.initialPage` set to `CategoryPage.qml`.
  - Models:
    - `EmojiModel { id: emoji }`
    - `RecentEmojiModel { id: recentEmojiModel }`
  - Helper methods:
    - `copyAndReport(text)` uses `CopyHelper.copyTextToClipboard` + passive notification.
    - `addToRecents`, `clearHistory`.
  - Primary actions:
    - `recentAction` switches page to recent model, enables clear-history mode.
    - `allAction` switches to full emoji model/category.
  - `globalDrawer`:
    - Collapsible sidebar with custom header toggle button and RTL-aware icon switching.
    - Dynamic category actions via `Instantiator` over `emoji.categories`.
    - `getIcon(category)` maps localized category labels to icon names.
  - `Connections` from current page signals to window-level handlers; includes `onAllDataRequested` fallback rebind to full emoji data.
  - Startup logic (`Component.onCompleted`):
    - Opens Recent when history exists, else All.
    - Sets `minimumHeight` via imperative binding workaround to avoid binding loop.
- **Dependencies**:
  - Qt Quick and Qt Quick Controls.
  - Kirigami windowing/drawer/actions/notifications.
  - KConfig `WindowStateSaver` for persisted window geometry/state.
  - `org.kde.plasma.emoji` model types and likely C++ helper (`CopyHelper`).
- **Integration role**:
  - Serves as composition root between UI page (`CategoryPage`) and data/services (emoji models, clipboard, recents, window config).
  - Establishes app navigation taxonomy: Recent, All, and category-specific views.
- **Risks / edge cases**:
  - `onAllDataRequested` sets `showClearHistoryButton = true` while switching to global emoji model; likely inconsistent with other “All” paths (`allAction` sets it false), potential UI-state bug.
  - Action checked state relies on `window.pageStack.get(0).title === text`; title-based state can desync on translation/content changes.
  - `Instantiator.onObjectAdded` only pushes actions; no visible cleanup path if categories change dynamically.
- **Study notes**:
  - Event flow is signal-driven: page emits semantic intents, window executes side effects.
  - Category switching is done by mutating the single live `CategoryPage` instance rather than pushing separate pages.
  - Verify `CopyHelper` and emoji model APIs in C++ backend for behavior guarantees (`includeRecent`, `categories`, `skinTone` compatibility).

