# Research: sources/gaming/wine/include/windows.applicationmodel.datatransfer.dragdrop.core.idl

Source group: `group-019960-2b38bcc79f2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/gaming/wine/include/windows.applicationmodel.core.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/windows.applicationmodel.core.idl)
- **Purpose:** WinRT metadata for app lifecycle/view management (`CoreApplication`, `CoreApplicationView`, title bar, backgrounding, restart, unhandled errors).
- **Important symbols/config:** `ICoreApplication*` static interfaces on `CoreApplication`; `IFrameworkView`/`IFrameworkViewSource` app-host entrypoint; `AppRestartFailureReason`; many event contracts (`Suspending`, `Activated`, `UnhandledErrorDetected`, etc.).
- **Dependencies:** `windows.foundation`, `windows.applicationmodel`, activation args, `windows.ui.core`, `windows.system`.
- **Integration role:** Central glue between activation, UI window/dispatcher objects, and app lifecycle callbacks for UWP-style apps.
- **Risks/gaps:** Multiple newer interfaces are commented out (`IAppListEntry2+`), so API surface is intentionally partial; contract-version gating must match consumer expectations.
- **Study notes:** Track version progression (`ICoreApplication` v1, v2, v3) and distinguish static class APIs vs per-view APIs.

### [sources/gaming/wine/include/windows.applicationmodel.datatransfer.dragdrop.core.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/windows.applicationmodel.datatransfer.dragdrop.core.idl)
- **Purpose:** Core drag/drop pipeline metadata (manager, drag info, drop target contract, drag UI override).
- **Important symbols/config:** `CoreDragDropManager.GetForCurrentView`, `TargetRequested` event, async `EnterAsync/OverAsync/DropAsync`, `AreConcurrentOperationsEnabled`.
- **Dependencies:** Base DataTransfer APIs, DragDrop modifiers, `Windows.Graphics.Imaging.SoftwareBitmap`, WinRT async/event types.
- **Integration role:** View-scoped bridge that lets an app provide a `ICoreDropOperationTarget` and customize drag visuals.
- **Risks/gaps:** Async drop handlers require careful completion ordering; contract split (`ICoreDragInfo2` in API contract 2.0) can cause version-conditional behavior.
- **Study notes:** Map lifecycle: watcher/manager event -> `SetTarget` -> `Enter/Over/Leave/Drop` async flow.

### [sources/gaming/wine/include/windows.applicationmodel.datatransfer.dragdrop.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/windows.applicationmodel.datatransfer.dragdrop.idl)
- **Purpose:** Defines drag/drop modifier key/mouse-button flags.
- **Important symbols/config:** `DragDropModifiers` (`Shift`, `Control`, `Alt`, `LeftButton`, etc.) with `[flags]`.
- **Dependencies:** Only WinRT base contracts/foundation.
- **Integration role:** Shared enum used by drag info objects in drag/drop core APIs.
- **Risks/gaps:** Minimal surface; correctness depends on consumers treating values as bitflags.
- **Study notes:** Confirm bitmask handling in any marshalling/interop layer.

### [sources/gaming/wine/include/windows.applicationmodel.datatransfer.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/windows.applicationmodel.datatransfer.idl)
- **Purpose:** Large WinRT data exchange surface (clipboard, data package/view, share UI, share providers, standard formats, shared storage tokens).
- **Important symbols/config:** `DataPackage`, `DataPackageView`, `Clipboard` (`IClipboardStatics`/`IClipboardStatics2`), `DataTransferManager`, `ShareUIOptions`, `StandardDataFormats`, `DataPackageOperation` flags.
- **Dependencies:** `windows.storage*`, `windows.security.enterprisedata`, `windows.ui`, collection/async/event primitives.
- **Integration role:** Core contract for copy/paste, drag/drop payloads, share-target interactions, and deferred data production.
- **Risks/gaps:** Heavy async + deferral patterns (`DataRequestDeferral`, `DataProviderDeferral`) are error-prone; API version fan-out (1.0–10.0) requires strict contract gating.
- **Study notes:** Follow object flow: producer (`DataPackage`) -> transport/clipboard/share -> consumer (`DataPackageView`); note policy/enterprise access methods.

### [sources/gaming/wine/include/windows.applicationmodel.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/windows.applicationmodel.idl)
- **Purpose:** App/package identity and lifecycle metadata (`AppInfo`, `Package`, suspend/background event args, design mode).
- **Important symbols/config:** `PackageVersion` struct, `AppExecutionContext` enum (v11), `IPackage*` tiers, `ISuspendingOperation` + deferral, `AppInfo` statics.
- **Dependencies:** Foundation, storage, system, activation, and cross-reference to `ApplicationModel.Core` (`AppListEntry`).
- **Integration role:** Provides package/app identity and runtime state used by app model + core lifecycle APIs.
- **Risks/gaps:** Many newer package interfaces are commented out, indicating partial projection coverage versus full WinRT API set.
- **Study notes:** Watch circular relationship with `windows.applicationmodel.core.idl`; this file is the broader app model root.

### [sources/gaming/wine/include/windows.data.json.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/windows.data.json.idl)
- **Purpose:** JSON value/object/array WinRT DOM-style API.
- **Important symbols/config:** `JsonValueType`, `IJsonValue` accessors (`GetString/GetNumber/...`), parse/create statics on `JsonValue`, collection interfaces for `JsonObject`/`JsonArray`.
- **Dependencies:** Foundation collections + WinRT contracts.
- **Integration role:** Lightweight data serialization/parsing layer for WinRT consumers.
- **Risks/gaps:** Some statics/interfaces are declared but commented out (`IJsonArrayStatics`, `IJsonObjectStatics`, `IJsonValueStatics2`, defaults interface), implying incomplete API coverage.
- **Study notes:** `JsonArray`/`JsonObject` implement `IJsonValue` plus collection interfaces, so type checks must account for dual role.

### [sources/gaming/wine/include/windows.data.xml.dom.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/windows.data.xml.dom.idl)
- **Purpose:** Full XML DOM WinRT contract (nodes, attributes, selectors, serializers, document load/save).
- **Important symbols/config:** `NodeType`, `IXmlNode` hierarchy, XPath-style selectors (`SelectNodes*`), IO interfaces (`IXmlDocumentIO`, `IXmlDocumentIO2`, statics load-from-uri/file), `XmlLoadSettings`.
- **Dependencies:** Foundation, storage, streams, async primitives.
- **Integration role:** Structured XML manipulation and parsing API for WinRT-compatible code paths.
- **Risks/gaps:** XML security-sensitive toggles (`ProhibitDtd`, `ResolveExternals`, `ValidateOnParse`) can enable unsafe parse behavior if misused.
- **Study notes:** Distinguish pure tree APIs from IO/load APIs; many classes implement shared `IXmlNode` + selector + serializer mixins.

### [sources/gaming/wine/include/windows.devices.bluetooth.advertisement.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/windows.devices.bluetooth.advertisement.idl)
- **Purpose:** BLE advertising/watcher/filter contract, including received/stopped events and scan parameters.
- **Important symbols/config:** `BluetoothLEAdvertisementWatcher` (`Start/Stop`, `Received`, `Stopped`), filtering (`BluetoothLEAdvertisementFilter`, byte patterns), newer PHY/extended features (`Watcher2/3`, `ScanParameters`, `BluetoothLEAdvertisementPhyType`).
- **Dependencies:** Base Bluetooth types (`BluetoothError`, `BluetoothAddressType`, `BluetoothSignalStrengthFilter`), streams buffers, WinRT collections/events.
- **Integration role:** Discovery/scan frontend feeding BLE device workflows before GATT connection.
- **Risks/gaps:** File shows duplicate forward/runtime declarations (`IBluetoothLEManufacturerData`, `BluetoothLEManufacturerData`) and a declared enum (`BluetoothLEAdvertisementPublisherStatus`) without top-level typedef, which may indicate metadata hygiene issues.
- **Study notes:** Contract versions jump from 1.0 to 10.0/19.0; verify feature gating for extended/PHY-specific scanning paths.

### [sources/gaming/wine/include/windows.devices.bluetooth.genericattributeprofile.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/windows.devices.bluetooth.genericattributeprofile.idl)
- **Purpose:** BLE GATT client API surface (services, characteristics, descriptors, sessions, read/write result objects).
- **Important symbols/config:** `GattDeviceService`, `GattCharacteristic`, `GattDescriptor`, `GattSession`, result wrappers (`GattReadResult`, `GattWriteResult`, `GattDescriptorsResult`, etc.), communication/status enums.
- **Dependencies:** Bluetooth core types (`BluetoothLEDevice`, `BluetoothDeviceId`, cache mode/error), device enumeration access status, streams buffers, async/event model.
- **Integration role:** Core data-path for BLE service discovery and attribute read/write/notify operations.
- **Risks/gaps:** Complex async overload matrix (cache modes, UUID filters, result vs status-only writes) raises compatibility/test burden; file has duplicate forward runtimeclass entries (e.g., `GattPresentationFormat`, `GattReadClientCharacteristicConfigurationDescriptorResult`) suggesting projection-maintenance risk.
- **Study notes:** Separate v1 sync-like vector accessors from v4 async result APIs; protocol error surfaces appear via `IReference<BYTE>` in newer result types.

### [sources/gaming/wine/include/windows.devices.bluetooth.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/windows.devices.bluetooth.idl)
- **Purpose:** Core Bluetooth device/adapter/LE abstractions plus shared enums (errors, cache mode, class of device, address type).
- **Important symbols/config:** `BluetoothAdapter`, `BluetoothDevice`, `BluetoothLEDevice`, `BluetoothDeviceId`, `BluetoothSignalStrengthFilter`; static selectors/from-id factories.
- **Dependencies:** Imports GATT and RFCOMM namespaces, device enumeration/radios/networking/streams.
- **Integration role:** Root API consumed by higher-level Bluetooth advertisement/GATT/RFCOMM modules.
- **Risks/gaps:** Many newer interfaces are explicitly commented out (`IBluetoothDevice2+`, `IBluetoothLEDevice2+`, adapter v2/v3), so implementation is intentionally subsetted.
- **Study notes:** Cross-file dependency is bidirectional with GATT/RFCOMM IDLs; ensure build/projection handles cyclic imports cleanly.

### [sources/gaming/wine/include/windows.devices.bluetooth.rfcomm.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/windows.devices.bluetooth.rfcomm.idl)
- **Purpose:** Bluetooth RFCOMM service metadata for socket-style serial profiles.
- **Important symbols/config:** `RfcommDeviceService` connection endpoints/protection level, SDP attribute retrieval (`GetSdpRawAttributesAsync` with cache mode), `RfcommServiceId`.
- **Dependencies:** Bluetooth cache mode, networking host/sockets, streams buffers, async operations.
- **Integration role:** Classic Bluetooth service access path complementary to BLE/GATT path.
- **Risks/gaps:** `IRfcommDeviceServiceStatics2/3` and `IRfcommServiceIdStatics` are referenced/commented but not active, limiting modern API completeness.
- **Study notes:** Track conversion points (`RfcommServiceId.AsShortId/AsString`) and selector generation for device discovery integration.

### [sources/gaming/wine/include/windows.devices.enumeration.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/windows.devices.enumeration.idl)
- **Purpose:** Generic device discovery/watcher/access-control WinRT API used across hardware stacks.
- **Important symbols/config:** `DeviceInformation` statics (`FindAllAsync`, `CreateWatcher` overloads), `DeviceWatcher` event lifecycle, `DeviceAccessInformation` and `DeviceAccessChangedEventArgs`.
- **Dependencies:** Foundation collections/async/events, storage streams (thumbnails).
- **Integration role:** Common discovery/access substrate used by Bluetooth and other device namespaces.
- **Risks/gaps:** Event-driven watcher flow (`Added/Updated/Removed/...`) requires careful state handling; several v2 interfaces are commented out, indicating partial contract coverage.
- **Study notes:** AQS filter and `DeviceInformationKind` overloads are key for narrowing discovery in dependent modules.

