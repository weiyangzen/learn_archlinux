# Research: sources/desktop/plasma-desktop/solid-device-automounter/lib/AutomounterSettingsBase.kcfgc

Source group: `group-012400-c36dcecbb2e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/solid-device-automounter/lib/AutomounterSettings.cpp`

**Purpose**
- Implements runtime policy and persistence glue for automount behavior, combining global settings (`AutomounterSettingsBase`) with per-device overrides (`DeviceSettings`).

**Important symbols / logic**
- `usrRead()`: rebuilds in-memory `m_devices` from config group list (`Devices/*`), creating one `DeviceSettings` per UDI.
- `usrSave()`: saves all per-device settings; aggregates success with `&=`.
- `usrIsSaveNeeded()`: true if base settings dirty or any `DeviceSettings` dirty.
- `knownDevices()`: reads subgroup names under `Devices`.
- `shouldAutomountDevice(udi, type)`: core decision tree:
  - Per-device force flags (`mountOnLogin`/`mountOnAttach`) win first.
  - Then global mode flag for that event (`automountOnLogin` / `automountOnPlugin`) must allow.
  - If `automountUnknownDevices` is true, allow.
  - Else allow only known device or one seen mounted before.
- `setDeviceLastSeenMounted()`: lazily creates device settings; marks `isKnown=true` when mounted.
- `setDeviceInfo()`: stores latest human-readable metadata (`name`, `icon`).
- `removeDeviceGroup()`: deletes persisted per-device config group.

**Dependencies**
- Qt containers/algorithms (`QHash`, `QStringList`, `std::any_of`, `qDeleteAll`).
- KDE config API via generated base/device classes (`sharedConfig()`, `config()->group(...)`).
- Solid device metadata (`Solid::Device`).

**Integration role**
- Serves as the central policy object used by automounter service code to decide mount behavior at login/hotplug and keep device history synchronized with config.

**Risks / edge cases**
- Raw pointer ownership in `m_devices` relies on `qDeleteAll`; leaks possible if lifecycle paths bypass `usrRead`/destructor conventions.
- `ForceAutomount` exists in `DeviceSettings.kcfg` but is not referenced here; potential dead/legacy setting or logic split elsewhere.
- `saveOk &= settings->save()` executes all saves even after failure (good for best-effort), but only returns aggregate bool without error detail.
- Unknown UDI entries can accumulate unless explicitly cleaned (`removeDeviceGroup`).

**Study notes**
- Verify where `automountEnabled()` from base is enforced; this file does not gate on it directly.
- Trace call sites of `shouldAutomountDevice` to confirm final policy (especially interaction with global enable switch).

---

### FILE: `sources/desktop/plasma-desktop/solid-device-automounter/lib/AutomounterSettings.h`

**Purpose**
- Declares `AutomounterSettings`, extending generated `AutomounterSettingsBase` with per-device cache and policy helpers.

**Important symbols**
- `enum AutomountType { Login, Attach }`: event context for decisions.
- API surface:
  - Query: `hasDeviceInfo`, `deviceSettings`, `knownDevices`, `shouldAutomountDevice`.
  - Mutation: `setDeviceLastSeenMounted`, `setDeviceInfo`, `removeDeviceGroup`.
  - Save-state: `usrIsSaveNeeded`.
- Overrides: `usrRead()`, `usrSave()` integrate custom state with generated settings lifecycle.
- State: `QHash<QString, DeviceSettings*> m_devices`.

**Dependencies**
- Generated classes: `AutomounterSettingsBase`, `DeviceSettings`.
- KDE config types (`KConfigGroup`) and Solid types (`Solid::Device`).

**Integration role**
- Public facade used by higher-level automounter logic; encapsulates both generated config accessors and runtime per-device objects.

**Risks**
- Exposes raw `DeviceSettings*`; callers must not assume ownership, and null handling is required when key missing.
- No explicit destructor in header; cleanup behavior depends on base/generated/object-parenting patterns plus implementation.

**Study notes**
- Check generated `AutomounterSettingsBase` interface for full list of inherited toggles and save/read semantics.

---

