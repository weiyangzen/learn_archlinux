# Research: sources/gaming/wine/dlls/winexinput.sys/psh_hid_macros.h

Source group: `group-019769-23803a28ac07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/winexinput.sys/Makefile.in`
- **Purpose:** Build recipe for Wine’s kernel-mode-style `winexinput.sys` module.
- **Important config/symbols:**
  - `MODULE = winexinput.sys`
  - `IMPORTS = ntoskrnl hidparse` (links against Wine kernel/HID parser interfaces)
  - `EXTRADLLFLAGS = -Wl,--subsystem,native` (native subsystem target, not user-mode Win32 GUI/console)
  - `SOURCES = main.c winexinput.rc`
- **Dependencies:** Wine build system, `ntoskrnl` and `hidparse` import libs.
- **Integration role:** Declares this driver as a native module consumed by Wine’s PnP/HID stack.
- **Risks:** Import list is minimal; any new HID/kernel API use requires updating imports.

### `sources/gaming/wine/dlls/winexinput.sys/main.c`
- **Purpose:** Implements a Wine driver that bridges a HID/XInput-capable bus device into two child PDOs:
  - a “bogus HID gamepad” interface (native XUSB-like exposure),
  - a hidden Wine XInput HID path used internally.
- **Important symbols/structures:**
  - `xinput_report_desc`: synthetic HID report descriptor for exported gamepad shape.
  - `struct xinput_state`: packed translated state (`lx/ly/rx/ry`, combined trigger axis, button bits).
  - `struct device`, `struct phys_device`, `struct func_device`: FDO/PDO bookkeeping, IDs, HID caps, report buffer, pending IRP synchronization.
  - `translate_report_to_xinput_state()`: parses HID usages from upstream report and maps/scales into `xinput_state`.
  - `try_complete_pending_read()`: pairs read IRPs from the two PDOs; one is forwarded down, the paired one completed on callback.
  - PnP handlers: `fdo_pnp()`, `pdo_pnp()`, dispatch via `driver_pnp()`.
  - Driver entrypoints: `DriverEntry`, `add_device`, `driver_unload`.
- **Key behavior/configuration:**
  - Uses HID parser APIs (`HidP_Get*`) to discover axis/button capabilities at start.
  - Creates child PDO names `\Device\WINEXINPUT#...&...&0/1`.
  - Mutates device IDs with `&IG` and `&XI` suffixes for gamepad/xinput child identity.
  - Handles `IOCTL_HID_GET_*_DESCRIPTOR` on gamepad PDO locally; many feature/output requests are rejected as invalid.
- **Dependencies:**
  - DDK/WDM: IRP dispatch, PnP, device creation/attachment, pools, synchronization.
  - HID stack: `hidport/hidpddi/hidtypes`, preparsed data and caps parsing.
  - Wine glue/macros: debug channel, fastcall wrapper for object ref on some ABIs.
- **Integration role:**
  - Sits between Wine bus HID device and consumers expecting XInput-style semantics.
  - Produces translated state stream while preserving lower-driver pass-through where not intercepted.
- **Risks / edge cases:**
  - Read pairing design assumes hidclass “one read at a time”; concurrent/duplicate reads emit error and may stress behavior.
  - Trigger mapping is nonstandard (`0x8000 + (lt-rt)*128`), intentionally encoding differential triggers into one signed-ish word.
  - Many HID control paths are unimplemented or pass-through; compatibility depends on caller expectations.
  - Capability discovery warns but continues when expected axes/buttons are missing; degraded mappings possible.
  - Memory lifecycle is mostly explicit, but failures mid-init rely on PnP teardown paths being correct.
- **Study notes:**
  - Read flow first: `internal_ioctl` -> `try_complete_pending_read` -> `read_completion`.
  - Then study start sequence: `IRP_MN_START_DEVICE` -> `initialize_device` -> `create_child_pdos`.
  - ID-query helpers (`query_*`, `get_device_id`) are central for how this driver appears to PnP.

### `sources/gaming/wine/dlls/winexinput.sys/pop_hid_macros.h`
- **Purpose:** Cleans up temporary HID descriptor-construction macro namespace after use.
- **Important symbols:** `#undef` set for item/flag/tag macros (`INPUT`, `USAGE_PAGE`, etc.).
- **Dependencies:** Assumes `psh_hid_macros.h` (or equivalent) defined these names earlier.
- **Integration role:** Prevents macro leakage into the rest of compilation unit.
- **Risks:** `psh_hid_macros.h` defines `Ary`, while this file undefines `Array`; likely harmless but leaves `Ary` defined unless undefined elsewhere.

### `sources/gaming/wine/dlls/winexinput.sys/psh_hid_macros.h`
- **Purpose:** Defines compact macros for authoring raw HID report descriptor bytes in C arrays.
- **Important symbols/configuration:**
  - Data/collection flag constants (`Data`, `Var`, `Abs`, `Null`, etc.).
  - Short/long item encoders (`SHORT_ITEM_*`, `LONG_ITEM`).
  - Semantic HID item builders (`INPUT`, `COLLECTION`, `USAGE_PAGE`, `REPORT_SIZE`, etc.).
- **Dependencies:** `<hidusage.h>` for HID usage constants.
- **Integration role:** Makes `xinput_report_desc` in `main.c` readable/maintainable compared to manual byte literals.
- **Risks:** Heavy macro namespace pollution if not paired with pop-header cleanup; typo mismatch (`Ary` naming) can persist.

### `sources/gaming/wine/dlls/winexinput.sys/winexinput.inf`
- **Purpose:** Driver installation metadata for Wine XInput compatible device.
- **Important config:**
  - Class: `System`, class GUID for system devices.
  - Manufacturer mapping binds `WINEBUS\WINE_COMP_XINPUT` to install section.
  - Service registration:
    - `AddService = xinput`
    - `ServiceBinary = %12%\winexinput.sys`
    - `ServiceType=1` (kernel driver), `StartType=3` (demand start), `ErrorControl=1`.
    - `LoadOrderGroup="WinePlugPlay"`.
- **Dependencies:** Wine bus exposing compatible ID `WINE_COMP_XINPUT`; service control/INF processing path.
- **Integration role:** Connects device matching to loading `winexinput.sys`.
- **Risks:** Service name is `xinput` while binary is `winexinput.sys`; intentional aliasing, but naming mismatch can confuse debugging.

### `sources/gaming/wine/dlls/winexinput.sys/winexinput.rc`
- **Purpose:** Embeds `winexinput.inf` as a resource/data file in the built module.
- **Important symbols/config:**
  - `/* @makedep: winexinput.inf */` ties build dependency tracking.
  - `1 WINE_DATA_FILE winexinput.inf` resource inclusion.
- **Dependencies:** Resource compiler and Wine resource conventions (`WINE_DATA_FILE`).
- **Integration role:** Ensures INF is packaged with the driver artifact for installation/discovery workflows.
- **Risks:** If INF changes without resource rebuild, stale embedded metadata would cause install/runtime mismatch (mitigated by `@makedep`).

