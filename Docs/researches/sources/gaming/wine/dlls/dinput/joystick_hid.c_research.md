# Research: sources/gaming/wine/dlls/dinput/joystick_hid.c

Source group: `group-018741-dafb14b46b98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/dinput/joystick_hid.c`

**Purpose**
- Implements Wine DirectInput HID joystick/gamepad support, including device discovery, object enumeration, input report parsing, and PID force-feedback effect lifecycle.

**Important symbols / configuration**
- Device cache and persistence: `joystick_cache`, `cache_entry`, `hid_joystick_refresh_devices()`, registry path `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput`.
- Stable identity: `create_instance_uuid()`, `insert_cache_entry()`, `assign_joystick_ids()` (`MAX_JOY_ID=16`).
- Core runtime structs: `hid_joystick`, `hid_joystick_effect`, plus many PID report/caps structs (`pid_effect_update`, `pid_set_periodic`, etc.).
- HID↔DirectInput mapping helpers: `object_usage_to_guid()`, `effect_guid_to_usage()`, `effect_usage_to_guid()`, `object_usage_to_string()`.
- Vtables: `hid_joystick_vtbl`, `hid_joystick_effect_vtbl`.
- Force-feedback pipeline: `find_next_effect_id()`, `hid_joystick_effect_{Initialize,SetParameters,Download,Start,Stop,Unload}`.

**Dependencies**
- Windows/Wine HID stack (`HidD_*`, `HidP_*`, preparsed data/caps).
- Config Manager APIs (`CM_Get_Device_Interface_*`) and registry APIs for cache persistence.
- Internal dinput infrastructure (`dinput_device_init`, `dinput_device_init_device_format`, event queueing, object properties).

**Integration role**
- Backend for HID-class joystick/gamepad devices in `dinput`, bridging raw HID usages/reports into DirectInput object model and effect APIs.
- Handles both standard input state polling and advanced force-feedback capability detection/control.

**Risks / edge cases**
- Heavy HID descriptor variability; many `FIXME/WARN` paths for unsupported usages/odd layouts.
- Shared cache + registry synchronization relies on critical section + named mutex; race/ordering bugs would affect GUID/ID stability.
- Several behaviors are heuristic or test-derived (e.g., direction writing assumptions, some clamping rules).
- Custom force data (`GUID_CustomForce`) explicitly not implemented.
- Effect state correctness depends on device compliance with PID reports and asynchronous report timing.

**Study notes**
- Read in layers: (1) cache/discovery, (2) object enumeration, (3) read loop/state scaling, (4) FF capability extraction, (5) effect upload/start/stop.
- Track `DIEP_*` flags and `impl->modified` transitions to understand when reports are emitted.
- Pay attention to unit conversions (`set_parameter_value_us`, `set_parameter_value_angle`) and logical/physical scaling helpers.

---

### `sources/gaming/wine/dlls/dinput/keyboard.c`

**Purpose**
- Implements DirectInput system keyboard device for Wine: enumeration, event ingestion (raw input + low-level hook), DIK mapping, object enumeration, and key-state/event queue updates.

**Important symbols / configuration**
- `map_dik_code()` (scan/vkey to DIK, including JP106 remaps).
- Event path: `keyboard_handle_event()`, `dinput_keyboard_rawinput_hook()`, `dinput_keyboard_hook()`.
- Device identity: `keyboard_enum_device()` sets `GUID_SysKeyboard`, subtype from `get_keyboard_subtype()`.
- Object model: `keyboard_enum_objects()` dynamically enumerates keys via `GetKeyNameTextW`.
- Vtable: `keyboard_vtbl` (`poll`, `acquire`, `unacquire`, `enum_objects`, `get_property`).

**Dependencies**
- Win32 keyboard APIs (`GetKeyboardType`, `MapVirtualKeyW`, hook/rawinput structs).
- Internal dinput device/event APIs (`queue_event`, `dinput_device_object_index_from_id`, format init).

**Integration role**
- Provides non-HID-specific “system keyboard” path in `dinput`, feeding unified DirectInput state/event buffers.

**Risks / edge cases**
- Layout/subtype mapping is heuristic; unknown keyboard types fallback with `FIXME`.
- DIK mapping differences for legacy DirectInput versions (`version < 0x0800`).
- Hook path returns exclusive-capture indicator; behavior depends on coop level and event source consistency.

**Study notes**
- Compare rawinput vs hook code paths to see how scan codes are normalized.
- Verify object index assumptions (`DIDFT_PSHBUTTON | MAKEINSTANCE(dik)`) align with format creation.

---

### `sources/gaming/wine/dlls/dinput/mouse.c`

**Purpose**
- Implements DirectInput system mouse device in Wine: motion/buttons/wheel event handling, optional raw-input path, acquire/unacquire behavior, cursor clipping/warping logic for exclusive mode.

**Important symbols / configuration**
- `mouse` struct fields for warp behavior: `need_warp`, `last_warped`, `warp_override`, `clipped`, `org_coords`.
- Event ingestion: `dinput_mouse_rawinput_hook()` and `dinput_mouse_hook()`.
- Warp/clipping control: `warp_check()`, enum `WARP_MOUSE` (`WARP_DEFAULT`, `WARP_DISABLE`, `WARP_FORCE_ON`).
- Config key: `MouseWarpOverride` (app/global config via `get_app_key` / `get_config_key`).
- Object model: fixed 8 objects (`X/Y/Z`, 5 buttons) in `mouse_enum_objects()`.
- Vtable: `mouse_vtbl` (`poll`, `acquire`, `unacquire`, `enum_objects`).

**Dependencies**
- Win32 cursor/input APIs (`GetCursorPos`, `SetCursorPos`, `ClipCursor`, low-level hook and rawinput).
- Internal dinput event/format/property infrastructure.

**Integration role**
- System mouse provider for `dinput`, including compatibility behavior for games requiring relative input and center-warp semantics.

**Risks / edge cases**
- Warping/clipping timing is heuristic (`interval` 10ms/500ms); can affect feel, jitter, or anti-cheat-sensitive behavior.
- Raw absolute movement and virtual desktop flags have partial handling (`FIXME` paths).
- Wheel/button message filtering is game-specific workaround (comment notes FarCry crash behavior).

**Study notes**
- Validate transitions between absolute/relative formats and coop levels; this is where many regressions happen.
- Track when `org_coords` is captured/restored to reason about cursor restoration bugs.

---

### `sources/gaming/wine/dlls/dinput/resource.h`

**Purpose**
- Declares resource IDs for dinput configuration UI/dialog assets.

**Important symbols / configuration**
- Dialog ID: `IDD_CONFIGUREDEVICES`.
- Control IDs: `IDC_*` (device/action/player/object mapping controls).
- String IDs: `IDS_ACTIONCOLUMN`, `IDS_OBJECTCOLUMN`.

**Dependencies**
- `shlobj.h` and resource compiler usage elsewhere in dinput UI code.

**Integration role**
- Shared constants binding dialog templates/string tables to runtime UI logic.

**Risks / edge cases**
- ID collisions or mismatches with `.rc` resources would break control lookup/localization.

**Study notes**
- Cross-check these IDs against the corresponding `.rc` and dialog handler source when tracing UI behavior.

