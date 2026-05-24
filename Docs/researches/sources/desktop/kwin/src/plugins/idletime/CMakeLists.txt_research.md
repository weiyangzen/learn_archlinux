# Research: sources/desktop/kwin/src/plugins/idletime/CMakeLists.txt

Source group: `group-011331-a01319f511f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/idletime/CMakeLists.txt`

- **Purpose**: Builds KWin’s IdleTime plugin as an object library (`KF6IdleTimeKWinPlugin`) from `poller.cpp`.
- **Important config/symbols**:
  - `idletime_plugin_SRCS`: currently only `poller.cpp`.
  - `add_library(... OBJECT ...)`: object-only target, meant to be consumed by a larger KWin build.
  - `target_compile_definitions(... QT_STATICPLUGIN)`: plugin is built for static plugin usage.
  - `target_link_libraries`: links to `KF6::IdleTime` and `kwin`.
- **Dependencies**: KDE Frameworks IdleTime internals + KWin core target.
- **Integration role**: Provides the concrete `KAbstractIdleTimePoller` backend implementation used by KWin on supported platform plugin environments.
- **Risks**:
  - Object-library + static-plugin setup can fail subtly if final link stage doesn’t include/plugin-register it.
  - Tight coupling to private IdleTime poller API and KWin internals.
- **Study notes**:
  - Track where this object target is aggregated and where static plugin metadata is discovered/registered.

---

### `sources/desktop/kwin/src/plugins/idletime/kwin.json`

- **Purpose**: Plugin metadata restricting this poller to specific platform plugin(s).
- **Important config/symbols**:
  - `"platforms": ["wayland-org.kde.kwin.qpa"]`
- **Dependencies**: Qt plugin metadata loader + matching platform key in runtime environment.
- **Integration role**: Acts as a runtime filter so this idle poller is only considered in KWin Wayland QPA context.
- **Risks**:
  - Platform string mismatch would silently prevent loading.
  - No fallback platforms listed.
- **Study notes**:
  - Verify exact platform key source and whether it is stable across KWin/Qt versions.

---

### `sources/desktop/kwin/src/plugins/idletime/poller.cpp`

- **Purpose**: Implements `KWinIdleTimePoller`, bridging KDE IdleTime polling API to KWin’s `IdleDetector` and input simulation.
- **Important symbols/behavior**:
  - `isAvailable()`/`setUpPoller()` always return `true`; `unloadPoller()` no-op.
  - `addTimeout(int)`: creates one `IdleDetector` per timeout (ms), deduplicated via `QHash<int, IdleDetector*>`.
  - Emits `timeoutReached(nextTimeout)` on detector `idle`; emits `resumingFromIdle` on detector `resumed`.
  - `catchIdleEvent()`: installs zero-duration detector to detect next resume transition once, then self-cleans.
  - `forcePollRequest()` returns `0` (effectively unsupported/no-op style value).
  - `simulateUserActivity()` delegates to `input()->simulateUserActivity()`.
- **Dependencies**:
  - `IdleDetector` (KWin idle tracking logic and inhibitor-aware mode).
  - `input()` singleton/service from KWin input stack.
  - `KAbstractIdleTimePoller` signal/slot contract.
- **Integration role**:
  - Concrete backend that lets KF6 IdleTime clients receive idle/resume notifications inside KWin/Wayland.
  - Uses `IdleDetector::OperatingMode::FollowsInhibitors`, so idle behavior respects inhibitors.
- **Risks**:
  - Timeout key type is `int` milliseconds; very large values may be edge-case sensitive.
  - `delete`/`deleteLater` mix is intentional but requires event-loop assumptions.
  - `forcePollRequest()` placeholder may surprise callers expecting active polling.
- **Study notes**:
  - Confirm IdleDetector semantics for `0ms` timeout and inhibitor interaction.
  - Check whether `resumed` can race with teardown paths (`stopCatchingIdleEvents`, object destruction).

---

### `sources/desktop/kwin/src/plugins/idletime/poller.h`

- **Purpose**: Declares plugin class `KWinIdleTimePoller` implementing private KF6 IdleTime poller interface.
- **Important symbols/configuration**:
  - Inherits `KAbstractIdleTimePoller`.
  - `Q_PLUGIN_METADATA(IID KAbstractIdleTimePoller_iid FILE "kwin.json")`.
  - `Q_INTERFACES(KAbstractIdleTimePoller)`.
  - State:
    - `IdleDetector *m_catchResumeTimeout`
    - `QHash<int, IdleDetector *> m_timeouts`
- **Dependencies**:
  - Qt meta-object/plugin system.
  - Private header `<private/kabstractidletimepoller_p.h>` (non-public API).
  - Forward-declared KWin `IdleDetector`.
- **Integration role**:
  - Registers class as an IdleTime poller plugin and defines override surface expected by IdleTime framework.
- **Risks**:
  - Uses private KF API; potential ABI/source break risk across framework upgrades.
  - Raw-pointer ownership relies on QObject parenting and explicit deletion discipline.
- **Study notes**:
  - Map lifecycle expectations from `KAbstractIdleTimePoller` (especially `catchIdleEvent`/`forcePollRequest`) to ensure behavior parity with other platform pollers.

