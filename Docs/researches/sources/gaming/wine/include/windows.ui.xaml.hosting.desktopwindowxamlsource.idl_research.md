# Research: sources/gaming/wine/include/windows.ui.xaml.hosting.desktopwindowxamlsource.idl

Source group: `group-019964-94d61496e767`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/include/windows.ui.notifications.idl`
- **Purpose:** WinRT IDL surface for `Windows.UI.Notifications` (toast/tile/badge/user notifications), including legacy XML-template APIs and newer adaptive/user-scoped APIs.
- **Important symbols/configuration:** Large enum set (`ToastTemplateType`, `TileTemplateType`, `NotificationUpdateResult`, `ToastNotificationMode`, etc.); many versioned interfaces (`IToastNotification*`, `IToastNotificationManagerForUser*`, `IScheduledToastNotification*`); `declare` block for WinRT generic projections (`IVectorView<T>`, `IAsyncOperation<T>`, typed event handlers).
- **Dependencies:** Imports WinRT base/async/events/contracts plus `windows.foundation`, `windows.data.xml.dom`, `windows.system`, `windows.applicationmodel`.
- **Integration role:** Defines ABI contract Wine needs for WinRT metadata/projection and COM activation of notification objects/managers.
- **Risks:** Extremely broad API surface and many contract versions (up to `UniversalApiContract 15.0`) increase stub/behavior gaps risk; event + async + per-user paths are easy compatibility failure points; marshaling/threading attributes vary (`agile`, `standard`, `mta`, `both`).
- **Study notes:** Track feature families separately: payload objects (`ToastNotification`, `TileNotification`), managers (`*UpdateManager`, `ToastNotificationManager`), schedulers (`Scheduled*`), history/collections/user-notification APIs.

### FILE: `sources/gaming/wine/include/windows.ui.text.core.idl`
- **Purpose:** WinRT Core Text input/edit-context API (IME/composition, text/selection/layout request pipeline).
- **Important symbols/configuration:** `CoreTextRange` struct; enums for update results/reasons/input scope/pane policy; central `ICoreTextEditContext` with request/update/composition/focus events and notify methods.
- **Dependencies:** Imports `windows.globalization`, `windows.ui.viewmanagement`, and `windows.ui.text` (notably `UnderlineType` + `UIElementType` references).
- **Integration role:** Bridges app text controls with platform text services and IME lifecycle.
- **Risks:** Correct deferral/cancellation/event ordering is critical; many mutable `Result` properties mean host behavior can diverge if callbacks are incomplete; input scope enum is large and locale-sensitive.
- **Study notes:** Model flow as: platform requests (`TextRequested`/`SelectionRequested`/`LayoutRequested`) -> app responds -> app emits `Notify*` changes; composition events are distinct from plain text updates.

### FILE: `sources/gaming/wine/include/windows.ui.text.idl`
- **Purpose:** Minimal WinRT text namespace definition used here for underline semantics.
- **Important symbols/configuration:** `UnderlineType` enum (19 stylistic variants) and declared `IReference<UnderlineType>` projection.
- **Dependencies:** Basic WinRT imports plus globalization/foundation.
- **Integration role:** Shared type dependency for text formatting APIs (e.g., core text formatting update args).
- **Risks:** Low complexity, but enum value mismatches would propagate formatting differences.
- **Study notes:** Treat as a foundational type file rather than behavior-bearing API.

### FILE: `sources/gaming/wine/include/windows.ui.viewmanagement.core.idl`
- **Purpose:** WinRT API for core input view (software keyboard/input UI visibility, occlusion, focus transfer).
- **Important symbols/configuration:** `CoreInputView` interfaces v1-v4; enums for view kind/occlusion/focus direction; event args types for showing/hiding/occlusion/focus transfer.
- **Dependencies:** Uses `windows.ui.idl` (`UIContext`) and WinRT foundation collections/events.
- **Integration role:** Supplies per-view/context input-surface control and occlusion data to UI frameworks.
- **Risks:** API version layering (5.0/6.0/7.0/8.0/10.0) makes partial implementation likely; behavior around `TryCancel`, `TryShow*`, and XY focus transfer can be platform-specific.
- **Study notes:** `GetForCurrentView`/`GetForUIContext` are entry points; occlusion collections are key for layout adaptation when IME is visible.

### FILE: `sources/gaming/wine/include/windows.ui.viewmanagement.idl`
- **Purpose:** Broad WinRT view/UI settings/input pane/application-view management contract.
- **Important symbols/configuration:** `ApplicationView*`, `ApplicationViewSwitcher*`, `UISettings*`, `InputPane*`, `UIViewSettings`, `ViewModePreferences`; many enums (`UIElementType`, `ApplicationViewMode`, `ViewSizePreference`, etc.); declares custom contract `ViewManagementViewScalingContract`.
- **Dependencies:** Imports core UI, window management, devices enumeration, and foundation; references `Windows.UI.WindowManagement` types in `IApplicationView9`.
- **Integration role:** Central ABI for app window/view lifecycle, visual/system settings, and software keyboard interactions.
- **Risks:** Very wide, versioned surface with many async/event APIs; commented-out imports hint incomplete phone/popups coverage; mixed old/new view concepts may create compatibility inconsistencies.
- **Study notes:** Useful mental split: app-window control (`ApplicationView*`), cross-view switching (`ApplicationViewSwitcher*`), system/user settings (`UISettings*`), input surface (`InputPane*`).

### FILE: `sources/gaming/wine/include/windows.ui.windowmanagement.idl`
- **Purpose:** WinRT model for windowing environments and display regions (multi-region/windowing topology).
- **Important symbols/configuration:** `WindowingEnvironmentKind`, `IDisplayRegion`, `IWindowingEnvironment`, static `FindAll` APIs.
- **Dependencies:** Imports `windows.system`, `windows.ui`, `windows.ui.composition`, plus foundation collections/events.
- **Integration role:** Provides environment/region metadata consumed by higher-level view APIs (e.g., `ApplicationView9` in viewmanagement).
- **Risks:** Environment semantics (`Overlapped` vs `Tiled`) may differ by host/compositor; change event fidelity is important for responsive UI behavior.
- **Study notes:** Entry is `WindowingEnvironment.FindAll*`; then inspect `GetDisplayRegions` and per-region `Changed` events.

### FILE: `sources/gaming/wine/include/windows.ui.xaml.hosting.desktopwindowxamlsource.idl`
- **Purpose:** Classic COM interfaces for Desktop XAML hosting interop (non-WinRT metadata style).
- **Important symbols/configuration:** `IDesktopWindowXamlSourceNative` (`AttachToWindow`, `WindowHandle`) and v2 (`PreTranslateMessage`).
- **Dependencies:** Only `oaidl.idl`; uses Win32 `HWND`, `MSG`, `BOOL`.
- **Integration role:** Host bridge for embedding XAML islands into desktop HWND message loops.
- **Risks:** Marked `local`; ABI is process-local COM style, not projected WinRT class activation; message pre-translation correctness affects keyboard/input behavior.
- **Study notes:** Keep separate from `Windows.UI.Xaml` WinRT contracts; this is host interop plumbing.

### FILE: `sources/gaming/wine/include/windows.ui.xaml.idl`
- **Purpose:** Core XAML property system ABI definitions (dependency objects/properties/metadata/callback delegates).
- **Important symbols/configuration:** Delegates `CreateDefaultValueCallback`, `DependencyPropertyChangedCallback`, `PropertyChangedCallback`; interfaces `IDependencyObject*`, `IDependencyProperty*`, `IPropertyMetadata*`; runtime classes `DependencyObject`, `DependencyProperty`, `PropertyMetadata`, `DataTemplateKey`.
- **Dependencies:** Heavy WinRT/XAML graph imports including `windows.ui.xaml.interop` for `TypeName`.
- **Integration role:** Foundation for XAML object model/property storage/change notification and metadata registration.
- **Risks:** Dependency property semantics are subtle (default values, factory callbacks, callback registration tokens); composable classes require correct aggregation behavior; dispatcher/threading correctness is critical.
- **Study notes:** Trace property lifecycle: register DP -> attach metadata -> `GetValue/SetValue` -> callbacks (`RegisterPropertyChangedCallback` or metadata callback).

### FILE: `sources/gaming/wine/include/windows.ui.xaml.interop.idl`
- **Purpose:** Minimal XAML interop type metadata primitives.
- **Important symbols/configuration:** `TypeKind` enum and `TypeName { Name, Kind }` struct.
- **Dependencies:** Base WinRT imports only.
- **Integration role:** Shared type descriptor used by APIs like dependency property registration (`property_type`, `owner_type`).
- **Risks:** Low complexity; correctness mainly in type-name mapping/projection.
- **Study notes:** This is a utility namespace consumed by larger XAML IDLs.

### FILE: `sources/gaming/wine/include/windowscontracts.idl`
- **Purpose:** Declares top-level API contracts used by other WinRT IDLs.
- **Important symbols/configuration:** `Windows.Foundation.FoundationContract` (`contractversion(4)`), `Windows.Foundation.UniversalApiContract` (`contractversion(14)`), `Windows.Phone.PhoneContract` (`contractversion(1)`).
- **Dependencies:** None beyond WIDL pragmas/namespaces.
- **Integration role:** Contract/version anchor for `[contract(...)]` attributes across the WinRT headers.
- **Risks:** Other files reference `UniversalApiContract` versions up to `15.0`; this file’s declared contract version (`14`) may indicate lag or intentional metadata policy, worth validating in build/projection tooling.
- **Study notes:** Central place to audit contract-version policy consistency.

### FILE: `sources/gaming/wine/include/windowsx.h`
- **Purpose:** Legacy Win32 convenience macro header (message crackers, control helper macros, wrapper aliases).
- **Important symbols/configuration:** `SNDMSG`, `GET_WM_*` extractors/builders, `HANDLE_WM_*`/`FORWARD_WM_*` crackers, control macros (`Button_*`, `ComboBox_*`, `Edit_*`, etc.), C-runtime alias macros (`_fstr*`).
- **Dependencies:** Assumes broad Win32 type/message macro availability (`HWND`, `WPARAM`, `WM_*`, `SendMessage`, `GetWindowLongPtr`, etc.); guarded against Wine internal use via `#ifdef __WINESRC__ #error`.
- **Integration role:** Compatibility layer for legacy Windows codebases expecting `windowsx.h` macro ergonomics.
- **Risks:** Macro-heavy style can hide type bugs and side effects; many casts/truncations (`LOWORD`/`HIWORD`, `int)(short`) are architecture-sensitive; duplicate macro definitions exist (e.g., `ComboBox_LimitText` appears twice).
- **Study notes:** When debugging, expand macros to raw API calls; for new Wine code this file is intentionally discouraged.

