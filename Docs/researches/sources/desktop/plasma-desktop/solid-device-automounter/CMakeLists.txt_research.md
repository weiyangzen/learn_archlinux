# Research: sources/desktop/plasma-desktop/solid-device-automounter/CMakeLists.txt

Source group: `group-012397-8b988c0454dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/solid-device-automounter/CMakeLists.txt`

**Purpose**
Defines the top-level build structure for the `device_automounter` component.

**Important symbols / configuration**
- `project(device_automounter)`: declares module scope/name.
- `include_directories(${CMAKE_CURRENT_SOURCE_DIR}/lib)`: exposes headers from `lib/`.
- `set(device_automounter_lib_SRCS .../lib/AutomounterSettings.cpp)`: declares a source list variable for settings-related code.
- `add_subdirectory(kcm)` and `add_subdirectory(kded)`: splits build into config module (`kcm`) and daemon/module logic (`kded`).

**Dependencies**
- CMake build system.
- Local source layout assumptions: `lib/`, `kcm/`, `kded/`, and `lib/AutomounterSettings.cpp`.

**Integration role**
Acts as the assembly point that connects shared settings code (`lib`) with two functional subcomponents (`kcm` + `kded`), indicating a separation between configuration UI and runtime automount behavior.

**Risks / maintenance concerns**
- Uses global-style `include_directories`, which can broaden include scope unintentionally.
- `device_automounter_lib_SRCS` is declared here but actual consumption is not shown in this file; if not used downstream, settings source could be orphaned.
- Build depends on subdirectory presence/consistency.

**Study notes**
- Follow into `kcm/CMakeLists.txt` and `kded/CMakeLists.txt` to verify where `device_automounter_lib_SRCS` is linked.
- Confirm whether settings code is shared by both submodules or duplicated.


### FILE: `sources/desktop/plasma-desktop/solid-device-automounter/SETTINGS`

**Purpose**
Documents the runtime config keys in `kded_device_automounterrc` and their behavioral effects.

**Important symbols / configuration**
- `General/AutomountEnabled`: global enable/disable gate.
- `General/AutomountOnPlugin`: allows mount attempts on device insertion.
- `General/AutomountOnLogin`: allows mount attempts when module loads.
- `General/AutomountUnknownDevices`: broad override to mount all devices regardless of other conditions.
- `Devices/<dev>/EverMounted`: marks device as “known”.
- `Devices/<dev>/LastSeenMounted`: persists mounted state across sessions; used for remount-on-load behavior.
- `Devices/<dev>/ForceAutomount`: per-device hard override, even over global disable (`AutomountEnabled`).

**Dependencies**
- A config backend reading `kded_device_automounterrc` (exact implementation not shown here).
- Device identity keying via `Devices/<dev>/...` entries.

**Integration role**
Provides the policy contract likely consumed by the `kded` runtime and configured via `kcm`; defines precedence and persistence model for automount decisions.

**Risks / behavioral edge cases**
- Override complexity: global disable vs per-device force vs unknown-device policy can cause non-obvious outcomes.
- Persistent flags (`LastSeenMounted`, `EverMounted`) can create surprising remount behavior across sessions.
- Device identity stability (`<dev>` mapping) is critical; mismatches can break “known device” semantics.
- `AutomountUnknownDevices` may weaken safety expectations by mounting broadly.

**Study notes**
- Derive and document explicit precedence order from implementation (not just prose) to avoid ambiguity.
- Build a decision table for combinations of:
  - global enable/disable,
  - unknown-device mode,
  - on-plugin/on-login triggers,
  - per-device force/remount flags.
- Validate lifecycle transitions for first-seen device -> mounted -> known -> subsequent session remount behavior.

