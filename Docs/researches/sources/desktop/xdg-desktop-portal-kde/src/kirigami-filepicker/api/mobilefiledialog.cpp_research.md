# Research: sources/desktop/xdg-desktop-portal-kde/src/kirigami-filepicker/api/mobilefiledialog.cpp

Source group: `group-017737-48e2d0e902d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/xdg-desktop-portal-kde/src/kirigami-filepicker/api/mobilefiledialog.cpp`

**Purpose**
- Implements a Qt/C++ wrapper around a QML-based mobile file picker window.
- Bridges imperative C++ API calls (`setTitle`, `setFolder`, `exec`, etc.) to a QML callback object (`FileChooserQmlCallback`).

**Important Symbols / Configuration**
- `constexpr auto URI = "org.kde.kirigamifilepicker"`: QML type registration namespace.
- Constructor:
  - Registers QML types: `DirModel`, `DirModelUtils` (singleton), `FileChooserQmlCallback`, `FilePlacesModel`.
  - Initializes embedded resources via `Q_INIT_RESOURCE(filepicker)`.
  - Sets i18n context (`KLocalizedContext`, `TRANSLATION_DOMAIN`).
  - Loads `qrc:/org.kde.kirigamifilepicker/FilePickerWindow.qml`.
  - Finds root `QQuickWindow` and child callback object named `"callback"`.
  - Wires callback property-change and action signals to `MobileFileDialog` signals.
- `reset(bool reloadWindow)`:
  - Resets callback state and defaults folder to `HomeLocation`.
  - Optional UI reload via `requestReloadWindow()`.
- `setSelectExisting(bool)`:
  - Auto-title logic (`Open File` / `Save File` / `Select Folder`) unless a custom title was set.
- `exec()`:
  - Shows/activates window, clears prior results, starts local `QEventLoop`.
  - Captures accept/cancel through temporary connections, exits loop on either.
  - Hides window and returns `0` (accepted) or `1` (cancelled).

**Dependencies**
- Qt: `QQmlApplicationEngine`, `QQmlContext`, `QQuickWindow`, `QEventLoop`, `QStandardPaths`.
- KDE i18n: `KLocalizedContext`, `KLocalizedString`.
- Local models/helpers: `dirmodel`, `dirmodelutils`, `fileplacesmodel`, `filechooserqmlcallback`.
- Resource/QML dependency: `FilePickerWindow.qml` in Qt resource system.

**Integration Role**
- Acts as the API-layer controller between portal-side C++ logic and Kirigami/QML UI.
- Exposes dialog semantics similar to desktop file dialogs while using mobile-friendly UI internals.
- Emits normalized signals for higher layers and returns selection results to callers synchronously (`exec`).

**Risks / Sharp Edges**
- No null/empty guards after QML load (`rootObjects().first()`, callback lookup): malformed/missing QML can crash.
- Blocking nested event loop (`exec`) can complicate reentrancy and async integration.
- `m_customTitleSet` is not reset in `reset()`: subsequent sessions may keep “custom title mode” unexpectedly.
- `setTitle("")` intentionally ignored; callers cannot clear title once custom title is set.
- Window/icon/theme assumptions may vary across environments.

**Study Notes**
- Check `FilePickerWindow.qml` and `FileChooserQmlCallback` to confirm required object name `"callback"` and signal contract.
- Verify lifecycle expectations: single engine/window reused across multiple dialog sessions.
- Evaluate whether null-check hardening is already handled upstream.

---

### FILE: `sources/desktop/xdg-desktop-portal-kde/src/kirigami-filepicker/api/mobilefiledialog.h`

**Purpose**
- Declares `MobileFileDialog`, a QObject-based façade for configuring and running the mobile file picker.

**Important Symbols / Configuration**
- Public API mirrors dialog properties:
  - Title, multi-select, existing/new mode, name/MIME filters, folder, current file, accept label, folder-selection mode.
- `reset(bool reloadWindow)` for session reinitialization.
- `uint exec()` for synchronous run and result code.
- `QList<QUrl> results() const` returns selected URLs.
- Signals expose state-change and actions (`accepted`, `cancel`, `*Changed`).

**Dependencies**
- Qt core types: `QObject`, `QStringList`, `QUrl`, `QList`.
- Forward declarations tie to QML runtime (`QQmlApplicationEngine`, `QQuickWindow`) and callback bridge (`FileChooserQmlCallback`).

**Integration Role**
- Defines stable C++ interface consumed by higher portal/file-chooser logic.
- Encapsulates QML internals behind a property-driven API and Qt signal pattern.

**Risks / Design Notes**
- Constructor signature is `explicit MobileFileDialog(QObject *parent);` (non-defaulted parent), so callers must pass argument explicitly.
- Header-level contract does not document return-code semantics for `exec()` (implicit from cpp: `0` accept, `1` cancel).
- `m_customTitleSet` statefulness is part of hidden behavior; API users may not expect title auto-mode to persist across resets.

**Study Notes**
- Confirm call sites always provide valid parent argument.
- Trace signal usage in callers to ensure `accepted` payload (`QList<QUrl>`) is the primary success path, not just `exec()` return code.

