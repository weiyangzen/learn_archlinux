# Research: sources/desktop/plasma-desktop/containments/desktop/plugins/folder/desktopschemehelper.cpp

Source group: `group-011775-771aa930524f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/CMakeLists.txt`
- **Purpose:** Builds the `folderplugin` QML module (`org.kde.private.desktopcontainment.folder`) and wires optional tests.
- **Important symbols/config:** `BUILD_TESTING` define, `ecm_add_qml_module(...)`, logging category `org.kde.plasma.folder` via `ecm_qt_declare_logging_category`.
- **Dependencies:** Qt (`Core`, `Qml`, `Quick`) plus KDE/Plasma libs (`KIO*`, `I18n`, `ConfigGui`, `Notifications`, `XmlGui`, `PlasmaQuick`, `Activities`).
- **Integration role:** Central build manifest binding all plugin source files into one loadable QML plugin.
- **Risks/study notes:** Link dependencies are broad; any ABI/API change in KF6/KIO/Plasma can break this module. `BUILD_TESTING` path is important for behavior guarded by test-only code.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/applauncher.cpp`
- **Purpose:** Implements URL opening from QML.
- **Important symbols/config:** `AppLauncher::openUrl(const QUrl&)` creates `KIO::OpenUrlJob` with `KNotificationJobUiDelegate`.
- **Dependencies:** `KIO/OpenUrlJob`, `KNotificationJobUiDelegate`.
- **Integration role:** QML-facing launcher helper for opening files/URLs with KDE job UX.
- **Risks/study notes:** Fire-and-forget job lifecycle; no explicit completion/error callback beyond delegate auto handling.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/applauncher.h`
- **Purpose:** Declares QML singleton launcher object.
- **Important symbols/config:** `QML_ELEMENT`, `QML_SINGLETON`, `Q_INVOKABLE openUrl`.
- **Dependencies:** Qt QObject/QML registration.
- **Integration role:** Exposes launch primitive to QML layer.
- **Risks/study notes:** Minimal API; any future permission/policy checks must be added here or caller side.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/desktopschemehelper.cpp`
- **Purpose:** Converts between absolute/file URLs and `desktop:/` scheme paths.
- **Important symbols/config:** `getDesktopUrl`, `getFileUrl`; uses `QStandardPaths::DesktopLocation`; normalizes slashes and trailing dot.
- **Dependencies:** `QUrl`, `QDir`, `QRegularExpression`, `QStandardPaths`.
- **Integration role:** Scheme bridge used where model/UI mixes local paths and virtual desktop scheme.
- **Risks/study notes:** Regex `QStringLiteral("(!:)/+")` is unusual for “not after scheme” behavior; URL normalization edge cases should be tested (remote schemes, encoded paths).

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/desktopschemehelper.h`
- **Purpose:** Declares QML singleton helper for desktop/file URL conversion.
- **Important symbols/config:** `QML_ELEMENT`, `QML_SINGLETON`, static invokables.
- **Dependencies:** Qt QObject/QML.
- **Integration role:** Global utility callable from QML/C++.
- **Risks/study notes:** Static API simplifies usage but makes mocking/testing less flexible.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/directorypicker.cpp`
- **Purpose:** Opens a folder-only file dialog and reports selected URL.
- **Important symbols/config:** Lazy `QFileDialog` creation; file mode `Directory`; `ShowDirsOnly`; emits `urlChanged`.
- **Dependencies:** Qt Widgets dialog, `KLocalizedString` for title.
- **Integration role:** QML helper for choosing a folder path.
- **Risks/study notes:** Uses widget dialog from plugin code; assumes GUI/thread context and dialog lifetime managed by `DirectoryPicker`.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/directorypicker.h`
- **Purpose:** Declares folder picker QObject with `url` property.
- **Important symbols/config:** `Q_PROPERTY(QUrl url ...)`, `Q_INVOKABLE open()`.
- **Dependencies:** Qt QObject/QUrl/QML registration.
- **Integration role:** Bridges imperative dialog interaction into QML property updates.
- **Risks/study notes:** Signal is `const`; typical Qt style but worth consistency checks with other classes.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/eventgenerator.cpp`
- **Purpose:** Synthesizes and dispatches mouse events to `QQuickItem`.
- **Important symbols/config:** `sendMouseEvent(...)`, enum-to-`QEvent::Type` switch, `QGuiApplication::sendEvent`.
- **Dependencies:** Qt GUI/Quick event classes.
- **Integration role:** Utility for scripted/indirect pointer interaction from QML.
- **Risks/study notes:** Uses local coords only (`QPointF(x,y)`); no scene/global position fields, so behavior depends on target item expectations.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/eventgenerator.h`
- **Purpose:** Declares QML element for mouse event generation.
- **Important symbols/config:** `MouseEvent` enum (`Press`, `Release`, `Move`) with `Q_ENUM`.
- **Dependencies:** Qt QObject/QML.
- **Integration role:** Exposes low-level event injection API to UI code/tests.
- **Risks/study notes:** Powerful API; misuse can bypass normal input flow and complicate debugging.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/foldermodel.cpp`
- **Purpose:** Core folder-view model/controller: listing, sorting/filtering, selection, drag-drop, actions, context menu, file ops, screen-aware desktop behavior.
- **Important symbols/config:** `FolderModel` (`QSortFilterProxyModel`), `DirLister`, `DragTracker`, roles (`IsDirRole`, `UrlRole`, etc.), filter/sort modes, KRunner singleton registration, action setup (`cut/copy/paste/trash/delete/undo/new`), screen mapping integration, drop position tracking, preview plugin management.
- **Dependencies:** Heavy Qt + KF6 stack: `KDirModel/KDirLister/KIO*`, `KFileItemActions`, `KNewFileMenu`, `KPropertiesDialog`, `Plasma::Applet/Containment/Corona`, `PlasmaActivities`, DBus, config, notifications.
- **Integration role:** Main backend for folder containment plugin and folder views; mediates between filesystem/KIO, Plasma desktop semantics, and QML UI.
- **Risks/study notes:** High-complexity state machine (dragging/listing/screen mapping/deferred moves). Watch race-sensitive paths: deferred `invokeMethod` moves, drop mime data lifetime copy, async `StatJob` cache updates, and mapping changes during screen/activity transitions.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/foldermodel.h`
- **Purpose:** Declares `FolderModel`, `DirLister`, and global `DragTracker` APIs.
- **Important symbols/config:** Large QML property surface (URL, sort/filter, previews, applet, hidden files, creating state), invokable operations (navigate, run, selection, DnD, clipboard, menu/actions), custom roles/enums/status.
- **Dependencies:** Qt model interfaces, KIO drop job types, KDE view/preview/action types, Plasma applet.
- **Integration role:** Contract between C++ backend and QML front-end for folder containment behavior.
- **Risks/study notes:** Public surface is broad; behavior coupling across many properties/signals increases regression risk when changing one subsystem.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/itemviewadapter.cpp`
- **Purpose:** Adapts QML view state into `KAbstractViewAdapter` interface for preview generator and related logic.
- **Important symbols/config:** `model()`, `iconSize()`, `visibleArea()`, custom signal wiring in `connect(Signal,...)`; `visualRect` currently stubbed.
- **Dependencies:** Qt model/palette/size; KDE `KAbstractViewAdapter`.
- **Integration role:** Bridge between folder QML view and KDE infrastructure expecting abstract view adapter.
- **Risks/study notes:** `visualRect` TODO/stub means features depending on precise item rects may be limited.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/itemviewadapter.h`
- **Purpose:** Declares QML-exposed adapter properties.
- **Important symbols/config:** `adapterView`, `adapterModel`, `adapterIconSize`, `adapterVisibleArea`.
- **Dependencies:** Qt + `KAbstractViewAdapter`.
- **Integration role:** Configurable adapter layer passed into `FolderModel::setViewAdapter`.
- **Risks/study notes:** Raw pointers (not guarded) for adapter view/model; lifetime discipline expected from caller.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/labelgenerator.cpp`
- **Purpose:** Generates display label text for current folder view based on mode and places model.
- **Important symbols/config:** `labelMode` (default/full/custom), `rtl` formatting, static shared `KFilePlacesModel`.
- **Dependencies:** `KFilePlacesModel`, `FolderModel`, `QUrl`.
- **Integration role:** UI label logic for breadcrumb-like or path/title display in folder view.
- **Risks/study notes:** Static model shared across instances; threading/lifecycle assumptions are single-GUI-thread. `m_placesConnected` exists in header but is not used in shown implementation.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/labelgenerator.h`
- **Purpose:** Declares label generator QML element.
- **Important symbols/config:** Properties `folderModel`, `rtl`, `labelMode`, `labelText`, derived `displayLabel`.
- **Dependencies:** Qt QObject + `QPointer`, forward refs.
- **Integration role:** Declarative label state adapter for QML.
- **Risks/study notes:** Depends on folder model listing signals for refresh; stale labels possible if upstream emits are missed.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/menuhelper.cpp`
- **Purpose:** Small QAction/QMenu helper utilities for QML.
- **Important symbols/config:** `iconName(QAction*)`, `setMenu(QAction*, QObject*)`.
- **Dependencies:** Qt `QAction`, `QMenu`.
- **Integration role:** Lets QML inspect icon names and attach submenu objects.
- **Risks/study notes:** `setMenu` silently no-ops on bad casts/nulls; caller must validate.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/menuhelper.h`
- **Purpose:** Declares singleton `MenuHelper`.
- **Important symbols/config:** `QML_SINGLETON`, invokable helper methods.
- **Dependencies:** Qt QObject/QML engine macros.
- **Integration role:** Shared utility callable from QML context menus/actions.
- **Risks/study notes:** Very thin abstraction; mostly convenience.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/mimetypesmodel.cpp`
- **Purpose:** Provides list/check model of all MIME types for filtering UI.
- **Important symbols/config:** Role map (`comment`, `name`, `decoration`, `checked`), `checkedTypes` property behavior.
- **Dependencies:** `QMimeDatabase`, `QAbstractListModel`.
- **Integration role:** Drives MIME filter selection for `FolderModel` filter settings.
- **Risks/study notes:** `checkedTypes()` returns `QStringList(QString())` when nothing checked (sentinel-like behavior); consumers must treat this carefully.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/mimetypesmodel.h`
- **Purpose:** Declares MIME type selection model.
- **Important symbols/config:** `checkedTypes` property and `checkedTypesChanged`.
- **Dependencies:** Qt list model, `QMimeType`.
- **Integration role:** QML model for filter dialogs/settings.
- **Risks/study notes:** Linear `indexOfType`; acceptable for moderate MIME list size but still O(n) updates per entry.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/placesmodel.cpp`
- **Purpose:** Proxy/filter model over `KFilePlacesModel`.
- **Important symbols/config:** `showDesktopEntry` toggle; `activityLinkingEnabled()` checks plugin availability.
- **Dependencies:** `KFilePlacesModel`, `KPluginMetaData`, `QStandardPaths`.
- **Integration role:** Supplies Places entries for folder selection/navigation UI.
- **Risks/study notes:** `indexForUrl` uses linear scan; `showDesktopEntry` filter compares exact writable desktop URL.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/placesmodel.h`
- **Purpose:** Declares places proxy model exposed to QML.
- **Important symbols/config:** Properties `activityLinkingEnabled` (constant), `showDesktopEntry`.
- **Dependencies:** Qt proxy model + QML macros.
- **Integration role:** Supports places list with optional desktop entry hiding.
- **Risks/study notes:** Emits `placesChanged` only on row insert/remove in constructor wiring; data changes rely on base model signals.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/positioner.cpp`
- **Purpose:** Maintains icon grid position mapping independent of source order; persists/restores across resolution/screen changes.
- **Important symbols/config:** `m_proxyToSource`/`m_sourceToProxy`, serialized `positions` header/buckets, deferred apply while listing, changed-positions tracking across resolutions, `move(...)` remap logic.
- **Dependencies:** `FolderModel`, `Plasma::Applet` config, JSON (`QJsonDocument/Object/Array`), Qt model signals.
- **Integration role:** Spatial layout engine for desktop/folder icon arrangement, including manual moves and persistence.
- **Risks/study notes:** Complex begin/end row transaction management and deferred states (`m_beginInsertRowsCalled`, `m_ignoreNextTransaction`) are regression-prone; mapping corruption here impacts selection, blank slots, and persisted layout.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/positioner.h`
- **Purpose:** Declares `Positioner` API and internal state structures for persisted grid mapping.
- **Important symbols/config:** QML properties (`enabled`, `folderModel`, `perStripe`, `optimalStripes`, `applet`), invokables (`map`, `nearestItem`, `move`, `reset`), `GridPosition/ChangedPosition`.
- **Dependencies:** Qt abstract model, Plasma applet.
- **Integration role:** Exposed model used by UI layer to render and manipulate positioned items.
- **Risks/study notes:** Public `move()` semantics depend on paired list encoding (`from,to,...`); caller contract must be strict.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/previewpluginsmodel.cpp`
- **Purpose:** Lists thumbnailer plugins and tracks selected set for previews.
- **Important symbols/config:** Uses `KIO::PreviewJob::availableThumbnailerPlugins()`, role names (`display`, `checked`), empty list meaning “default plugins”.
- **Dependencies:** `KPluginMetaData`, `KIO::PreviewJob`.
- **Integration role:** Settings model that feeds `FolderModel::setPreviewPlugins`.
- **Risks/study notes:** `checkedPlugins()` compares permutation with defaults; plugin ordering changes are tolerated.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/previewpluginsmodel.h`
- **Purpose:** Declares preview plugin selection model.
- **Important symbols/config:** `checkedPlugins` property with change signal.
- **Dependencies:** Qt list model + KDE plugin metadata.
- **Integration role:** QML-facing plugin selection UI data source.
- **Risks/study notes:** Linear plugin-id lookup during set operations.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/removeaction.cpp`
- **Purpose:** Dynamic proxy action toggling between Trash and Delete based on Shift state.
- **Important symbols/config:** `update(ShiftState)`, `proxyAction()`, event filter on key press/release, shortcut list rewriting.
- **Dependencies:** `KActionCollection`, `QGuiApplication`, `QKeyEvent`.
- **Integration role:** Improves context-menu ergonomics by matching platform delete semantics.
- **Risks/study notes:** Relies on event-filter installation/removal by caller (`FolderModel`); stale filters can cause inconsistent action state.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/removeaction.h`
- **Purpose:** Declares `RemoveAction` proxy behavior and shift-state enum.
- **Important symbols/config:** Requires `"del"` and `"trash"` actions in provided collection.
- **Dependencies:** Qt QAction, `QPointer`, KDE action collection.
- **Integration role:** Reusable action wrapper inside folder context menu/action collection.
- **Risks/study notes:** Hard dependency on action names makes refactors fragile unless kept synchronized.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/screenmapper.cpp`
- **Purpose:** Global singleton mapping item URLs to screen/activity, including persistence and disabled-screen restoration.
- **Important symbols/config:** `MAX_MAPPING_COUNT=4096`, delayed emit timer compression, transition swap logic (`addScreenTransition/processScreenTransition`), disabled-screen map serialization.
- **Dependencies:** Qt containers/timers, `Plasma::Corona` config, activities, logging category.
- **Integration role:** Core for per-screen desktop icon ownership, used by `FolderModel` filtering and positioning behavior.
- **Risks/study notes:** Capacity guard prevents exhaustion but can silently stop new mappings after threshold; persistence format is custom flat list and sensitive to corruption/order assumptions.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/screenmapper.h`
- **Purpose:** Declares `ScreenMapper` singleton API and storage structures.
- **Important symbols/config:** `MappingSignalBehavior` (Delayed/Immediate), mapping serialization APIs, shared-desktop toggle.
- **Dependencies:** Qt QObject/hash/list, Plasma corona.
- **Integration role:** Cross-view shared service for screen-aware desktop behavior.
- **Risks/study notes:** Singleton lifetime/global state complicates test isolation (there is a `cleanup()` only under `BUILD_TESTING`).

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/shortcut.cpp`
- **Purpose:** Event-filter shortcut bridge from key presses to semantic signals.
- **Important symbols/config:** Matches against `KStandardShortcut` for delete/rename/trash/create-folder.
- **Dependencies:** `KStandardShortcut`, `QKeyEvent`.
- **Integration role:** Workaround to expose standard file-action shortcuts into QML interactions.
- **Risks/study notes:** Filters only `KeyPress`; propagation is consumed (`true`) when matched, which can shadow other handlers.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/shortcut.h`
- **Purpose:** Declares `ShortCut` QML element and signals for file actions.
- **Important symbols/config:** `installAsEventFilterFor(QObject*)`, signals for delete/rename/trash/create folder.
- **Dependencies:** Qt QObject/QML.
- **Integration role:** Legacy bridge due to Qt standard key gaps noted in comments.
- **Risks/study notes:** Explicitly documented as stopgap; future Qt improvements may obsolete it.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/subdialog.cpp`
- **Purpose:** Dialog subclass with custom popup positioning within available screen geometry.
- **Important symbols/config:** `popupPosition(...)`, RTL-aware x adjustment, boundary clamping, `allowClosing` property.
- **Dependencies:** `PlasmaQuick::Dialog`, `QGuiApplication`, `QScreen`.
- **Integration role:** Used for submenus/popups in folder UI with better placement than defaults.
- **Risks/study notes:** Position logic uses item/window mapping and primary-screen fallback; multi-screen edge cases depend on correct global position detection.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/subdialog.h`
- **Purpose:** Declares `SubDialog` QML element.
- **Important symbols/config:** `allowClosing` property, override of `popupPosition`.
- **Dependencies:** PlasmaQuick dialog base.
- **Integration role:** Configurable popup component for containment UI.
- **Risks/study notes:** `allowClosing` is state only in this class snippet; behavior enforcement likely in inherited/dialog usage paths.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/types.h`
- **Purpose:** Registers `KIO::DropJob` as a QML-usable foreign type.
- **Important symbols/config:** `DropJobForeign` with `Q_GADGET`, `QML_ANONYMOUS`, `QML_FOREIGN(KIO::DropJob)`.
- **Dependencies:** `QQmlEngine`, `KIO/DropJob`.
- **Integration role:** Enables passing drop jobs through QML signal/property boundaries.
- **Risks/study notes:** Type-exposure shim only; lifecycle/ownership of actual job objects remains external.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/viewpropertiesmenu.cpp`
- **Purpose:** Builds and manages a rich “View Properties” menu (sort, icon size, arrangement/alignment, previews, lock).
- **Important symbols/config:** Action groups for sort/icon/arrangement/alignment; localized labels; property setters mirror checked action state.
- **Dependencies:** Qt menus/actions, `KDirModel` column constants, `KLocalizedString`.
- **Integration role:** UI control surface that feeds folder view configuration/state.
- **Risks/study notes:** Accessors assume `checkedAction()` exists; constructor populates groups, so future edits must preserve at least one checked action path.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/viewpropertiesmenu.h`
- **Purpose:** Declares QML-facing menu wrapper with many bindable properties.
- **Important symbols/config:** `menu` constant property plus visibility and value properties for layout/sort/icon/lock/previews.
- **Dependencies:** Qt QObject and action classes.
- **Integration role:** Declarative API for showing and synchronizing the view-properties menu.
- **Risks/study notes:** Property-changed signals mostly emitted on visibility/enable toggles; setter behavior should stay consistent with UI expectations.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/wheelinterceptor.cpp`
- **Purpose:** Intercepts wheel events and forwards them to a destination object.
- **Important symbols/config:** `destination` property; `wheelEvent` calls `QCoreApplication::sendEvent`.
- **Dependencies:** Qt Quick item/event dispatch.
- **Integration role:** Input-routing helper when wheel focus/ownership differs from desired receiver.
- **Risks/study notes:** Direct forwarding preserves same event object; destination handling can mark/consume in non-obvious ways.

### FILE: `sources/desktop/plasma-desktop/containments/desktop/plugins/folder/wheelinterceptor.h`
- **Purpose:** Declares `WheelInterceptor` QML item.
- **Important symbols/config:** `Q_PROPERTY(QObject* destination ...)`, override `wheelEvent`.
- **Dependencies:** Qt Quick + `QPointer`.
- **Integration role:** Reusable event-routing component in QML scene graph.
- **Risks/study notes:** Destination lifetime is guarded by `QPointer`, but no fallback behavior besides drop when null.