### FILE: `sources/desktop/plasma-desktop/solid-device-automounter/lib/AutomounterSettingsBase.kcfg`

**Purpose**
- Declarative schema for global automounter settings stored in `kded_device_automounterrc`.

**Important configuration entries (group `General`)**
- `AutomountOnLogin` (Bool, default `false`)
- `AutomountOnPlugin` (Bool, default `false`)
- `AutomountUnknownDevices` (Bool, default `false`)
- `AutomountEnabled` (Bool, default `false`)

**Dependencies**
- KDE KConfigXT (`kcfg`) code generation pipeline.

**Integration role**
- Generates typed accessors/mutators in `AutomounterSettingsBase`; consumed by `AutomounterSettings` decision logic.

**Risks**
- All defaults false means opt-in behavior; if UI/service assumes enabled-by-default, behavior mismatch is possible.
- Naming overlap (`AutomountOnPlugin` vs attach terminology in code) requires consistent mapping across UI and logic.

**Study notes**
- Confirm how `AutomountEnabled` is enforced in runtime path; not directly checked in shown decision function.

---

### FILE: `sources/desktop/plasma-desktop/solid-device-automounter/lib/AutomounterSettingsBase.kcfgc`

**Purpose**
- KConfigXT generation directives for the global settings class.

**Important directives**
- `ClassName=AutomounterSettingsBase`
- `File=AutomounterSettingsBase.kcfg`
- `Mutators=true` (generate setters)
- `ParentInConstructor=true` (QObject parent accepted in constructor)

**Dependencies**
- KDE build tooling that processes `.kcfgc` into C++ headers/sources.

**Integration role**
- Defines shape/capabilities of the generated base class inherited by `AutomounterSettings`.

**Risks**
- Generator option changes can silently alter ABI/API surface (constructor signature, mutability).

**Study notes**
- Generated files are authoritative for method names used in C++ (`automountOnLogin()`, etc.); inspect generated output when debugging naming mismatches.

---

### FILE: `sources/desktop/plasma-desktop/solid-device-automounter/lib/DeviceSettings.kcfg`

**Purpose**
- Declarative per-device settings schema keyed by UDI, nested under `Devices/<udi>` in config.

**Important configuration structure**
- `<kcfgfile arg="true"><parameter name="udi"/></kcfgfile>`: config group path parameterized by device UDI.
- Group: `$(udi)` with `parentGroupName="Devices"`.
- Entries:
  - `name` (`LastNameSeen`, String)
  - `Icon` (String)
  - `isKnown` (`EverMounted`, Bool)
  - `mountOnAttach` (`ForceAttachAutomount`, Bool)
  - `mountOnLogin` (`ForceLoginAutomount`, Bool)
  - `LastSeenMounted` (Bool)
  - `ForceAutomount` (Bool)

**Dependencies**
- KConfigXT parameterized group generation.
- Consumer code via generated `DeviceSettings`.

**Integration role**
- Persists per-device history and per-device force overrides that refine global automount policy.

**Risks**
- Mixed casing/key styles (`name` vs `Icon`, alias keys) can confuse manual config edits.
- `ForceAutomount` appears defined but not used in shown C++ logic; potential stale schema or logic gap.

**Study notes**
- Trace whether `ForceAutomount` is consumed anywhere else; if not, candidate for cleanup or future feature hook.

---

### FILE: `sources/desktop/plasma-desktop/solid-device-automounter/lib/DeviceSettings.kcfgc`

**Purpose**
- KConfigXT generation directives for per-device settings class.

**Important directives**
- `ClassName=DeviceSettings`
- `File=DeviceSettings.kcfg`
- `Mutators=true`
- `ParentInConstructor=true`

**Dependencies**
- KDE codegen tooling.

**Integration role**
- Produces typed per-device settings object instantiated in `AutomounterSettings` with `(sharedConfig, udi, parent)` style constructor.

**Risks**
- Parameterized config constructor contract is critical; mismatch between generated signature and call sites would break runtime/device loading.

**Study notes**
- Useful to inspect generated constructor/accessor names when debugging device group path resolution under `Devices/<udi>`.

