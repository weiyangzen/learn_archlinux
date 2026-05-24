# Research: sources/gaming/wine/dlls/bthprops.cpl/bthprops.cpl.spec

Source group: `group-018504-68c6c28a0e01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/bthprops.cpl/Makefile.in`

### Purpose
Build metadata for Wine’s `bthprops.cpl` module (Bluetooth Control Panel applet/DLL surface).

### Important Symbols / Configuration
- `MODULE = bthprops.cpl`
  - Declares output module name.
- `IMPORTS = bluetoothapis`
  - Links/imports symbols from Wine’s `bluetoothapis` implementation rather than implementing locally.

### Dependencies
- Direct dependency: `bluetoothapis` DLL/API layer.
- Implicit dependency: Wine build system rules for `Makefile.in` modules.

### Integration Role
- Registers this component as a standalone Wine DLL/CPL target.
- Keeps `bthprops.cpl` thin by delegating Bluetooth API behavior to `bluetoothapis`.

### Risks
- If `bluetoothapis` is incomplete or behavior-divergent from Windows, this module inherits those gaps.
- No extra build flags/options shown here; behavior control appears centralized elsewhere.

### Study Notes
- This file is minimal and declarative; functional behavior is defined mainly in `.spec` and implementation sources.
- Next useful check would be whether corresponding C sources exist or this module is mostly export-forwarding.

---

## FILE: `sources/gaming/wine/dlls/bthprops.cpl/bthprops.cpl.spec`

### Purpose
Defines exported entry points for `bthprops.cpl`, including which are forwarded (`-import`) vs unimplemented (`stub`), plus a small set of DLL lifecycle/COM exports.

### Important Symbols / Configuration
- Many Bluetooth Win32 APIs are declared:
  - Forwarded imports (`@ stdcall -import ...`), e.g.:
    - `BluetoothAuthenticateDeviceEx`
    - `BluetoothEnableDiscovery`
    - `BluetoothFindFirstDevice` / `BluetoothFindNextDevice` / `BluetoothFindDeviceClose`
    - `BluetoothFindFirstRadio` / `BluetoothFindNextRadio` / `BluetoothFindRadioClose`
    - `BluetoothGetRadioInfo`, `BluetoothIsConnectable`, `BluetoothIsDiscoverable`
    - SDP helpers: `BluetoothSdpEnumAttributes`, `BluetoothSdpGetAttributeValue`, etc.
  - Stubs (`@ stub ...`) for many other APIs, e.g. `BluetoothAuthenticateDevice`, `BluetoothDisplayDeviceProperties`, `BluetoothSelectDevices`, `BluetoothSetServiceState`, and several internal `Bthp*`.
- Non-Bluetooth exports:
  - `DllCanUnloadNow()` exported as `-private`.
  - `DllGetClassObject` currently stubbed.
  - `CPlApplet` line is commented out (`#@ stub CPlApplet`), notable for a `.cpl`.

### Dependencies
- Strong runtime coupling to `bluetoothapis` for forwarded functions.
- ABI contract depends on stdcall signatures in this spec; correctness of parameter declarations is critical.

### Integration Role
- Acts as an API/ABI façade: exposes expected Windows Bluetooth entry points from `bthprops.cpl` while delegating implemented paths.
- Suggests partial compatibility strategy: forward what exists, stub the rest to keep loader/linker compatibility.

### Risks
- High functional incompleteness due to many stubs; callers may hit `ERROR_CALL_NOT_IMPLEMENTED`-style behavior.
- Commented `CPlApplet` may indicate no classic Control Panel applet entry path, potentially limiting UI-level integration.
- Signature drift risk: incorrect `.spec` calling convention/arity would cause hard runtime issues.

### Study Notes
- This file is a compatibility map, not full implementation.
- Practical coverage hinges on which APIs are forwarded versus stubbed; testing should prioritize real-world call paths (device discovery/auth flows, SDP queries).
- Inspect `bluetoothapis` implementation to understand actual behavior envelope.

