# Research: sources/desktop/plasma-workspace/applets/kicker/wheelinterceptor.cpp

Source group: `group-012447-4192a4db94b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/applets/kicker/systementry.cpp`
- **Purpose:** Implements a runnable Kicker entry for session/system actions (lock, logout, suspend, reboot, etc.) and maps action state to UI metadata plus execution.
- **Important symbols/configuration:** `SystemEntry::Action`; static lifetime management via `s_instanceCount` + `s_sessionManagement`; `refresh()` computes `m_valid`; `run()` dispatches to `SessionManagement`.
- **Dependencies:** Qt object/signal system; KDE i18n (`i18n`, `i18nc`); `SessionManagement` API for capability checks and action requests.
- **Integration role:** Per-action object used by `SystemModel`; provides roles (`name`, `iconName`, `description`, `group`, `id`) and validity for menu rendering/disable state.
- **Risks:** `refresh()` repeatedly calls `connect(...)` without `Qt::UniqueConnection`, so duplicate signal-slot connections can accumulate. Some includes appear unused (`QDBus*`, `KAuthorized`, `KConfigGroup`, `KSharedConfig`), suggesting stale dependencies.
- **Study notes:** Validity is capability-driven, so action availability is dynamic; static shared `SessionManagement` avoids per-entry backend duplication.

### `sources/desktop/plasma-workspace/applets/kicker/systementry.h`
- **Purpose:** Declares `SystemEntry` as `QObject + AbstractEntry` representing a single runnable system action.
- **Important symbols/configuration:** `enum Action`; overriden entry interface (`type`, `isValid`, `icon`, `name`, `group`, `description`, `id`, `run`); signals `isValidChanged` and `sessionManagementStateChanged`.
- **Dependencies:** `AbstractEntry` contract and Qt meta-object system (`Q_OBJECT`, slots/signals).
- **Integration role:** Type consumed by `SystemModel` to populate row data and trigger action execution.
- **Risks:** Shared static `SessionManagement*` couples all instances and requires careful lifecycle correctness.
- **Study notes:** `RunnableType` hardcodes this entry as executable, not hierarchical/content-only.

### `sources/desktop/plasma-workspace/applets/kicker/systemmodel.cpp`
- **Purpose:** Model layer exposing available `SystemEntry` rows to QML/views.
- **Important symbols/configuration:** `m_entries` (currently valid actions), `m_invalidEntries` (kept alive invalid actions), `populate()`, `trigger()`, `data()` role mapping.
- **Dependencies:** `AbstractModel` role conventions (`Kicker::*Role`), `SystemEntry`, `SimpleFavoritesModel`, Qt model-reset APIs.
- **Integration role:** Converts entry metadata into model roles; refreshes on entry validity changes; emits session-management-related updates upward.
- **Risks:** `trigger()` returns `true` for in-range rows even if `run()` returns `false` (possible mismatch between reported and actual execution). Includes like `QStandardPaths`/`KDirWatch` are not used in this unit.
- **Study notes:** Keeping invalid entries in `m_invalidEntries` is intentional so they can emit `isValidChanged` and cause repopulation when capabilities change.

### `sources/desktop/plasma-workspace/applets/kicker/systemmodel.h`
- **Purpose:** Declares `SystemModel` as a QML-exposed `AbstractModel` for system actions.
- **Important symbols/configuration:** `QML_ELEMENT`; overrides `description`, `data`, `rowCount`, `trigger`, `refresh`; private `populate()`.
- **Dependencies:** `AbstractModel` and `SystemEntry`.
- **Integration role:** Bridge between backend session-action availability and frontend launcher UI.
- **Risks:** Dual-list ownership (`m_entries`, `m_invalidEntries`) requires strict deletion discipline, handled in current implementation.
- **Study notes:** `refresh()` is slot-based, enabling reactive rebuilding from entry-level signals.

