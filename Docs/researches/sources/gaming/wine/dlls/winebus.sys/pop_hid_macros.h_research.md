# Research: sources/gaming/wine/dlls/winebus.sys/pop_hid_macros.h

Source group: `group-019722-36a5a0b879f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/winebus.sys/Makefile.in`
- **Purpose:** Build definition for `winebus.sys` (native subsystem driver) plus Unix-side companion `winebus.so`.
- **Important symbols/configuration:** `MODULE=winebus.sys`, `UNIXLIB=winebus.so`, `IMPORTS=ntoskrnl hidparse`, `EXTRADLLFLAGS=-Wl,--subsystem,native`.
- **Dependencies:** Optional platform libs via `$(IOKIT_LIBS) $(UDEV_LIBS) $(SDL2_LIBS-ish via CFLAGS)` and threading/inotify.
- **Integration role:** Pulls in three backend buses (`bus_iohid.c`, `bus_sdl.c`, `bus_udev.c`) plus shared HID logic (`hid.c`) and entrypoints (`main.c`, `unixlib.c`).
- **Risks:** Build/runtime capability depends on detected platform headers/libs; missing deps compile stubbed paths instead of full support.
- **Study notes:** This file is the feature matrix root: backend availability is compile-time gated here and in per-file `#ifdef`s.

### `sources/gaming/wine/dlls/winebus.sys/bus_iohid.c`
- **Purpose:** macOS IOHID backend for gamepad/joystick discovery, hotplug, and report IO.
- **Important symbols/configuration:** `iohid_bus_init/wait/stop`, `handle_DeviceMatchingCallback`, `handle_RemovalCallback`, `iohid_device_vtbl`; global `event_queue`, `device_list`, `run_loop`.
- **Dependencies:** Apple IOKit/IOHID, CoreFoundation runloop, pthread mutex, Wine bus event helpers, `raw_device_*`.
- **Integration role:** Produces `BUS_EVENT_TYPE_DEVICE_CREATED/REMOVED/INPUT_REPORT` to main bus thread; wraps IOHID reports into Wine HID flow.
- **Risks:** Intentional buffer leak on removal (commented as unsafe to free callback buffer); only joystick/gamepad usage accepted (others dropped to avoid permission dialogs); limited error recovery if device lookup fails.
- **Study notes:** Transport is mapped to Wine bus type (USB/Bluetooth). Backend is fully stubbed to `STATUS_NOT_IMPLEMENTED` when not `__APPLE__`.

### `sources/gaming/wine/dlls/winebus.sys/bus_sdl.c`
- **Purpose:** SDL2 joystick/gamecontroller backend, including haptics and PID-like force feedback translation.
- **Important symbols/configuration:** Dynamic SDL symbol table (`pSDL_*`), `sdl_bus_init/wait/stop`, `sdl_add_device`, descriptor builders (`build_joystick_report_descriptor`, `build_controller_report_descriptor`), `sdl_device_vtbl`.
- **Dependencies:** `dlopen/dlsym` SDL2 at runtime, pthread mutex, Wine HID descriptor/state helpers, environment/registry mapping (`SDL_GAMECONTROLLERCONFIG` + bus options mappings).
- **Integration role:** Normalizes SDL events into Wine HID input reports; optionally maps controllers to XInput-like gamepad layout; exposes rumble/physical effects via HID output reports.
- **Risks:** Large optional API surface with partial symbol availability; split-controller mode adds axis-offset complexity; many unsupported event paths log TODO; frequent polling for effect state can add overhead.
- **Study notes:** Haptics has layered fallback (`SDL_JoystickRumble` → `SDL_HAPTIC_LEFTRIGHT` → `SDL_HapticRumble`), and special axis/sign conversions to match XUSB/GIP expectations.

### `sources/gaming/wine/dlls/winebus.sys/bus_udev.c`
- **Purpose:** Linux backend using `udev`/`inotify` for device discovery plus `hidraw` and `evdev` data paths.
- **Important symbols/configuration:** `udev_bus_init/wait/stop`, `hidraw_device_vtbl`, `lnxev_device_vtbl`, `build_initial_deviceset_udevd/direct`, monitor/inotify event processors, shared poll loop with control pipe.
- **Dependencies:** libudev, linux `hidraw`/`input` ioctls, optional inotify, pthread synchronization/threads, Wine HID helpers.
- **Integration role:** Creates Unix devices from hidraw/input nodes, builds synthetic HID descriptors for evdev, forwards hotplug and input reports into common event queue.
- **Risks:** Many compile-time feature gates; permission races on `/dev` nodes (handled via IN_ATTRIB retries); complex fd/poll bookkeeping; haptics thread + poll loop concurrency can be fragile under rapid unplug/replug.
- **Study notes:** Device identity is reconstructed from uevent/sysfs/EVIOCG* data; gamepad heuristics and remapping logic are extensive and affect compatibility behavior.

