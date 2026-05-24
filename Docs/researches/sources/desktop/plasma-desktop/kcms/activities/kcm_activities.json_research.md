# Research: sources/desktop/plasma-desktop/kcms/activities/kcm_activities.json

Source group: `group-011863-f3dcc501196c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/kcms/activities/CMakeLists.txt`
- **Purpose**: Build definition for the Activities KCM QML module/plugin (`kcm_activities`).
- **Important symbols/config**:
  - `add_definitions(-DTRANSLATION_DOMAIN=\"kcm_activities\")`: sets i18n domain used by `i18n(...)`.
  - `kcmutils_add_qml_kcm(...)`: declares a KCM backed by QML, sources are `kcm_activities.cpp` and `activityconfig.cpp`.
  - `target_link_libraries(...)`: explicitly links Qt DBus/QML stack and KDE/Plasma activity libraries.
- **Dependencies**: Qt (`Quick`, `Core`, `Qml`, `DBus`), KF6 (`KCMUtils`, `I18n`, `GlobalAccel`, etc.), `Plasma::Activities`.
- **Integration role**: Connects this directory’s C++ backend to System Settings as a loadable KCM.
- **Risks**:
  - Missing/changed target names in KF6/Plasma packages will break build.
  - Translation domain mismatch would silently affect localized strings.
- **Study notes**: `kcmutils_add_qml_kcm` is the key macro to trace for plugin install path and QML packaging behavior.

### `sources/desktop/plasma-desktop/kcms/activities/Messages.sh`
- **Purpose**: Extract translatable strings into `kcm_activities.pot`.
- **Important symbols/config**:
  - `$EXTRACTRC` over `*.rc/*.ui/*.kcfg` into temporary `rc.cpp`.
  - `$XGETTEXT` over `*.qml/*.h/*.js/*.cpp` outputting `$podir/kcm_activities.pot`.
  - Cleanup via `rm -f rc.cpp`.
- **Dependencies**: KDE translation tooling env vars (`EXTRACTRC`, `XGETTEXT`, `podir`), `find`, shell.
- **Integration role**: Part of l10n pipeline for this KCM.
- **Risks**:
  - Relies on environment variables being set by build/l10n tooling.
  - Broad `find` patterns may pick unintended files if directory structure changes.
- **Study notes**: Useful to verify when adding new file extensions or moving strings into new source types.

### `sources/desktop/plasma-desktop/kcms/activities/activityconfig.cpp`
- **Purpose**: Runtime model/controller for editing one activity’s properties (name, description, icon, privacy, shortcut, power-inhibit flags).
- **Important symbols/config**:
  - `ActivityConfig::setActivityId()` triggers `load()` on id change.
  - `isSaveNeeded()` compares in-memory state vs persisted sources (KActivities, global shortcut, DBus privacy, powerdevil config).
  - `load()`:
    - Reads metadata from `KActivities::Info`.
    - Reads shortcut via `KGlobalAccel`.
    - Async DBus `GetValue` on `org.kde.ActivityManager.Features` for privacy (`isOTR/...` key).
    - Reads `powerdevilrc` (`Activities/<id>`: `InhibitScreenManagement`, `InhibitSuspend`).
  - `save()`:
    - Writes metadata via `KActivities::Controller`.
    - Writes shortcut using synthetic `QAction` (`ActivityManager`, `switch-to-activity-<id>`).
    - Async DBus `SetValue` for privacy.
    - Writes `powerdevilrc` inhibit entries.
  - `createActivity()` creates new activity then chains into `save()`.
- **Dependencies**: Plasma Activities API, KGlobalAccel, KConfig, Qt DBus async calls, i18n.
- **Integration role**: Backend object exposed to QML editor page for create/edit workflow.
- **Risks**:
  - DBus calls are async and mostly fire-and-forget on save; failures are not surfaced to UI.
  - `infoChanged()` emitted both before and after DBus privacy reply; UI can briefly show default privacy state.
  - `save()` does not call explicit config sync; relies on KConfig lifecycle behavior.
- **Study notes**: Privacy and inhibit settings come from different subsystems than activity metadata; this file is the cross-subsystem join point.

