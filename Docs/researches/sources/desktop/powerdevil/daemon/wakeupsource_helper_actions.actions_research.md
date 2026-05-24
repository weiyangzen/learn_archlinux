# Research: sources/desktop/powerdevil/daemon/wakeupsource_helper_actions.actions

Source group: `group-013218-1c5c9f305a3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/powerdevil/daemon/upowerdevice.h`

- **Purpose**: Declares a Qt `QObject` wrapper for one UPower DBus device object, exposing a cached snapshot of power properties (state/type/presence/energy/rate/time) and a `propertiesChanged()` signal.
- **Important symbols/config**:
  - `UPowerDevice(const QString &dbusObjectPath)`: binds instance to a DBus object path.
  - `enum class State { Unknown, Charging, Discharging, FullyCharged }`.
  - `enum class Type { Unknown, Battery, Ups }`.
  - Slots: `onPropertiesChanged(...)`, `updateProperties(...)` suggest DBus `PropertiesChanged` handling + map-based property decode.
- **Dependencies**: Qt Core types (`QObject`, `QString`, `QStringList`, `QVariantMap`); DBus integration is implied but implemented elsewhere.
- **Integration role**: Likely a low-level data source used by PowerDevil daemon components that need current battery/UPS status without directly parsing DBus payloads.
- **Risks/limitations**:
  - Enum coverage is intentionally partial; unhandled UPower states/types may collapse to `Unknown`.
  - Numeric cache fields default to zero; consumers must distinguish “unknown/not yet loaded” vs real zero values.
  - Threading/refresh semantics are not visible in header; stale data handling depends on `.cpp`.
- **Study notes**: Check implementation for DBus signal connection, property key names, first-load behavior, and whether `propertiesChanged()` is emitted only on effective changes.

---

### `sources/desktop/powerdevil/daemon/wakeupsource_helper_actions.actions`

- **Purpose**: KAuth/Polkit action metadata for privileged helper action `org.kde.powerdevil.wakeupsourcehelper.setwakeupcount`.
- **Important symbols/config**:
  - `[Domain]` block sets KDE translation domain metadata.
  - Action block includes localized `Name` and `Description`.
  - `Policy=yes` indicates authorization is granted by policy (no interactive elevation requirement in this file).
- **Dependencies**: KAuth + Polkit action loading; must match helper registration/action identifiers in code.
- **Integration role**: Authorizes the daemon to invoke helper logic that touches `/sys/power/*`, which requires elevated privileges on many systems.
- **Risks/limitations**:
  - Broad allow policy can increase attack surface if caller-side validation is weak.
  - Behavior depends on distro polkit setup and packaging; effective runtime policy may vary.
- **Study notes**: Verify exact action ID mapping in daemon call sites and confirm whether additional polkit rules override or constrain this default.

---

### `sources/desktop/powerdevil/daemon/wakeupsourcehelper.cpp`

- **Purpose**: Implements privileged KAuth helper action `setwakeupcount` to write Linux wakeup count, gated to `s2idle` suspend mode.
- **Important symbols/config**:
  - Sysfs paths: `"/sys/power/wakeup_count"` and `"/sys/power/mem_sleep"`.
  - `QRegularExpression uR"(\[(\w+)\])"` extracts current mem sleep mode from bracketed token.
  - `KAUTH_HELPER_MAIN("org.kde.powerdevil.wakeupsourcehelper", WakeupSourceHelper)` wires helper entry point.
- **Dependencies**: KAuth helper runtime, Qt IO (`QFile`, `QTextStream`), Linux sysfs power-management ABI.
- **Integration role**: Pre-suspend helper step to support wakeup-source diagnosis by atomically echoing current `wakeup_count` (kernel-side wakeup race detection mechanism).
- **Risks/limitations**:
  - If `/sys/power/mem_sleep` format deviates, regex parse fails and helper silently skips via success path (non-`s2idle` branch).
  - Reads `wakeup_count` as `int`; potential type-width assumptions vs kernel value range.
  - Writes raw decimal without explicit newline/seek reset; relies on sysfs handler tolerance.
  - Returns success when mode is not `s2idle`, so callers cannot tell “skipped” vs “executed.”
- **Study notes**: Confirm upstream suspend sequence expectations for `wakeup_count` writes, and verify whether caller expects/handles helper error descriptions for retry/fallback logic.

---

### `sources/desktop/powerdevil/daemon/wakeupsourcehelper.h`

- **Purpose**: Declares the KAuth helper QObject with one exposed action slot.
- **Important symbols/config**:
  - `ActionReply setwakeupcount(const QVariantMap &args);`
  - `using namespace KAuth;` at header scope simplifies symbol use but broadens namespace import.
- **Dependencies**: Qt `QObject`, KAuth `ActionReply`.
- **Integration role**: Defines helper-side contract invoked through action ID from daemon and authorized by `.actions` policy file.
- **Risks/limitations**:
  - Single-slot surface area is small (good for hardening), but argument map is currently unused in implementation, so future extension needs explicit validation.
- **Study notes**: Track ABI/API stability if more helper actions are added; keep action names, slot names, and policy IDs synchronized.

