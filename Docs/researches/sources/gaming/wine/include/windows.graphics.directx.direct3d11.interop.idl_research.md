# Research: sources/gaming/wine/include/windows.graphics.directx.direct3d11.interop.idl

Source group: `group-019961-05ef64a8e3db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/include/windows.devices.geolocation.idl`
- Purpose: Defines WinRT geolocation API surface (`Geolocator`, `Geoposition`, coordinate/status/event args, civic address).
- Important symbols/configuration: `PositionAccuracy`, `PositionStatus`; `IGeolocator` async position fetch + `PositionChanged`/`StatusChanged` events; many members gated by `UniversalApiContract 1.0`; deprecation markers on `Latitude/Longitude/Altitude`.
- Dependencies: `windows.foundation.idl` (async, `TimeSpan`, `DateTime`, `IReference`), `eventtoken.idl`, `windowscontracts.idl`.
- Integration role: Contract shim for apps expecting UWP location interfaces and runtimeclass metadata.
- Risks: Deprecated members still exposed; correctness depends on async/event plumbing and `IReference<DOUBLE>` nullability behavior.
- Study notes: Map this IDL to actual class implementations and check event token lifecycle.

### `sources/gaming/wine/include/windows.devices.haptics.idl`
- Purpose: Declares simple haptics controller/feedback interfaces used by game/input stacks.
- Important symbols/configuration: `ISimpleHapticsControllerFeedback` (`Waveform`, `Duration`), `ISimpleHapticsController` capability flags + multiple `SendHapticFeedback*` overloads; `UniversalApiContract 4.0`.
- Dependencies: `windows.foundation.idl` and collection templates (`IVectorView`).
- Integration role: Shared haptics abstraction reused by higher-level controller APIs.
- Risks: Capability flags must align with method behavior (intensity/playcount/duration support).
- Study notes: Validate waveform ID mapping and duration handling against backend driver APIs.

### `sources/gaming/wine/include/windows.devices.input.idl`
- Purpose: Exposes pointer device discovery and properties.
- Important symbols/configuration: `PointerDeviceType`, `PointerDeviceUsage` struct, `IPointerDevice/IPointerDevice2`, static `GetPointerDevice(s)` on `IPointerDeviceStatics`; `marshaling_behavior(none)` on runtimeclass.
- Dependencies: Foundation structs (`Rect`) and collection templates.
- Integration role: Input capability/enumeration bridge for touch/pen/mouse metadata.
- Risks: `marshaling_behavior(none)` can constrain cross-thread/COM marshaling assumptions.
- Study notes: Check how pointer IDs map to host events and whether `SupportedUsages` is populated.

### `sources/gaming/wine/include/windows.devices.power.idl`
- Purpose: Defines battery report object in `Windows.Devices.Power`.
- Important symbols/configuration: `IBatteryReport` with nullable capacity/rate fields via `IReference<INT32>` and `Windows.System.Power.BatteryStatus`.
- Dependencies: `windows.system.power.idl`, foundation nullable types.
- Integration role: Consumed by gaming controllers (`IGameControllerBatteryInfo`) and other power-aware clients.
- Risks: Null reference semantics (unknown values) must be preserved.
- Study notes: Verify status/value sourcing consistency with platform power backend.

### `sources/gaming/wine/include/windows.devices.radios.idl`
- Purpose: Radio device control/discovery API (Wi-Fi/Bluetooth/etc.).
- Important symbols/configuration: `RadioAccessStatus`, `RadioKind`, `RadioState`; `IRadio::SetStateAsync`, `StateChanged`; static discovery/access methods on `IRadioStatics`.
- Dependencies: Foundation async + collections + typed events.
- Integration role: Enables app-level radio enumeration and state toggling.
- Risks: `IRadio.State` is declared as `RadioState **` (pointer-to-pointer) unlike normal enum out patterns, likely ABI/signature bug risk.
- Study notes: Compare generated headers against WinRT metadata for `State` signature correctness.

### `sources/gaming/wine/include/windows.devices.usb.idl`
- Purpose: Large WinRT USB object model (device, interface, endpoints, pipes, setup packets, descriptors).
- Important symbols/configuration: Transfer enums/options (`UsbReadOptions`, `UsbWriteOptions` flags), async control transfer APIs, descriptor parser statics, interrupt `DataReceived` event; many runtimeclasses with static factories.
- Dependencies: `windows.storage.streams.idl`, foundation async/collections/events, contracts.
- Integration role: Core UWP-style USB stack abstraction for device I/O and descriptor introspection.
- Risks: High API breadth; async stream semantics, stall recovery, and descriptor parsing are error-prone; commented-out setup-packet factory indicates partial parity.
- Study notes: Prioritize `UsbDevice` open/close lifecycle, control transfer overload behavior, and event threading model.