### `sources/gaming/wine/dlls/winebus.sys/hid.c`
- **Purpose:** Shared HID descriptor construction and report/state mutation layer used by SDL/UDEV/IOHID backends.
- **Important symbols/configuration:** Descriptor builders (`hid_device_add_axes/buttons/hatswitch/gamepad/haptics/physical`), report handlers (`hid_device_set_output_report`, feature handlers), axis/button/hatswitch setters, effect-state utilities.
- **Dependencies:** HID usage constants/macros (`psh_hid_macros.h`/`pop_hid_macros.h`), Wine HID structs, backend vtables (`hid_device_vtbl`), endian helpers.
- **Integration role:** Converts backend capabilities into HID-compliant descriptors and interprets HID output/feature reports back into backend haptic/force-effect calls.
- **Risks:** Descriptor/report complexity is high; many bounds/layout assumptions; unknown output report IDs return `STATUS_NOT_IMPLEMENTED`; custom force data is explicitly unimplemented downstream.
- **Study notes:** This is the core translation boundary between Windows HID semantics and Unix backend device APIs.

### `sources/gaming/wine/dlls/winebus.sys/main.c`
- **Purpose:** `winebus.sys` driver entry, PnP/IOCTL dispatch, bus thread orchestration, and per-device lifecycle/state.
- **Important symbols/configuration:** `DriverEntry`, `driver_add_device`, `common_pnp_dispatch`, `hid_internal_dispatch`, `bus_main_thread`, `bus_options_init`; registry-driven toggles (`Enable SDL`, `DisableHidraw`, `DisableInput`, `DisableUdevd`, mapping/device overrides).
- **Dependencies:** NT kernel/WDM/HID APIs, Wine unix-call bridge (`WINE_UNIX_CALL`), backend init/wait/stop codes, HID parser APIs (`HidP_*`).
- **Integration role:** Receives backend bus events, creates/removes PDOs, fetches report descriptors from Unix side, services HIDCLASS IOCTLs, queues/delivers input reports.
- **Risks:** Multi-threaded shared device list and pending IRP state; policy layer (`is_hidraw_enabled`) can suppress discovered devices; report fixups for DualShock/DualSense BT are protocol-specific and brittle if formats change.
- **Study notes:** This file is the control plane: backend buses are producers, HIDCLASS IRPs are consumers, and `device_extension` is the state hub.

### `sources/gaming/wine/dlls/winebus.sys/pop_hid_macros.h`
- **Purpose:** Undefines all HID descriptor helper macros after use.
- **Important symbols/configuration:** `#undef` for item encoding flags/tags/macros (`USAGE`, `INPUT`, etc.).
- **Dependencies:** Pairs with `psh_hid_macros.h`.
- **Integration role:** Prevents macro namespace leakage across translation unit scope.
- **Risks:** Low; omission would risk macro collisions and subtle compile issues.
- **Study notes:** Acts like a push/pop hygiene pattern around HID descriptor DSL.

### `sources/gaming/wine/dlls/winebus.sys/psh_hid_macros.h`
- **Purpose:** Defines compact macro DSL for emitting HID report descriptor bytecode.
- **Important symbols/configuration:** Item encoders (`SHORT_ITEM_*`), main/global/local item macros (`INPUT`, `USAGE_PAGE`, `USAGE`, etc.), flag constants (`Data`, `Var`, `Abs`, ...).
- **Dependencies:** `hidusage.h` constants and HID spec item encoding rules.
- **Integration role:** Used heavily by `hid.c` to build descriptors as static byte templates.
- **Risks:** Macro misuse can silently generate invalid descriptors; compile-time-only checks.
- **Study notes:** Central abstraction that keeps descriptor generation readable versus raw byte literals.

### `sources/gaming/wine/dlls/winebus.sys/unix_private.h`
- **Purpose:** Internal ABI/types shared across Unix backend files and HID helper layer.
- **Important symbols/configuration:** `raw_device_vtbl`, `hid_device_vtbl`, `unix_device`, `hid_device_state`, `hid_haptics`, `hid_physical`, `effect_params`, bus/HID function prototypes.
- **Dependencies:** Wine list/HID headers, `unixlib.h`, WDM/HID types.
- **Integration role:** Defines contracts between backend implementations (`bus_*`) and common logic (`hid.c`/event queue).
- **Risks:** Struct layout and enum/report coupling are strict; mismatches can break report parsing/effect control across modules.
- **Study notes:** Best starting point to understand module boundaries and data flow before diving into backend-specific code.

