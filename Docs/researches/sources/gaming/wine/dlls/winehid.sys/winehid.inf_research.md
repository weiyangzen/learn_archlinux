# Research: sources/gaming/wine/dlls/winehid.sys/winehid.inf

Source group: `group-019745-16dc6fc8482b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/winehid.sys/Makefile.in`
- **Purpose**: Build script for `winehid.sys` Wine HID minidriver module.
- **Important config**
  - `MODULE = winehid.sys`: names output as a kernel-style driver module.
  - `IMPORTS = hidclass ntoskrnl`: links against HID class support and NT kernel interfaces.
  - `EXTRADLLFLAGS = -Wl,--subsystem,native`: marks binary as native subsystem (driver-style runtime context).
  - `SOURCES = main.c winehid.rc`: code + resource packaging.
- **Dependencies**: Build-time dependency on Wine HID class and ntoskrnl import libs; resource step pulls in `winehid.inf` via `.rc`.
- **Integration role**: Defines how this driver is built and how INF metadata is embedded/distributed with module artifacts.
- **Risks**
  - Minimal source list means behavior is intentionally thin; most functionality delegated downstream.
  - Wrong subsystem/import config would break driver loading semantics.
- **Study notes**: Start here to confirm linkage/runtime model before reading dispatch logic in `main.c`.

### `sources/gaming/wine/dlls/winehid.sys/main.c`
- **Purpose**: Minimal HID minidriver entry/dispatch layer that mostly forwards requests to lower HID stack.
- **Important symbols**
  - `DriverEntry(...)`: initializes IRP handlers, `AddDevice`, registers via `HidRegisterMinidriver`.
  - `internal_ioctl(...)`: pass-through for known HID IOCTLs; unsupported codes logged with `FIXME` and completed locally.
  - `driver_pnp(...)`: unconditional PnP IRP pass-through to `NextDeviceObject`.
  - `add_device(...)`: trace-only stub returning `STATUS_SUCCESS`.
  - Uses `HID_DEVICE_EXTENSION->NextDeviceObject` as forwarding target.
- **Dependencies**
  - WDM/DDK + HID headers (`wdm.h`, `hidport.h`), NT types/status, Wine debug infra.
  - Runtime dependency on lower-level HID driver actually implementing IOCTL behavior.
- **Integration role**: Adapter layer registering as HID minidriver while delegating almost all real device operations to underlying bus/class drivers.
- **Risks**
  - Unsupported internal IOCTLs are not forwarded; could cause feature gaps with newer/less common requests.
  - `IoStatus.Status` is reused for default completion without local normalization; behavior depends on prior stack state.
  - `add_device` does no setup/validation, so robustness relies heavily on surrounding HID infrastructure.
- **Study notes**: Key architectural point is “forwarding minidriver,” not device-specific logic. Track HID IOCTL coverage against upstream/Wine bus expectations.

### `sources/gaming/wine/dlls/winehid.sys/winehid.inf`
- **Purpose**: Driver install/registration metadata for Wine HID-compatible device binding.
- **Important configuration**
  - Class: `HIDClass`, standard HID class GUID.
  - Manufacturer/model mapping: `WINEBUS\WINE_COMP_HID` -> `device_section`.
  - Service install: `AddService = winehid,0x2,svc_section`.
  - Service properties:
    - `ServiceBinary="%12%\winehid.sys"`
    - `LoadOrderGroup="WinePlugPlay"`
    - `ServiceType=1` (kernel driver), `StartType=3` (demand/manual), `ErrorControl=1`.
- **Dependencies**: Expects Wine bus to expose `WINE_COMP_HID` hardware ID; expects `winehid.sys` binary present in system drivers path.
- **Integration role**: Connects Wine bus virtual HID device to this minidriver and defines service lifecycle/load behavior.
- **Risks**
  - Binding is narrow (single hardware ID); missing IDs means no attach.
  - Demand-start implies activation path must explicitly trigger load when device appears.
- **Study notes**: Correlate this INF with winebus device ID emission and service manager behavior when debugging “driver not loaded” issues.

### `sources/gaming/wine/dlls/winehid.sys/winehid.rc`
- **Purpose**: Resource script embedding/distributing driver INF as a data file.
- **Important symbols/config**
  - `/* @makedep: winehid.inf */`: build dependency declaration.
  - `1 WINE_DATA_FILE winehid.inf`: packages INF into module resources.
- **Dependencies**: Requires `winehid.inf` at build time; uses Wine resource macro `WINE_DATA_FILE`.
- **Integration role**: Ensures installation metadata travels with the module build artifacts for deployment/installation workflows.
- **Risks**
  - If INF/resource embedding fails, driver binary may build but installation binding can fail later.
- **Study notes**: Useful when tracing packaging/install pipeline; this file links runtime driver binary to install-time metadata.

