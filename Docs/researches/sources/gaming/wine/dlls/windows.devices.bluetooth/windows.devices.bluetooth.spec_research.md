# Research: sources/gaming/wine/dlls/windows.devices.bluetooth/windows.devices.bluetooth.spec

Source group: `group-019653-c9892f384441`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/windows.devices.bluetooth/Makefile.in`
- **Purpose**: Build definition for `windows.devices.bluetooth.dll`.
- **Important symbols/config**: `MODULE`, `IMPORTS` (`bluetoothapis`, `combase`, `setupapi`), `SOURCES` list.
- **Dependencies**: Links to Win32 Bluetooth APIs, COM/WinRT base (`combase`), and device enumeration (`setupapi`).
- **Integration role**: Declares the compilation unit set that wires factories (`main.c`), async infra (`async.c`), and Bluetooth runtime classes.
- **Risks**: Missing source entry here would silently exclude functionality from the DLL.
- **Study notes**: Good index file for mapping implementation surface quickly.

### `sources/gaming/wine/dlls/windows.devices.bluetooth/advertisement.c`
- **Purpose**: Early WinRT implementation of `Windows.Devices.Bluetooth.Advertisement.BluetoothLEAdvertisementWatcher` plus its activation factory.
- **Important symbols/config**:  
  - `struct adv_watcher`, `adv_watcher_vtbl`  
  - `struct adv_watcher_factory`, `adv_watcher_factory_vtbl`  
  - exported `IActivationFactory *advertisement_watcher_factory`
- **Dependencies**: `private.h` WinRT declarations/macros; COM-style refcounting; Wine debug channels.
- **Integration role**: `DllGetActivationFactory` in `main.c` returns this factory for the watcher runtime class.
- **Risks**:  
  - Most watcher APIs are `E_NOTIMPL` (status, filters, start/stop, events).  
  - `Release` decrements ref but does not free object, implying leak for created watcher instances.  
  - IInspectable metadata methods are unimplemented (`GetIids`, `GetRuntimeClassName`, `GetTrustLevel`).
- **Study notes**: Only min/max timing property getters return concrete values; behavior is largely skeletal.

### `sources/gaming/wine/dlls/windows.devices.bluetooth/async.c`
- **Purpose**: Generic internal WinRT async engine backing `IAsyncAction` and `IAsyncOperation<IInspectable>`.
- **Important symbols/config**:  
  - Core: `struct async_info`, `IAsyncInfoImpl`/`IAsyncInfo` vtables  
  - Completion sentinel: `HANDLER_NOT_SET`  
  - Lifecycle: `async_info_create`, `async_impl_Start`, `async_info_complete`  
  - Public creators: `async_operation_inspectable_create`, `async_action_create`
- **Dependencies**: `async_private.h` internal interface; threadpool (`CreateThreadpoolWork`, `SubmitThreadpoolWork`); `PROPVARIANT` result transport; COM refcounting; critical section synchronization.
- **Integration role**: Reused by Bluetooth statics (e.g., adapter async creation) to provide WinRT-style async contracts without duplicating machinery.
- **Risks**:  
  - `IAsyncInfo::Id` always returns `1` (non-unique).  
  - Completion callback and status transitions are subtle; cancellation does not stop underlying work, only status.  
  - Several IInspectable metadata methods remain `E_NOTIMPL`.
- **Study notes**: Supports both sync-fast path and deferred async path (`STATUS_PENDING` on first callback call).

### `sources/gaming/wine/dlls/windows.devices.bluetooth/async_private.idl`
- **Purpose**: Internal IDL contract for Wine async implementation glue.
- **Important symbols/config**:  
  - `Wine.Internal.AsyncOperationCompletedHandlerImpl` delegate  
  - `interface IAsyncInfoImpl` (`Completed`, `Result`, `Start`)  
  - `typedef async_operation_callback(...)`
- **Dependencies**: `propidl.idl`, `inspectable.idl`, `asyncinfo.idl`, `windowscontracts.idl`.
- **Integration role**: Defines the private ABI consumed by `async.c` and included through generated `async_private.h`.
- **Risks**: Private contract mismatch would break all async wrappers at compile/runtime.
- **Study notes**: “type-pruning” delegate avoids many projected generic handler types internally.

### `sources/gaming/wine/dlls/windows.devices.bluetooth/bluetoothadapter.c`
- **Purpose**: WinRT `BluetoothAdapter` statics/factory and concrete adapter object implementation.
- **Important symbols/config**:  
  - Factories/statics: `bluetoothadapter_statics`, `bluetoothadapter_factory`  
  - Async entrypoints: `GetDefaultAsync`, `FromIdAsync`  
  - Discovery/creation: `bluetoothadapter_get_adapter_async`, `create_bluetoothadapter`  
  - Instance interface: `IBluetoothAdapter` methods (`get_DeviceId`, `get_BluetoothAddress`, etc.)
- **Dependencies**:  
  - WinRT activation (`RoGetActivationFactory`, `IPropertyValueStatics`)  
  - Async helper (`async_operation_inspectable_create`)  
  - Device enumeration (`SetupDi*`) and Bluetooth radio API (`BluetoothGetRadioInfo`)  
  - File-handle access to radio device path.
- **Integration role**: This is the most functional class in the DLL; it resolves adapter device paths and returns an async-produced adapter object.
- **Risks**:  
  - Many adapter capability methods are stubs (`E_NOTIMPL`).  
  - `GetDefaultAsync` has unreachable `return E_NOTIMPL;` after real return (dead code).  
  - Path-size comparison logic is strict; any formatting mismatch can fail `FromIdAsync`.
- **Study notes**: Uses `GUID_BLUETOOTH_RADIO_INTERFACE` and `SetupDiEnumDeviceInterfaces` to emulate Windows adapter selection.

### `sources/gaming/wine/dlls/windows.devices.bluetooth/bluetoothdevice.c`
- **Purpose**: Factories/statics for `BluetoothDevice` and `BluetoothLEDevice`.
- **Important symbols/config**:  
  - `bluetoothdevice_statics_factory` and `bluetoothledevice_statics_factory` exports  
  - `IBluetoothDeviceStatics` and `IBluetoothLEDeviceStatics` vtables.
- **Dependencies**: `private.h` WinRT type defs/macros; Wine debug.
- **Integration role**: Provides activation/queryable statics objects so runtime class lookup succeeds in `main.c`.
- **Risks**: Nearly all class APIs are stubs returning `E_NOTIMPL`; currently mostly activation scaffolding with minimal functional behavior.
- **Study notes**: Mirrors adapter/factory pattern, but without implemented async/device resolution paths yet.

### `sources/gaming/wine/dlls/windows.devices.bluetooth/classes.idl`
- **Purpose**: WinRT runtime class registration declarations for this DLL.
- **Important symbols/config**: Declares runtime classes:
  - `Windows.Devices.Bluetooth`: `BluetoothAdapter`, `BluetoothDevice`, `BluetoothLEDevice`
  - `Windows.Devices.Bluetooth.Advertisement`: `BluetoothLEAdvertisementWatcher`
- **Dependencies**: Imports broad WinRT IDLs (`windows.foundation`, `windows.devices.bluetooth*`, radios, networking, streams, etc.).
- **Integration role**: Drives generated metadata/registration and aligns class names used by `DllGetActivationFactory`.
- **Risks**: If class naming diverges from runtime string constants in C code, activation will fail.
- **Study notes**: Pure metadata surface; behavior lives in `.c` implementations.

### `sources/gaming/wine/dlls/windows.devices.bluetooth/main.c`
- **Purpose**: DLL entrypoints for COM/WinRT activation dispatch.
- **Important symbols/config**:  
  - `DllGetClassObject` (stub -> `CLASS_E_CLASSNOTAVAILABLE`)  
  - `DllGetActivationFactory` (maps runtime class strings to per-class factory singletons)
- **Dependencies**: `private.h` exported factory globals; runtime class constants from generated headers.
- **Integration role**: Central router connecting WinRT class IDs to `bluetoothadapter`, `bluetoothdevice`, `bluetoothledevice`, and advertisement watcher factories.
- **Risks**: Series of independent `if` checks (not `else if`) is fine here but easy to regress if class names overlap; no argument validation for `factory` pointer shown.
- **Study notes**: This file defines actual activation coverage of the DLL.

### `sources/gaming/wine/dlls/windows.devices.bluetooth/private.h`
- **Purpose**: Internal shared header for this module’s WinRT Bluetooth implementation.
- **Important symbols/config**:  
  - Includes WinRT and Bluetooth headers (`windows.devices.bluetooth*`, `bluetoothapis.h`)  
  - Factory externs (`bluetoothadapter_factory`, etc.)  
  - Async helper declaration `async_operation_inspectable_create`  
  - Macro helpers `DEFINE_IINSPECTABLE`, `DEFINE_IINSPECTABLE_OUTER` for forwarding IInspectable methods.
- **Dependencies**: Generated WinRT headers and internal `async_private.h`.
- **Integration role**: Provides common ABI/contracts/macros used across all implementation files.
- **Risks**: Macro-based forwarding hides control flow; misuse of base/outer pointers can create subtle COM identity bugs.
- **Study notes**: Key file to understand how statics interfaces are wired to activation factory IInspectable behavior.

### `sources/gaming/wine/dlls/windows.devices.bluetooth/windows.devices.bluetooth.spec`
- **Purpose**: Wine spec export table for DLL entrypoints.
- **Important symbols/config**: Private stdcall exports: `DllGetActivationFactory`, `DllCanUnloadNow`, `DllGetClassObject`.
- **Dependencies**: Must match implemented symbols across sources/linked libs.
- **Integration role**: Enables loader/runtime to call the expected COM/WinRT DLL exports.
- **Risks**: `DllCanUnloadNow` is exported but not shown in provided source set; implemented elsewhere or unresolved would be a linkage/runtime concern.
- **Study notes**: Minimal but authoritative for externally visible ABI.

