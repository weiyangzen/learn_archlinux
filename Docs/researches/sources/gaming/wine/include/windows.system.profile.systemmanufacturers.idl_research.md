# Research: sources/gaming/wine/include/windows.system.profile.systemmanufacturers.idl

Source group: `group-019963-8d26f0c4033f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/include/windows.storage.idl`
- **Purpose:** Core WinRT `Windows.Storage` surface for app data, known folders, storage items/files/folders, and stream transactions in Wine’s IDL layer.
- **Important symbols/configuration:**  
  - Enums: `ApplicationDataLocality`, `KnownFolderId`, `KnownFoldersAccessStatus`, `CreationCollisionOption`, `FileAccessMode`, `FileAttributes`, `StorageItemTypes`, etc.  
  - Main interfaces: `IApplicationData*`, `IApplicationDataContainer`, `IStorageItem`, `IStorageFile`, `IStorageFolder`, `IKnownFoldersStatics*`.  
  - `#ifndef _WINDOWS_APPLICATIONDATA` gates a large subset (storage item/file/folder and known-folder APIs) for split builds/duplicate-definition control.  
  - `#pragma makedep header install winmd` under `__WIDL__` marks it as generated metadata input.
- **Dependencies:** Imports foundation/async/event contracts plus `windows.storage.fileproperties`, `windows.storage.search`, `windows.storage.streams`, and `windows.system` (`User` interop).
- **Integration role:** Central contract consumed by `windows.system.idl` and `windows.storage.streams.idl`; defines many async generic declarations used across related namespaces.
- **Risks/gaps:** Many members are commented out (provider/static/property extensions), so API coverage is intentionally partial; contract-versioned members (e.g., `UniversalApiContract` 10/11/12) can cause behavior mismatches if runtime stubs don’t enforce version semantics.
- **Study notes:** Track implemented vs commented APIs first; verify `KnownFolders` access flow (`RequestAccessAsync` + `GetFolderAsync`) and `SetVersionAsync` deferral path because apps may depend on migration semantics.

### `sources/gaming/wine/include/windows.storage.search.idl`
- **Purpose:** Minimal namespace stub for `Windows.Storage.Search`.
- **Important symbols/configuration:** Only forward-declares `IStorageFolderQueryOperations`; multiple imports are commented out.
- **Dependencies:** Foundation, async/event, fileproperties, streams.
- **Integration role:** Satisfies type references from `windows.storage.idl` without full query API implementation.
- **Risks/gaps:** Very incomplete surface; callers expecting full query/filter APIs will hit missing implementations.
- **Study notes:** Treat as placeholder; map where `IStorageFolderQueryOperations` is actually implemented before relying on search features.

### `sources/gaming/wine/include/windows.storage.streams.idl`
- **Purpose:** Defines WinRT stream/buffer primitives (`IBuffer`, `IInputStream`, `IOutputStream`, `IRandomAccessStream`, `DataWriter`, reference factories).
- **Important symbols/configuration:**  
  - Enums: `ByteOrder`, `InputStreamOptions`, `UnicodeEncoding`.  
  - Core interfaces: `IDataWriter`, `IRandomAccessStream*`, `IRandomAccessStreamReferenceStatics`.  
  - Runtimeclasses include `Buffer`, `DataWriter`, `InMemoryRandomAccessStream`, `RandomAccessStreamReference`.
- **Dependencies:** Imports `windows.foundation`; cross-namespace dependency on `Windows.Storage.IStorageFile` for `CreateFromFile`.
- **Integration role:** Foundational transport layer used by storage/user/profile APIs (`GetPictureAsync`, file open/read/write, system identification buffer IDs).
- **Risks/gaps:** Generic async signatures are extensive and easy to mismatch in implementation; COM/WinRT lifetime correctness (`DetachBuffer`, `IClosable`) is critical.
- **Study notes:** Validate ABI for async-with-progress operations and stream cloning/position semantics first; these are common compatibility fault lines.

### `sources/gaming/wine/include/windows.system.idl`
- **Purpose:** WinRT `Windows.System` definitions for dispatcher queues, users, processor/key enums.
- **Important symbols/configuration:**  
  - Large `VirtualKey` map plus `VirtualKeyModifiers`.  
  - Dispatcher model: `IDispatcherQueue`, `IDispatcherQueueController`, timer/events/shutdown deferral.  
  - User model: `IUser` (`GetPropertyAsync`, `GetPictureAsync`), `UserType`, `UserAuthenticationStatus`.