### `sources/desktop/plasma-desktop/kcms/activities/activityconfig.h`
- **Purpose**: QObject/QML-facing interface for `ActivityConfig`.
- **Important symbols/config**:
  - QML properties: `activityId`, `name`, `description`, `iconName`, `isPrivate`, `shortcut`, `isSaveNeeded`, `inhibitScreen`, `inhibitSleep`.
  - Public callable API: `Q_INVOKABLE void save()`.
  - Internal state mirrors persisted values (`m_savedPrivate`, `m_savedInhibitScreen`, `m_savedInhibitSleep`) for dirty-checking.
  - Holds `KActivities::Controller m_activities`.
- **Dependencies**: Qt meta-object/QML registration, Plasma Activities controller.
- **Integration role**: Contract consumed by QML editor (`ActivityEditor.qml`) for two-way UI binding.
- **Risks**:
  - `MEMBER`-based properties depend on explicit `infoChanged` emissions; missed emits cause stale UI.
  - Non-const `isSaveNeeded()` signature may limit usage patterns (though functionally fine here).
- **Study notes**: This header defines the full editable field set and indicates which settings are considered save-relevant.

### `sources/desktop/plasma-desktop/kcms/activities/kcm_activities.cpp`
- **Purpose**: Main KCM module implementation and navigation/control entry points.
- **Important symbols/config**:
  - `K_PLUGIN_CLASS_WITH_JSON(ActivitiesModule, "kcm_activities.json")`: plugin registration.
  - `qmlRegisterType<ActivityConfig>("org.kde.kcms.activities", 1, 0, "ActivityConfig")`: exposes editor backend to QML.
  - Authorization gate: `KAuthorized::authorize("plasma-desktop/add_activities")` controls create/delete capability.
  - `configureActivity(id)`: validates id exists (unless empty/new), then navigates to `ActivityEditor.qml`.
  - `load()` defers initial argument handling via `QTimer::singleShot(0, ...)` to wait for activities status readiness.
- **Dependencies**: KQuickConfigModule stack, KAuthorized, KPluginFactory, Plasma Activities, Qt timer/QML.
- **Integration role**: Bridges System Settings activation arguments and QML page stack operations.
- **Risks**:
  - Delete permission tied to `add_activities` action name; policy semantics must remain aligned.
  - `removeActivity` result is not checked; failures are silent from this layer.
- **Study notes**: Argument handling supports deep-link behavior (`newActivity` or specific activity id).

### `sources/desktop/plasma-desktop/kcms/activities/kcm_activities.h`
- **Purpose**: Interface for Activities KCM plugin class.
- **Important symbols/config**:
  - `Q_PROPERTY(bool isNewActivityAuthorized ... CONSTANT)` for UI capability gating.
  - Q_INVOKABLE actions: `configureActivity`, `newActivity`, `deleteActivity`.
  - Overrides `load()` for post-construction argument processing.
- **Dependencies**: `KQuickConfigModule`.
- **Integration role**: Declares the callable API surface used by QML/System Settings host.
- **Risks**:
  - Minimal interface-level risk; behavior risks are in implementation.
- **Study notes**: Small header, but defines all user-triggerable module actions.

### `sources/desktop/plasma-desktop/kcms/activities/kcm_activities.json`
- **Purpose**: KPlugin metadata and System Settings catalog data for the Activities module.
- **Important symbols/config**:
  - `KPlugin` block: `Name`, `Description`, `Icon`, `BugReportUrl`, extensive translations.
  - `X-DocPath`: docs location (`kcontrol/kcmactivities/index.html`).
  - `X-KDE-Keywords` (+ localized variants): search indexing terms.
  - `X-KDE-System-Settings-Parent-Category`: categorization (`applications`).
  - `X-KDE-Weight`: ordering weight (`40`).
- **Dependencies**: KDE plugin metadata loader and System Settings search/category infrastructure.
- **Integration role**: Drives discoverability, localization, and placement of the KCM in UI.
- **Risks**:
  - Metadata drift (keywords/category/doc path) can hurt discoverability without functional failures.
  - Large localized blocks are maintenance-heavy; consistency issues can accumulate.
- **Study notes**: Functional behavior is not here, but user-facing discoverability and plugin identity are entirely controlled here.