### `sources/desktop/plasma-workspace/applets/kicker/systemsettings.cpp`
- **Purpose:** Small helper object returning user pictures directory path.
- **Important symbols/configuration:** `picturesLocation()` picks first `PicturesLocation`, falls back to first `HomeLocation`.
- **Dependencies:** `QStandardPaths`.
- **Integration role:** QML utility for default path selection in UI flows needing a pictures directory.
- **Risks:** Chooses first path only; multi-path environments are not exposed.
- **Study notes:** Fallback logic relies on Qt guarantee that `HomeLocation` is non-empty.

### `sources/desktop/plasma-workspace/applets/kicker/systemsettings.h`
- **Purpose:** Declares QML-exposed `SystemSettings` utility.
- **Important symbols/configuration:** `QML_ELEMENT`; `Q_INVOKABLE QString picturesLocation() const`.
- **Dependencies:** Qt object system + QML registration.
- **Integration role:** Lightweight service object callable from QML.
- **Risks:** Minimal; interface is intentionally narrow.
- **Study notes:** No mutable state, mostly a stateless adapter over `QStandardPaths`.

### `sources/desktop/plasma-workspace/applets/kicker/wheelinterceptor.cpp`
- **Purpose:** Intercepts wheel events on a `QQuickItem`, forwards to a destination item, and emits wheel delta signal.
- **Important symbols/configuration:** `destination` property backing field `QPointer<QQuickItem> m_destination`; `wheelEvent`; `findWheelArea()` heuristic.
- **Dependencies:** Qt Quick input/event APIs (`QWheelEvent`, `QCoreApplication::sendEvent`).
- **Integration role:** Input-routing helper for QML components (notably scroll/flick contexts).
- **Risks:** `sendEvent` to an unsafe/self destination could recurse; `findWheelArea()` uses fragile z-order heuristic (`z() >= -1`) tied to internal `ScrollView` behavior.
- **Study notes:** Emits `wheelMoved` regardless of destination, allowing external observers even when forwarding is absent.

### `sources/desktop/plasma-workspace/applets/kicker/wheelinterceptor.h`
- **Purpose:** Declares QML-usable wheel event forwarding item.
- **Important symbols/configuration:** `Q_PROPERTY destination`; `Q_INVOKABLE findWheelArea`; signal `wheelMoved(QPoint delta)`.
- **Dependencies:** `QQuickItem`, `QPointer`, Qt meta-object/QML exposure.
- **Integration role:** Declarative wiring point in QML for wheel redirection patterns.
- **Risks:** Public `destination` setter permits misconfiguration (e.g., cyclic forwarding).
- **Study notes:** `QPointer` protects against dangling destination pointers after object deletion.

### `sources/desktop/plasma-workspace/applets/kicker/windowsystem.cpp`
- **Purpose:** Provides window-activation/focus/visibility helpers for QML-facing code.
- **Important symbols/configuration:** `forceActive()`, `isActive()`, `monitorWindowFocus()`, `monitorWindowVisibility()`, `eventFilter()`, `monitoredWindowVisibilityChanged()`.
- **Dependencies:** Qt windowing (`QQuickWindow`, event filter), KDE window system libs (`KWindowSystem`, `KX11Extras`).
- **Integration role:** Abstracts platform/window operations from UI layer; emits `focusIn` and `hidden` events.
- **Risks:** `forceActive()` is X11-only (no Wayland activation path). `eventFilter()` removes itself after first `FocusIn`, making focus monitoring one-shot unless reinstalled.
- **Study notes:** Visibility monitoring uses `Qt::UniqueConnection` to avoid duplicate signal hookups.

### `sources/desktop/plasma-workspace/applets/kicker/windowsystem.h`
- **Purpose:** Declares QML-exposed `WindowSystem` bridge object.
- **Important symbols/configuration:** invokables for activation/state/monitoring; signals `focusIn(QQuickWindow*)` and `hidden(QQuickWindow*)`; override `eventFilter`.
- **Dependencies:** Qt object/window classes and QML registration macro usage.
- **Integration role:** Centralized utility for launcher/window behavior control from QML.
- **Risks:** API surface implies platform-specific behavior differences that callers must tolerate (especially activation semantics).
- **Study notes:** Slot `monitoredWindowVisibilityChanged` is internal glue translating Qt visibility to higher-level `hidden` signal.