- **Dependencies:** Imports storage + streams; depends on `IPropertySet`, `IRandomAccessStreamReference`.
- **Integration role:** Provides threading/event loop primitives referenced by `windows.ui.core` and user object consumed by storage/profile APIs.
- **Risks/gaps:** `IUserStatics` is declared but not surfaced as active runtime static (commented in `User` class), so discovery/list APIs may be missing.
- **Study notes:** Confirm dispatcher queue behavior vs CoreDispatcher integration and check alias key values (e.g., Kana/Hangul, Hanja/Kanji) for exact parity.

### `sources/gaming/wine/include/windows.system.power.idl`
- **Purpose:** Minimal power namespace with `BatteryStatus`.
- **Important symbols/configuration:** Single enum (`NotPresent`, `Discharging`, `Idle`, `Charging`) under `UniversalApiContract 1.0`.
- **Dependencies:** Only `inspectable` + foundation contract import.
- **Integration role:** Basic type exposure for apps checking power state.
- **Risks/gaps:** No runtimeclasses/interfaces here; only type contract, so actual value sourcing must be elsewhere.
- **Study notes:** Verify any consumers expect additional power APIs not present in this file.

### `sources/gaming/wine/include/windows.system.profile.idl`
- **Purpose:** System/profile identity and analytics metadata APIs.
- **Important symbols/configuration:**  
  - `SystemIdentificationSource` enum.  
  - `AnalyticsInfo`/`AnalyticsVersionInfo` statics + properties.  
  - `SystemIdentification` statics returning `SystemIdentificationInfo` (`IBuffer` ID + source).
- **Dependencies:** Streams (`IBuffer`), `windows.system` (`User`), foundation contracts.
- **Integration role:** Bridges system identity and user-specific IDs; used by telemetry/licensing-style app logic.
- **Risks/gaps:** Several v2/vnext interfaces are declared but commented out in runtimeclass bindings (`IAnalyticsInfoStatics2`, `IAnalyticsVersionInfo2`).
- **Study notes:** Ensure ID source semantics (TPM/UEFI/Registry) and fallback behavior match Windows expectations.

### `sources/gaming/wine/include/windows.system.profile.systemmanufacturers.idl`
- **Purpose:** OEM/manufacturer profile contract slice for SMBIOS serial retrieval.
- **Important symbols/configuration:** Custom `apicontract SystemManufacturersContract` and `SmbiosInformation.SerialNumber` static property.
- **Dependencies:** Foundation + contracts only.
- **Integration role:** Supplies optional manufacturer metadata beyond base `UniversalApiContract`.
- **Risks/gaps:** Contractversioning is separate (`contractversion(3.0)` + class contract 1.0), easy to mis-handle if contract registration is incomplete.
- **Study notes:** Confirm contract exposure and `SerialNumber` privacy/permission behavior in Wine implementation.

### `sources/gaming/wine/include/windows.system.threading.idl`
- **Purpose:** ThreadPool static work-item submission API.
- **Important symbols/configuration:** `WorkItemPriority`, `WorkItemOptions`, `WorkItemHandler`, and `IThreadPoolStatics.RunAsync` overload family.
- **Dependencies:** Foundation async/action and contracts.
- **Integration role:** Lightweight task scheduling surface used by WinRT apps for background dispatch.
- **Risks/gaps:** Only static ThreadPool API is modeled; deeper timer/periodic threading APIs are absent.
- **Study notes:** Validate overload resolution and callback execution context assumptions (priority/options handling).

### `sources/gaming/wine/include/windows.system.userprofile.idl`
- **Purpose:** User profile/globalization + advertising ID APIs.
- **Important symbols/configuration:**  
  - `IGlobalizationPreferencesStatics` (calendars, clocks, currencies, languages, region, week start).  
  - `IAdvertisingManagerStatics.AdvertisingId`.  
  - Additional statics interfaces declared but commented out in runtimeclass metadata.
- **Dependencies:** `windows.globalization.idl` and standard WinRT base imports.
- **Integration role:** Locale and user-targeting metadata that UI and content formatting code consume.
- **Risks/gaps:** Partial interface activation (v2/v3 statics disabled) can break newer app expectations; advertising ID has privacy-sensitive semantics.
- **Study notes:** Cross-check globalization data sources and ensure deterministic fallback when system locale data is incomplete.

### `sources/gaming/wine/include/windows.ui.composition.idl`
- **Purpose:** Large WinRT composition API surface (visual tree, brushes, animations, effects, compositor, targets).
- **Important symbols/configuration:**  
  - Core enums for animation/render behavior (`CompositionBatchTypes`, `CompositionStretch`, etc.).  
  - Object hierarchy: `CompositionObject` base; `Visual`, `ContainerVisual`, `SpriteVisual`; animation classes; effect/device/surface classes.  
  - Extensive use of `composable`, `activatable`, `static`, contract-version tags.  
  - Many advanced interfaces are present but commented out, indicating incremental coverage.
