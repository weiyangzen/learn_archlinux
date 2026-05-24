# Research: sources/desktop/plasma-workspace/libnotificationmanager/kconf_update/plasma6.4-migrate-fullscreen-notifications-to-dnd.cpp

Source group: `group-012662-e6d32721eb55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/libnotificationmanager/kconf_update/CMakeLists.txt`

**Purpose**
- Defines and installs a `kconf_update` migration helper binary for Plasma 6.4 notification behavior changes.

**Important symbols / configuration**
- Target: `plasma6.4-migrate-fullscreen-notifications-to-dnd`
- Source: `plasma6.4-migrate-fullscreen-notifications-to-dnd.cpp`
- Install artifacts:
  - `.upd` metadata file to `${KDE_INSTALL_KCONFUPDATEDIR}`
  - migration executable to `${KDE_INSTALL_LIBDIR}/kconf_update_bin/`

**Dependencies**
- Links against `KF6::ConfigCore` and `Qt::Core`.

**Integration role**
- Build-system bridge that makes the migration discoverable/executable by KDE’s `kconf_update` framework during config upgrades.

**Risks**
- If install paths/macros are misconfigured, migration may compile but never run.
- Tight coupling between target name and `.upd` `Script=` value; renames can silently break execution.

**Study notes**
- This file is minimal but critical: it wires migration into packaging/runtime update flow, not just compilation.

---

### FILE: `sources/desktop/plasma-workspace/libnotificationmanager/kconf_update/plasma6.4-migrate-fullscreen-notifications-to-dnd.cpp`

**Purpose**
- One-shot config migration for `plasmanotifyrc`:
  - Legacy option: `Notifications/NormalAlwaysOnTop`
  - New model: `DoNotDisturb/WhenFullscreen`
- Preserves user intent when upgrading to Plasma 6.4 semantics.

**Important symbols / configuration**
- Opens config: `KSharedConfig::openConfig("plasmanotifyrc", KConfig::SimpleConfig)`
- Reads legacy key: `notificationsGroup.readEntry("NormalAlwaysOnTop", false)`
- Deletes legacy key: `notificationsGroup.deleteEntry("NormalAlwaysOnTop")`
- Writes new key: `dndGroup.writeEntry("WhenFullscreen", false)`
- Explicit success/failure exits and stdout/stderr diagnostics.

**Dependencies**
- KDE config APIs: `KSharedConfig`, `KConfigGroup` (`KF6::ConfigCore`)
- Qt literal helper: `QStringLiteral`
- C++ iostream for logging.

**Integration role**
- Executed by `kconf_update` as scripted migration step; transforms persisted user prefs safely and idempotently enough for upgrade runs.

**Risks**
- Migration only triggers when legacy key is `true`; other legacy states are left untouched by design.
- Deletes old key before sync; if sync fails, process reports failure, but intermediate in-memory state is irrelevant after process exit (disk integrity depends on backend write behavior).
- Assumes meaning mapping is correct: `NormalAlwaysOnTop=true` maps to `WhenFullscreen=false` (inverse semantics), which is logical but easy to misunderstand in future maintenance.

**Study notes**
- Guard clauses reduce unnecessary writes and make behavior deterministic.
- Good example of semantic migration (not raw key rename): value inversion encodes policy change.

---

### FILE: `sources/desktop/plasma-workspace/libnotificationmanager/kconf_update/plasma6.4-migrate-fullscreen-notifications-to-dnd.upd`

**Purpose**
- Registers migration with KDE `kconf_update` system.

**Important symbols / configuration**
- `Version=6`
- `Id=plasma6.4-migrate-fullscreen-notifications-to-dnd`
- `Script=plasma6.4-migrate-fullscreen-notifications-to-dnd`

**Dependencies**
- Depends on matching installed executable name from CMake target/install.
- Consumed by `kconf_update` runtime.

**Integration role**
- Declarative trigger/lookup metadata that tells update framework which script to run.

**Risks**
- Name mismatch (`Id`/`Script` vs actual binary) would cause silent migration omission.
- No inline conditions in `.upd`; all gating logic is delegated to C++ script.

**Study notes**
- Very small file, high operational importance: it is the discovery contract for the migration executable.