### `sources/gaming/wine/include/windows.foundation.collections.idl`
- Purpose: Generic WinRT collection/delegate primitives and async generic interfaces template definitions.
- Important symbols/configuration: `IIterable/IIterator`, `IVector/IVectorView`, `IMap/IMapView`, observable variants + change handlers; generic async delegates/interfaces; C++ ABI helper `cpp_quote` templates.
- Dependencies: `inspectable.idl`, `asyncinfo.idl`, `eventtoken.idl`, `ivectorchangedeventargs.idl`.
- Integration role: Foundational generic contracts reused by nearly all other IDLs.
- Risks: Generic specialization mismatches can cascade across many namespaces.
- Study notes: Treat as base ABI contract; validate generated GUIDs and generic instantiations in consuming files.

### `sources/gaming/wine/include/windows.foundation.idl`
- Purpose: Core `Windows.Foundation` types, delegates, structs, utility runtimeclasses, and property/value plumbing.
- Important symbols/configuration: `Point/Size/Rect/DateTime/TimeSpan`, `IAsyncAction`, `IClosable`, `IPropertyValue` + `IPropertyValueStatics`, `Uri`, `MemoryBuffer`, `PropertySet/ValueSet`.
- Dependencies: Imports `windows.foundation.collections.idl`; relies on `asyncinfo`, `eventtoken`, contracts.
- Integration role: Central contract every WinRT namespace builds on (async, value boxing, URI, map types).
- Risks: Very broad surface; any ABI/signature deviation affects multiple subsystems.
- Study notes: Cross-check `requires` inheritance chains and factory/static activation declarations.

### `sources/gaming/wine/include/windows.foundation.metadata.idl`
- Purpose: Runtime API presence queries (`ApiInformation`) and metadata enum.
- Important symbols/configuration: `IApiInformationStatics` methods (`IsTypePresent`, `IsMethodPresent`, contract checks), `GCPressureAmount` enum.
- Dependencies: Foundation base types/contracts.
- Integration role: Capability gating for version-adaptive app behavior.
- Risks: Incorrect presence reporting can break feature detection paths.
- Study notes: Ensure lookups are wired to real metadata registry, not stubbed positives/negatives.

### `sources/gaming/wine/include/windows.foundation.numerics.idl`
- Purpose: Declares math structs for vector/matrix/quaternion/plane.
- Important symbols/configuration: `Matrix3x2`, `Matrix4x4`, `Vector2/3/4`, `Quaternion`, `Plane`; `IReference<>` declarations for selected numerics.
- Dependencies: Foundation base (`IReference`).
- Integration role: Shared value types for graphics/holographic/force-feedback APIs.
- Risks: Layout/packing must exactly match WinRT expectations.
- Study notes: Verify struct binary layout and endianness assumptions in marshalling code.

### `sources/gaming/wine/include/windows.gaming.input.custom.idl`
- Purpose: Custom controller provider/factory interfaces (HID/XUSB) for extensible game controller integration.
- Important symbols/configuration: `IGameControllerProvider`, input sink callbacks, `ICustomGameControllerFactory`, `GameControllerFactoryManager` static registration APIs.
- Dependencies: `windows.gaming.input.idl`, `windows.storage.streams.idl`, foundation/contracts.
- Integration role: Plugin-like bridge for custom hardware providers into standard gaming input runtimeclasses.
- Risks: Factory registration correctness and callback threading are critical; misrouting can orphan controllers.
- Study notes: Trace how provider objects are created and how add/remove notifications propagate.

### `sources/gaming/wine/include/windows.gaming.input.forcefeedback.idl`
- Purpose: Force-feedback motor/effect contracts for gaming devices.
- Important symbols/configuration: Effect enums (axes/state/load result/kinds), `IForceFeedbackMotor` async load/enable/reset, concrete effect classes with parameter/envelope APIs.
- Dependencies: `windows.foundation.numerics.idl`, foundation async/contracts.
- Integration role: Haptics/FFB layer used by racing wheels/raw controllers.
- Risks: Real-time effect timing and envelope math can diverge from expected device behavior.
- Study notes: Confirm `Vector3` direction semantics and effect lifecycle state transitions.