- **Dependencies:** Numerics, DirectX pixel/alpha types, graphics effects, `windows.ui`, `windows.ui.core`, `windows.system`.
- **Integration role:** Primary retained-mode composition layer for modern UI/animation; interconnects with CoreWindow/CoreDispatcher and interop surface.
- **Risks/gaps:** Huge API breadth with many stubs/omissions; event/lifetime/threading behavior must match WinRT closely. Commented higher-contract interfaces may cause missing feature cliffs on newer apps.
- **Study notes:** Prioritize `Compositor` factory methods, `Visual` property animation, and batch completion events; these are common compatibility paths.

### `sources/gaming/wine/include/windows.ui.composition.interop.idl`
- **Purpose:** COM interop bridge (`IUnknown`-based) for composition with native handles/swapchains/devices.
- **Important symbols/configuration:** `ICompositorInterop` with `CreateCompositionSurfaceForHandle`, `CreateCompositionSurfaceForSwapChain`, `CreateGraphicsDevice`.
- **Dependencies:** Imports composition IDL and `sdkddkver.h`; uses raw `HANDLE`/`IUnknown`.
- **Integration role:** Connects WinRT composition graph to low-level graphics backends (DXGI/D3D-style objects).
- **Risks/gaps:** ABI-sensitive interop boundary; incorrect handle/object expectations can break rendering or crash.
- **Study notes:** Verify GUID/method signatures against Windows headers and test both handle- and object-based creation paths.

### `sources/gaming/wine/include/windows.ui.core.idl`
- **Purpose:** Core windowing/input dispatch API (`CoreWindow`, `CoreDispatcher`, cursor, event args).
- **Important symbols/configuration:**  
  - Enums for dispatcher priority, process loop mode, key states, window activation/flow.  
  - Structs `CorePhysicalKeyStatus`, `CoreProximityEvaluation`.  
  - `ICoreWindow` exposes heavy event surface (keyboard, pointer, visibility, size, activation, touch-hit testing).  
  - Versioned interfaces `ICoreWindow2..5`.
- **Dependencies:** `windows.system` (keys/dispatcher queue), `windows.ui`, `windows.ui.input`; some imports intentionally commented.
- **Integration role:** Central UI event pump and state surface that composition and input APIs build on.
- **Risks/gaps:** Large event-driven contract; marshal mode varies (`agile` vs `standard`). Missing optional interfaces (commented) may affect advanced apps.
- **Study notes:** Focus on event token lifecycle, pointer capture semantics, and dispatcher thread-access rules.

### `sources/gaming/wine/include/windows.ui.idl`
- **Purpose:** Base UI types/utilities: `Color`, `WindowId`, color helpers, named color catalog, `UIContext`.
- **Important symbols/configuration:**  
  - Structs `Color` (ARGB bytes) and `WindowId` (u64, contract 12.0).  
  - `ColorHelper.FromArgb` and `ToDisplayName`.  
  - `Colors` static class exposes exhaustive named colors.
- **Dependencies:** Foundation/base WinRT imports.
- **Integration role:** Shared primitive types used by composition (`Windows.UI.Color`) and broader UI APIs.
- **Risks/gaps:** Very broad static color property list; implementation completeness/consistency matters for API parity.
- **Study notes:** Validate color constants and `WindowId` contract gating behavior for older-target apps.

### `sources/gaming/wine/include/windows.ui.input.idl`
- **Purpose:** Pointer input data model (`PointerPoint`, properties, transforms, static point retrieval).
- **Important symbols/configuration:**  
  - `PointerUpdateKind` enum.  
  - `IPointerPoint` and `IPointerPointProperties` expose device, coordinates, pressure/tilt/twist/buttons/wheel/contact data.  
  - `IPointerPointStatics` supports current/intermediate points with optional transform.
- **Dependencies:** `windows.devices.input`, `windows.system`, `windows.ui.core`, foundation imports.
- **Integration role:** Feeds pointer event args in `windows.ui.core`; bridges raw device state into WinRT input abstractions.
- **Risks/gaps:** `marshaling_behavior(none)` can complicate cross-thread/use-site assumptions; naming quirk `pointer_id` getter may require careful projection handling.
- **Study notes:** Verify transform path (`IPointerPointTransform`) and optional values (`ZDistance` via `IReference<FLOAT>`) for ABI/projection correctness.

