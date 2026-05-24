# Research: sources/desktop/plasma-workspace/klipper/declarative/declarativehistorymodel.cpp

Source group: `group-012627-60e33b63ec60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/klipper/declarative/CMakeLists.txt`
- **Purpose:** Builds Klipper’s private QML module/plugin (`org.kde.plasma.private.clipboard`, version `0.1`) and bundles its C++ + QML sources.
- **Important symbols/configuration:**
  - `ecm_add_qml_module(klipperplugin ...)`
  - `CLASS_NAME KlipperPlugin`
  - `NO_GENERATE_PLUGIN_SOURCE` (plugin entry is handwritten in `klipperplugin.cpp`)
  - `ecm_target_qml_sources(... qml/*.qml)` registers shipped QML files into module metadata.
- **Dependencies:** QML imports (`QtQuick`, Kirigami, Plasma components, Prison, etc.), C++ links to `Qt::Qml` and internal `klipper` target.
- **Integration role:** Defines the packaging boundary consumed by QML runtime; ties declarative UI layer to core Klipper library.
- **Risks:** URI/version drift can break QML imports; missing dependency declarations can fail at runtime even if C++ compiles.
- **Study notes:** Verify matching `import org.kde.plasma.private.clipboard 0.1` in QML call sites and check whether all listed QML imports are actually used.

### `sources/desktop/plasma-workspace/klipper/declarative/declarativehistorymodel.cpp`
- **Purpose:** Implements QML-facing proxy model over Klipper `HistoryModel`, including starred-only filtering and convenience invokables.
- **Important symbols/configuration:**
  - Inherits `QSortFilterProxyModel`; `setSourceModel(m_model.get())`.
  - Signal bridging: proxy row changes -> `countChanged`; source row changes -> `sourceCountChanged`.
  - `m_starredCountNotifier` on bindable property auto-disables `starredOnly` when starred count becomes zero.
  - `invokeAction(uuid)` resolves row and emits `m_model->actionInvoked(m_model->m_items[row])`.
  - `filterAcceptsRow` filters via `HistoryModel::StarredRole`.
- **Dependencies:** `historymodel.h`, `historyitem.h`, Qt model/view + QProperty notifier mechanisms.
- **Integration role:** Adapter layer that exposes list state and actions to QML without exposing full backend internals.
- **Risks:** Tight coupling to `HistoryModel` internals (`m_items`, direct signal emit pattern) increases fragility if backend changes. `currentText()` reads source row 0, not proxy row 0, which may diverge from filtered view semantics.
- **Study notes:** Inspect `HistoryModel` API/visibility for `m_items` and `actionInvoked`; confirm whether `currentText` should reflect filtered or unfiltered top item.

### `sources/desktop/plasma-workspace/klipper/declarative/declarativehistorymodel.h`
- **Purpose:** Declares the QML-registered history model facade.
- **Important symbols/configuration:**
  - `QML_NAMED_ELEMENT(HistoryModel)` exposes this class to QML as `HistoryModel`.
  - Properties: `count`, `sourceCount`, `starredCount`, `currentText`, `starredOnly`.
  - Invokables: `moveToTop`, `remove`, `clearHistory`, `invokeAction`.
  - State: `std::shared_ptr<HistoryModel> m_model`, `QPropertyNotifier m_starredCountNotifier`.
- **Dependencies:** Qt QML registration macros, `QSortFilterProxyModel`, forward-declared backend `HistoryModel`.
- **Integration role:** Contract surface for declarative UI logic (bindings, commands, filtering mode).
- **Risks:** QML element name `HistoryModel` can be confused with backend C++ `HistoryModel`; clarity depends on namespace/import discipline.
- **Study notes:** Cross-check QML usage patterns for `starredOnly` toggling and whether UI expects `count` vs `sourceCount`.

### `sources/desktop/plasma-workspace/klipper/declarative/klipperinterface.cpp`
- **Purpose:** Minimal implementation of a QML-callable Klipper control object.
- **Important symbols/configuration:**
  - Stores singleton `Klipper::self()` in `m_klipper`.
  - `configure()` forwards to `m_klipper->slotConfigure()`.