### `sources/gaming/wine/include/windows.gaming.input.idl`
- Purpose: Main WinRT game input API (gamepad, wheel, flight stick, arcade stick, raw controller, headset).
- Important symbols/configuration: Button/read struct enums, controller events, per-device static enumerators, versioned interfaces (`IGamepad2`, `IRawGameController2`), battery info integration.
- Dependencies: `windows.devices.haptics.idl`, `windows.gaming.input.forcefeedback.idl`, `windows.devices.power.idl`, `windows.system.idl`.
- Integration role: High-level controller abstraction for game apps.
- Risks: Large versioned surface and many static/event entry points; compatibility bugs likely around optional contract interfaces.
- Study notes: Focus on event registration/removal behavior and mapping between generic `IGameController` and typed controllers.

### `sources/gaming/wine/include/windows.gaming.ui.idl`
- Purpose: Minimal Game Bar visibility/input-redirection static API.
- Important symbols/configuration: `IGameBarStatics` events (`VisibilityChanged`, `IsInputRedirectedChanged`) + `Visible`/`IsInputRedirected` properties.
- Dependencies: Foundation event handler/event token/contracts.
- Integration role: Lets games react to OS game overlay state.
- Risks: If unimplemented or always defaulted, overlay-aware app logic may misbehave.
- Study notes: Verify static class activation and event firing source.

### `sources/gaming/wine/include/windows.globalization.idl`
- Purpose: Globalization primitives for language, region, calendar, application language settings.
- Important symbols/configuration: Large `ICalendar` API, `Language` interfaces (`ILanguage2/3`), region factories/statics, `ApplicationLanguages` statics, contract-gated features up to `UniversalApiContract 10.0`.
- Dependencies: Foundation collections/types; `windows.system.idl`.
- Integration role: Locale/time/date/language behavior provider used broadly beyond gaming.
- Risks: High surface complexity; locale correctness and calendar math are subtle.
- Study notes: Validate constructor overloads and string formatting methods first, then advanced contracts.

### `sources/gaming/wine/include/windows.graphics.capture.idl`
- Purpose: Screen/window capture WinRT API around D3D11 frames/sessions/items.
- Important symbols/configuration: `Direct3D11CaptureFramePool` create/recreate/frame events, `GraphicsCaptureItem` creation statics, session toggles (`IsCursorCaptureEnabled`, `IsBorderRequired`), dirty-region mode in contract 19.0.
- Dependencies: Direct3D11 WinRT interfaces, graphics structs, UI/composition/system types, foundation async/events.
- Integration role: Core capture pipeline consumed by recording/streaming overlays.
- Risks: Contract-version feature gating, close/dispose sequencing, and event-thread dispatch correctness.
- Study notes: Check free-threaded pool behavior and whether dirty regions are reported or stubbed.

### `sources/gaming/wine/include/windows.graphics.capture.interop.idl`
- Purpose: COM interop bridge to create capture items from `HWND`/`HMONITOR`.
- Important symbols/configuration: `IGraphicsCaptureItemInterop` with `CreateForWindow` and `CreateForMonitor`.
- Dependencies: `windows.graphics.capture.idl`, composition headers, Win32 handle types via `sdkddkver.h` include chain.
- Integration role: Native desktop entry point for WinRT capture in non-UWP contexts.
- Risks: IID-based object creation must return correct WinRT interface/object identity.
- Study notes: Verify COM activation path and handle validation behavior.

### `sources/gaming/wine/include/windows.graphics.directx.direct3d11.idl`
- Purpose: WinRT wrappers for D3D11 device/surface abstractions.
- Important symbols/configuration: `IDirect3DDevice::Trim`, `IDirect3DSurface::Description`, surface/multisample structs.
- Dependencies: `windows.graphics.directx.idl`, foundation `IClosable`, collections.
- Integration role: Shared GPU resource abstraction for capture/imaging/holographic.
- Risks: ABI bridge to native D3D objects is sensitive to lifetime/refcount issues.
- Study notes: Confirm close semantics and description field mapping to DXGI texture info.

### `sources/gaming/wine/include/windows.graphics.directx.direct3d11.interop.idl`
- Purpose: Native interop helpers between DXGI and WinRT D3D11 abstractions.
- Important symbols/configuration: `CreateDirect3D11DeviceFromDXGIDevice`, `IDirect3DDxgiInterfaceAccess::GetInterface`.
- Dependencies: `dxgi.idl`, WinRT D3D11 IDL, COM base types.
- Integration role: Critical conversion layer used by graphics/capture APIs.
- Risks: Interface querying must preserve correct underlying native interfaces and threading expectations.
- Study notes: Validate supported IID set and failure modes for unsupported interfaces.

