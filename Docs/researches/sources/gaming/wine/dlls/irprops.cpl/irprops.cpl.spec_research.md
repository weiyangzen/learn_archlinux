# Research: sources/gaming/wine/dlls/irprops.cpl/irprops.cpl.spec

Source group: `group-018926-40948fe186e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/irprops.cpl/Makefile.in`

**Purpose**
- Defines build metadata for Wine’s `irprops.cpl` Control Panel module.

**Important symbols / configuration**
- `MODULE = irprops.cpl`: output module name.
- `IMPORTS = bluetoothapis`: links against Wine’s Bluetooth API import library/module.

**Dependencies**
- Direct dependency on `bluetoothapis` at link/import level.
- Implies this CPL is part of Wine’s Bluetooth-related compatibility surface.

**Integration role**
- Registers `irprops.cpl` as a build target in Wine’s DLL/CPL tree.
- Ensures Bluetooth-related exports in this module can resolve imported functions from `bluetoothapis` (and, via spec forwarding, potentially `bthprops.cpl`).

**Risks / gaps**
- Very thin config: behavior is almost entirely driven by the `.spec` export table and implementation files.
- If `bluetoothapis` ABI/signatures drift, this module can compile but fail at runtime export behavior.

**Study notes**
- Next file to inspect for real behavior is `irprops.cpl.spec` (export wiring) and corresponding C implementation files (if present).


### FILE: `sources/gaming/wine/dlls/irprops.cpl/irprops.cpl.spec`

**Purpose**
- Declares exported Bluetooth-related Win32 APIs for `irprops.cpl`, with a mix of:
  - unimplemented `stub` entries,
  - `-import` pass-through exports,
  - explicit forwarders to `bthprops.cpl`.

**Important symbols / configuration**
- Forwarded to `bthprops.cpl`:
  - `BluetoothEnableDiscovery`
  - `BluetoothEnableIncomingConnections`
  - `BluetoothIsConnectable`
  - `BluetoothIsDiscoverable`
- Imported pass-through (`@ stdcall -import ...`) examples:
  - `BluetoothFindFirstDevice`, `BluetoothFindNextDevice`, `BluetoothFindDeviceClose`
  - `BluetoothFindFirstRadio`, `BluetoothFindNextRadio`, `BluetoothFindRadioClose`
  - `BluetoothGetRadioInfo`, `BluetoothRemoveDevice`
  - SDP helpers (`BluetoothSdp*`)
- Local/exported but not `-import` and not forwarded:
  - e.g., `BluetoothGetDeviceInfo(ptr long)` (likely implemented locally or intended to be).
- Many APIs remain `stub` (authentication, service enumeration, SDP string conversion, device selection, etc.).
- `#@ stub CPlApplet` is commented out, indicating CPL applet entrypoint is intentionally not exported/stubbed here.

**Dependencies**
- Runtime/API dependency split across:
  - `bluetoothapis` import set,
  - `bthprops.cpl` forward target for selected functions.
- Compatibility depends on accurate stdcall signatures in spec (`ptr`, `long` arity/order).

**Integration role**
- Acts as an ABI shim layer for Windows Bluetooth API surface under Wine:
  - some functions delegated directly,
  - some forwarded to another CPL module,
  - many placeholders to preserve symbol presence without full behavior.

**Risks / gaps**
- High functional incompleteness due to many `stub` exports; callers may get `E_NOTIMPL`-style behavior or failures.
- Forwarding cross-module (`irprops.cpl` -> `bthprops.cpl`) can introduce load-order/version coupling.
- Signature mismatch risk in `.spec` can cause subtle stack/call corruption on stdcall boundaries.
- Commented `CPlApplet` suggests this is not a full interactive CPL implementation in this file/module path.

**Study notes**
- Prioritize mapping which stubs are hit by common apps (Bluetooth pairing/device UI paths).
- Verify actual implementations for non-`-import` non-forwarded exports (e.g., `BluetoothGetDeviceInfo`).
- Check `bthprops.cpl` implementations for forwarded APIs to understand effective behavior.