- **Dependencies:** `klipper.h` backend singleton.
- **Integration role:** Gives declarative UI a safe, narrow entry point for opening configuration UI.
- **Risks:** Thin wrapper means behavior/lifecycle entirely depends on `Klipper` singleton validity.
- **Study notes:** Confirm thread affinity expectations for `slotConfigure()` when called from QML.

### `sources/desktop/plasma-workspace/klipper/declarative/klipperinterface.h`
- **Purpose:** Declares QML element exposing Klipper control methods.
- **Important symbols/configuration:**
  - `QML_ELEMENT` for direct QML instantiation.
  - `Q_INVOKABLE void configure();`
- **Dependencies:** Qt object system + QML registration.
- **Integration role:** Declarative-to-imperative bridge for configuration action.
- **Risks:** Extremely small API; any future UI control needs will likely expand this surface.
- **Study notes:** Track whether multiple interface instances are created in QML and if that has side effects.

### `sources/desktop/plasma-workspace/klipper/declarative/klipperplugin.cpp`
- **Purpose:** Defines the QQml extension plugin class and engine initialization hook.
- **Important symbols/configuration:**
  - `KlipperPlugin : QQmlEngineExtensionPlugin`
  - `Q_PLUGIN_METADATA(IID QQmlExtensionInterface_iid)`
  - Constructor references `qml_register_types_org_kde_plasma_private_clipboard` to force type registration linkage.
  - `initializeEngine` registers image provider name `klipperpreview`.
- **Dependencies:** Qt QML plugin infrastructure, `PreviewImageProvider`.
- **Integration role:** Runtime entry point that wires generated/manual type registration and image provider into QML engine.
- **Risks:** If provider key changes, QML `image://klipperpreview/...` URLs break. Registration function name is generated/convention-based, so build-system mismatch can break loading.
- **Study notes:** Verify actual QML uses of `image://klipperpreview` and plugin load diagnostics in Plasma logs.

### `sources/desktop/plasma-workspace/klipper/declarative/previewimageprovider.cpp`
- **Purpose:** Implements async image provider for clipboard item previews (file previews or MIME icons fallback).
- **Important symbols/configuration:**
  - `AsyncPreviewImageResponse : QQuickImageResponse`
  - Fallback icon path: `QIcon::fromTheme(item.currentMimeType().iconName())`
  - Rejects remote/slow sources (`!url.isValid() || fileItem.isSlow()`).
  - Uses `KIO::filePreview(...)`, `setIgnoreMaximumSize(true)`, connects `gotPreview` and `failed`.
  - `finished()` emitted after `saveImage`.
- **Dependencies:** Qt Quick image provider APIs, KDE `KFileItem`, `KIO::PreviewJob`.
- **Integration role:** Supplies thumbnails to QML image requests without blocking UI thread.
- **Risks:** Remote items intentionally not previewed (UX tradeoff). `requestedSize` handling differs between fallback (defaults 128x128 when invalid) and preview job path. Preview job lifecycle/error behavior depends on KIO.
- **Study notes:** Review consumers for expected size behavior; verify whether caching is needed or provided upstream by QML engine.

### `sources/desktop/plasma-workspace/klipper/declarative/previewimageprovider.h`
- **Purpose:** Declares the async image provider class exposed to plugin initialization.
- **Important symbols/configuration:**
  - `class PreviewImageProvider : public QQuickAsyncImageProvider`
  - Overrides `requestImageResponse(const QString &id, const QSize &requestedSize)`.
- **Dependencies:** Qt Quick async image provider interface.
- **Integration role:** Factory entry used by `QQmlEngine::addImageProvider`.
- **Risks:** None in header alone; behavior risk is concentrated in response implementation.
- **Study notes:** Confirm provider ownership/lifetime semantics rely on engine-managed cleanup (standard for `addImageProvider`).