### `sources/gaming/wine/include/windows.graphics.directx.idl`
- Purpose: DirectX WinRT enums, mainly pixel formats and alpha mode.
- Important symbols/configuration: Very large `DirectXPixelFormat` enum (DXGI-like constants), `DirectXAlphaMode`.
- Dependencies: Foundation collections/contracts.
- Integration role: Canonical format vocabulary shared by graphics/imaging/capture APIs.
- Risks: Numeric enum mismatch causes subtle format conversion/render bugs.
- Study notes: Spot-check enum values against DXGI constants, especially later contract additions.

### `sources/gaming/wine/include/windows.graphics.display.idl`
- Purpose: Display info/runtime APIs including orientation, DPI, color profile, HDR metadata/capabilities.
- Important symbols/configuration: `DisplayInformation` interfaces v1-v5, `AdvancedColorInfo`, `ResolutionScale`, events for orientation/DPI/color/hdr changes.
- Dependencies: `windows.graphics.idl`, `windows.storage.streams.idl`, foundation async/events.
- Integration role: Display capability and state reporting for rendering/capture pipelines.
- Risks: Multi-interface versioning and dynamic event updates can drift from host display reality.
- Study notes: Validate `GetForCurrentView` semantics and advanced color support reporting.

### `sources/gaming/wine/include/windows.graphics.effects.idl`
- Purpose: Minimal graphics effect interface contracts.
- Important symbols/configuration: `IGraphicsEffect` (name property) requiring marker interface `IGraphicsEffectSource`.
- Dependencies: Foundation/contracts only.
- Integration role: Base effect contract consumed by higher-level imaging/composition components.
- Risks: Small surface; primary risk is missing downstream implementations.
- Study notes: Track where effect implementations derive from these interfaces.

### `sources/gaming/wine/include/windows.graphics.holographic.idl`
- Purpose: Holographic rendering/session/camera/frame contracts for mixed reality.
- Important symbols/configuration: Camera pose/render parameters/frame prediction/session APIs, adapter/stereo transform structs, static capability flags (`IsSupported`, `IsAvailable`, `IsConfigured`), camera add/remove event args with deferral.
- Dependencies: Numerics, Direct3D11, perception/spatial, UI core, foundation events/collections.
- Integration role: Advanced XR API surface tied to rendering and spatial coordinate systems.
- Risks: Complex timing/spatial transforms and event deferral flow; commented-out static interface suggests partial implementation.
- Study notes: Prioritize `CreateNextFrame`/present flow and spatial transform retrieval behavior.

### `sources/gaming/wine/include/windows.graphics.idl`
- Purpose: Core graphics structs and lightweight geometry interface.
- Important symbols/configuration: `DisplayAdapterId`, `DisplayId`, `PointInt32`, `RectInt32`, `SizeInt32`, `IGeometrySource2D`.
- Dependencies: Foundation types/contracts/collections.
- Integration role: Common struct definitions used by capture/display and related APIs.
- Risks: Struct ABI/layout correctness is critical for cross-component interoperability.
- Study notes: Verify serialization/marshalling for `RectInt32`/`SizeInt32` usage in capture dirty regions.

### `sources/gaming/wine/include/windows.graphics.imaging.idl`
- Purpose: Software bitmap and bitmap buffer WinRT contracts.
- Important symbols/configuration: Pixel/alpha/access enums, bitmap structs, `ISoftwareBitmap` manipulation APIs, static conversion/copy async from `IDirect3DSurface`, `IBitmapBuffer` plane access.
- Dependencies: Direct3D11 surface interfaces, storage streams, foundation async/memory buffer.
- Integration role: CPU-side imaging and GPU-to-CPU frame extraction path.
- Risks: Buffer ownership/locking and pixel format conversion correctness/performance.
- Study notes: Check plane description math and async surface copy implementation details.

### `sources/gaming/wine/include/windows.h`
- Purpose: Umbrella Win32 header aggregator for Wine, mirroring SDK include behavior.
- Important symbols/configuration: Include guards, `RC_INVOKED` resource path, `WIN32_LEAN_AND_MEAN` and feature macros controlling optional headers, OLE/service/imm conditional includes.
- Dependencies: Broad Win32 header tree (`winbase.h`, `winuser.h`, etc.).
- Integration role: Entry point for C/C++ code needing standard Windows API declarations in Wine.
- Risks: Macro-controlled include order can change symbol visibility and conflict patterns.
- Study notes: When debugging missing types/macros, inspect macro state (`WIN32_LEAN_AND_MEAN`, `NO*` flags, `__WINESRC__`).

