# Research: sources/gaming/wine/dlls/windows.devices.usb/windows.devices.usb.spec

Source group: `group-019659-acbfa5b81c46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/windows.devices.usb/Makefile.in`
- **Purpose:** Build definition for Wine’s `windows.devices.usb.dll` WinRT module.
- **Important configuration:**  
  - `MODULE = windows.devices.usb.dll`  
  - `IMPORTS = combase` (COM/WinRT base dependency)  
  - `SOURCES = classes.idl main.c usbdevice.c`
- **Dependencies:** Wine build system + `combase`.
- **Integration role:** Declares the compilation unit set for the DLL and pulls in IDL-generated WinRT metadata/types.
- **Risks:** If new runtime classes/interfaces are added but `SOURCES`/imports are not updated, activation can silently fail at runtime.
- **Study notes:** Entry point for understanding module composition before diving into implementation files.

## `sources/gaming/wine/dlls/windows.devices.usb/classes.idl`
- **Purpose:** Registers WinRT runtime classes exposed by this DLL.
- **Important symbols/configuration:**  
  - `#pragma makedep register` (class registration metadata generation)  
  - `#pragma winrt ns_prefix`  
  - `import "windows.devices.usb.idl";`  
  - Declares `runtimeclass UsbDevice;` in `Windows.Devices.Usb`.
- **Dependencies:** External WinRT IDL contract (`windows.devices.usb.idl`).
- **Integration role:** Connects type system metadata to activation path (`RuntimeClass_Windows_Devices_Usb_UsbDevice` lookup in `main.c`).
- **Risks:** Metadata/runtime mismatch if implementation doesn’t satisfy declared class capabilities.
- **Study notes:** Confirms this DLL is class-activation oriented, not classic COM class-object oriented.

## `sources/gaming/wine/dlls/windows.devices.usb/main.c`
- **Purpose:** DLL activation entrypoints for WinRT class factory routing.
- **Important symbols/configuration:**  
  - `WINE_DEFAULT_DEBUG_CHANNEL(usb)`  
  - `DllGetClassObject(...)` always returns `CLASS_E_CLASSNOTAVAILABLE` (stub)  
  - `DllGetActivationFactory(...)` matches class name against `RuntimeClass_Windows_Devices_Usb_UsbDevice` and QIs `usb_device_factory`.
- **Dependencies:** `private.h`, WinRT string APIs (`WindowsGetStringRawBuffer`), global `usb_device_factory`.
- **Integration role:** Main bridge from WinRT activation request to `usbdevice.c` singleton factory.
- **Risks:**  
  - No null-check for `factory` output pointer before `*factory = NULL`.  
  - `DllGetClassObject` unimplemented; any COM-class-object consumer path fails.
- **Study notes:** Effective behavior is “single supported runtime class by name,” with all other classes rejected.

## `sources/gaming/wine/dlls/windows.devices.usb/private.h`
- **Purpose:** Internal shared declarations/macros for this DLL’s WinRT COM-style implementation.
- **Important symbols/configuration:**  
  - Includes Win32/WinRT headers (`activation.h`, `windows.foundation.h`, `windows.devices.usb.h`).  
  - `extern IActivationFactory *usb_device_factory;`  
  - `DEFINE_IINSPECTABLE_` / `DEFINE_IINSPECTABLE` macros auto-forward interface methods to a base `IInspectable`.
- **Dependencies:** Wine/Windows COM ABI macros (`COBJMACROS`, `CONTAINING_RECORD`) and generated WinRT headers.
- **Integration role:** Reduces boilerplate for dual-interface objects (factory + statics) in `usbdevice.c`.
- **Risks:** Macro-heavy forwarding can obscure control flow and lifetime behavior during debugging.
- **Study notes:** Key to understanding why `IUsbDeviceStatics` methods delegate common COM identity/refcount operations to `IActivationFactory_iface`.

## `sources/gaming/wine/dlls/windows.devices.usb/usbdevice.c`
- **Purpose:** Concrete WinRT factory/statics implementation for `Windows.Devices.Usb.UsbDevice`.
- **Important symbols/configuration:**  
  - `struct usb_device_statics` contains both `IActivationFactory` and `IUsbDeviceStatics` + `LONG ref`.  
  - `factory_QueryInterface` supports `IUnknown`, `IInspectable`, `IAgileObject`, `IActivationFactory`, `IUsbDeviceStatics`.  
  - Most methods are stubs (`E_NOTIMPL`) with `FIXME` logs.  
  - Implemented method: `usb_device_statics_GetDeviceSelectorVidPidOnly(...)` builds AQS selector string and returns `HSTRING`.  
  - Global singleton: `usb_device_factory = &usb_device_statics.IActivationFactory_iface`.
- **Dependencies:** `private.h`, Wine debug logging, WinRT string creation (`WindowsCreateString`).
- **Integration role:** Provides the object returned by `DllGetActivationFactory`; partial implementation enables limited selector-generation behavior.
- **Risks:**  
  - Major API surface unimplemented (`FromIdAsync`, generic selectors, activate instance, trust/runtime metadata).  
  - Static singleton refcount never frees storage (intentional but means no teardown path).  
  - `swprintf` buffer sizing is fixed; current format likely safe for 32-bit ints, but brittle if query template changes.
- **Study notes:** Current usefulness is mostly for apps that only need VID/PID selector construction; actual device opening remains unavailable.

## `sources/gaming/wine/dlls/windows.devices.usb/windows.devices.usb.spec`
- **Purpose:** Export map for Wine DLL entrypoints.
- **Important symbols/configuration:** Private stdcall exports:  
  - `DllCanUnloadNow()`  
  - `DllGetActivationFactory(ptr ptr)`  
  - `DllGetClassObject(ptr ptr ptr)`
- **Dependencies:** Wine spec/export mechanism.
- **Integration role:** Makes activation/class-object functions available to Wine loader/WinRT consumers while keeping them private.
- **Risks:** `DllCanUnloadNow` is exported here but not shown in provided C files; implementation likely elsewhere or generated, worth verifying during deeper pass.
- **Study notes:** Confirms intended external contract is minimal and activation-focused.

