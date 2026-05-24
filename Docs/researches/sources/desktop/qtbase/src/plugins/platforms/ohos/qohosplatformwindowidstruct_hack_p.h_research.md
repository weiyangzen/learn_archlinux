# Research: sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformwindowidstruct_hack_p.h

Source group: `group-014589-9932c76ce2a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformservices.cpp`
- **Purpose:** Implements OHOS `QPlatformServices` behavior for URL/document opening and platform color picking.
- **Important symbols/config:** `QOhosColorPicker`, `QOhosPlatformServices::openUrl/openDocument`, `QOhosWantConstantFlags`, URI converters `mapPathToOhosUriInJsThread` / `mapOhosFileUriToPathInJsThread`.
- **Dependencies:** Qt N-API bridge (`QNapi`, `JsState`), `QOhosQpaFunctions`, OHOS File URI C APIs (`OH_FileUri_GetUriFromPath`, `OH_FileUri_GetPathFromUri`), Ability `context.startAbility`.
- **Integration role:** Bridge from Qt app APIs (`QDesktopServices`-style operations) to OHOS ability intents/wants; routes local files, directories, and web URLs differently.
- **Risks:** Hardcoded file manager target (`com.huawei.hmos.filemanager`/`MainAbility`), broad read+write URI flags on file open, async success/failure depends on JS promise path, potential memory leak pattern in `qScopeGuard(std::bind(::free, outputPtr))` because `outputPtr` is bound before assignment.
- **Study notes:** Compare its URI conversion helper with the similar helper in `qohosqpafunctionsimpl.cpp` for consistency and possible shared fix.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformservices.h`
- **Purpose:** Declares OHOS platform services adapter class.
- **Important symbols/config:** `QOhosPlatformServices` overrides: `hasCapability`, `openUrl`, `openDocument`, `desktopEnvironment`, `colorPicker`; static URI mapping helpers.
- **Dependencies:** `QPlatformServices`, Qt URL/window abstractions, C++ `std::string`.
- **Integration role:** Public interface contract consumed by platform integration when wiring Qt service capabilities.
- **Risks:** URI mapping helpers are marked “in JS thread” by name; misuse from wrong thread could create subtle runtime issues.
- **Study notes:** Header is minimal; behavior/risk is almost entirely in `.cpp`.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformtheme.cpp`
- **Purpose:** Defines OHOS theme implementation: palettes, fonts, theme hints, color-scheme sync, dialog and tray integration.
- **Important symbols/config:** Large color structs (`PalettesColors`, `AllPalletesColors`), `make*Palette` helpers, fixed constants `mouseDoubleClickDistance=60`, `mouseDoubleClickInterval=300`, `QOhosPlatformTheme` ctor with dark-mode data source.
- **Dependencies:** `QPlatformTheme`, `QWindowSystemInterface`, `QOhosQpaFunctions` (dark mode config), OHOS dialog helper factory, system tray factory.
- **Integration role:** Core visual/system hint provider for all widgets on OHOS; reacts to OHOS configuration changes and triggers Qt theme-change delivery.
- **Risks:** Extensive hardcoded colors and fixed interaction constants may drift from system UX; unsupported `ColorScheme` path aborts; some palette role assignments appear duplicated/overriding earlier entries (easy maintenance foot-gun).
- **Study notes:** Palette-generation is deterministic and centralized; good candidate for snapshot tests (per role/group) if regressions become frequent.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformtheme.h`
- **Purpose:** Declares OHOS platform theme class and state holders.
- **Important symbols/config:** `defaultWheelScrollLines=3`, theme/font maps (`m_themesPalettes`, `m_fonts`), dark-mode supplier callback storage.
- **Dependencies:** Qt `QPlatformTheme`, palette/font containers (`QMap`, `QHash`), `QOhosOptional` supplier pattern.
- **Integration role:** Interface surface consumed by Qt GUI stack for palette/font/hints and platform-native dialog/tray choices.
- **Risks:** `m_themesPalettes[colorScheme()]` usage in impl can create empty map entry for unknown scheme.
- **Study notes:** Wheel scroll lines is mutable via setter; likely used by settings bridge elsewhere.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformvulkaninstance.cpp`
- **Purpose:** OHOS Vulkan instance bootstrapper.
- **Important symbols/config:** Loads `QLibrary("vulkan")`, calls base `init(&m_lib)`, enables instance extension `VK_OHOS_surface`.
- **Dependencies:** `QBasicPlatformVulkanInstance`, `QVulkanInstance`, dynamic loader (`QLibrary`).
- **Integration role:** Connects Qt Vulkan backend to OHOS surface extension during instance creation/adoption.
- **Risks:** If library load fails, object remains partially functional and later calls depend on base behavior; extension hardcoded (platform-specific).
- **Study notes:** Very small shim; most logic delegated to Qt’s basic Vulkan platform layer.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformvulkaninstance.h`
- **Purpose:** Declares OHOS Vulkan platform instance wrapper.
- **Important symbols/config:** `QOhosPlatformVulkanInstance`, `createOrAdoptInstance()`, members `m_instance`, `m_lib`.
- **Dependencies:** Qt private Vulkan platform header and `QLibrary`.
- **Integration role:** Type used by platform integration to supply OHOS-specific Vulkan setup.
- **Risks:** Raw pointer `m_instance` lifetime ownership is external.
- **Study notes:** No extra policy beyond extension injection and library load.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformwindow.cpp`
- **Purpose:** Implements base OHOS platform window behavior: geometry/visibility, flags/state, screen routing, property tags, expose lifecycle, input grabs, and bridge points for native view/surface subclasses.
- **Important symbols/config:** Static property descriptors (`subWindowOfTagProperty`, `windowBrightnessProperty`, etc.), `decorationPreset`, `frameMargins`, `setSurfaceConsumer`, `setDisplayIdFromOhos`, `windowEvent`.
- **Dependencies:** `QPlatformWindow`, `QWindowSystemInterface`, `QOhosPlatformIntegration`, `QOhosView/QOhosSurface`, input context/handler, screen manager, runtime mode helpers.
- **Integration role:** Central base class between Qt window model and OHOS-native view/window objects; subclasses provide concrete `ownedViewOrNull`/`ownedSurfaceOrNull`.
- **Risks:** Multiple fatal-abort paths for invalid states, hardcoded title-bar height fallback, many operations assume non-null native view in paths that do not re-check, static casts to OHOS-specific handles.
- **Study notes:** This file is a high-leverage behavior hub; follow subclasses for concrete lifecycle guarantees before modifying nullability-sensitive paths.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformwindow.h`
- **Purpose:** Declares the OHOS platform window base API and property-tagging surface.
- **Important symbols/config:** Enums (`DecorationPreset`, `ScreenChangeResult`, `NativeNodeRenderFitPolicy`), static property helpers/templates, lifecycle hooks (`initialize`, `windowEvent`), protected OHOS sync methods.
- **Dependencies:** Qt platform window abstractions, OHOS property system (`QOhosPropertyDescriptor`, `QOhosPropertiesStore`), optional type.
- **Integration role:** Contract for derived OHOS window implementations and external helper APIs that set/read custom window/widget properties.
- **Risks:** Templates accept generic `QObject*`; misuse triggers runtime aborts rather than compile-time safety.
- **Study notes:** Includes metatype registration for `NativeNodeRenderFitPolicy`, enabling QVariant/property transport.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplatformwindowidstruct_hack_p.h`
- **Purpose:** Defines a strict-layout struct used as WinID payload for OHOS/ArkUI interop.
- **Important symbols/config:** `QtOhos::WindowIdStruct` fields: `nodeType`, `content`, `stack`, fixed `nodeOwner[8]`, `nodePrivate`.
- **Dependencies:** ArkUI native node types (`arkui/native_node.h`).
- **Integration role:** ABI bridge for clients expecting this exact binary layout.
- **Risks:** Comment explicitly forbids refactor; any layout change breaks consumers.
- **Study notes:** Treat as ABI contract, not normal internal struct.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplugincore.cpp`
- **Purpose:** Implements core JS-thread/Qt-thread orchestration, JS state singleton, ability-peer registry, enum mapping, symbol caching, and blocking-call gateway glue.
- **Important symbols/config:** `JsStateImpl`, `PreQueuingTasksExecutor`, `makeJsThreadTasksExecutor` (`Napi::ThreadSafeFunction` batching), global helpers (`invokeInJsThread*`, `runInJsThreadAndWait`, `tryInvokeInQtThreadAndTryWaitForContinue`), `JsWindowsTracker`.
- **Dependencies:** N-API (`napi.h`), Qt OHOS thread gateways, app function abstraction, ability peer abstractions, logger, futures/mutexes.
- **Integration role:** Foundation layer used by nearly all OHOS plugin components to safely cross JS/Qt thread boundaries and access ability context.
- **Risks:** Deadlock/timeouts are explicitly managed but still easy to regress; singleton mutable state means ordering/initialization bugs can cascade; many operations assume correct thread affinity.
- **Study notes:** Understand this file before touching any async feature in OHOS plugin; it defines the de-facto concurrency model.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosplugincore.h`
- **Purpose:** Declares plugin core types and APIs: custom optional type, ability/app interfaces, JS-state interface, thread bridge helpers, enum metadata hooks.
- **Important symbols/config:** `QOhosOptional<T>` manual storage implementation, `QAbilityPeer` / `QUiAbilityPeer`, `AppFunctions`, `JsState`, cross-thread invocation APIs, `OhosEnumMeta` specialization for `QOhosAbilityOnContinueResult`.
- **Dependencies:** Qt core private OHOS/NAPI headers, std atomics/optionals/typeinfo/functionals.
- **Integration role:** Primary shared contract header across OHOS platform plugin modules.
- **Risks:** `QOhosOptional` supports only copyable types and manual lifetime management; `value()` throws/aborts on empty; heavy template/API surface can propagate ABI coupling.
- **Study notes:** Thread APIs in this header are central; many higher-level modules wrap them but do not replace their semantics.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohospointerstyle.h`
- **Purpose:** Defines OHOS pointer style enum mirror and enum metadata mapping for JS interop.
- **Important symbols/config:** `enum class QOhosPointerStyle` (44 values), `QtOhos::OhosEnumMeta<QOhosPointerStyle>` with OHOS module path `@ohos.multimodalInput.pointer.PointerStyle`.
- **Dependencies:** `qohosplugincore.h` enum mapping infrastructure.
- **Integration role:** Enables typed conversion between C++ cursor styles and OHOS JS enum values.
- **Risks:** Must stay synchronized with upstream OHOS enum names/values.
- **Study notes:** Good example of how platform enums are mapped via `OhosEnumMeta`.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosqabilityinstancesmanager.cpp`
- **Purpose:** Manages UIAbility instance lifecycle and mapping between OHOS wants and Qt-side ability peers/windows.
- **Important symbols/config:** Internal want keys (`io.qt.private.*`), per-process request-id hash (`pid` + fixed seed), `QAbilityPeerImpl`, `QUiAbilityPeerImpl`, `QAbilityInstancesManagerImpl`, close-request promise flow with 9s auto-resolve.
- **Dependencies:** `qohosplugincore`, N-API wrappers, device info, close-event context, platform window/view, threading bridges.
- **Integration role:** Core runtime registry for started/auto-started ability instances, startup handshake, close/continue request mediation.
- **Risks:** Many invalid-state paths abort hard; startup handshake depends on matching instance IDs in wants; timer-based close fallback (`DontClose`) may mask hangs; identity checks rely on caller fields and process markers.
- **Study notes:** Critical for multi-window/multi-ability correctness; trace `startNewInstance` + `handleStartedUiInstance` together when debugging race conditions.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosqabilityinstancesmanager.h`
- **Purpose:** Declares interfaces for ability-instance management and UIAbility backend callbacks.
- **Important symbols/config:** `QUiAbilityPeerBackend` (close/continue handlers), `QAbilityInstancesManager` factory and lifecycle APIs.
- **Dependencies:** N-API wrapper types, `qohosplugincore` abstractions, standard containers/functions.
- **Integration role:** Abstraction boundary used by JS/ability wiring code and higher-level platform logic.
- **Risks:** API expects strict call ordering (`registerPendingAutoStartedInstance`, start/handle paths); misuse likely fatal in impl.
- **Study notes:** Header is interface-heavy; operational semantics are in `.cpp`.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosqpafunctions_p.h`
- **Purpose:** Declares internal OHOS QPA capability surface exposed to the rest of Qt/OHOS plugin code.
- **Important symbols/config:** Large API including window controls, start options, ability continuation, file-share permission management, share-kit, want consumers, dark mode/font scale data sources.
- **Dependencies:** Qt core/gui types, `qohosplugincore`, OHOS-specific semantics encoded as enums/structs.
- **Integration role:** High-level façade for platform features; many modules call `QtOhos::getQOhosQpaFunctions()` instead of direct JS/native APIs.
- **Risks:** Very broad interface raises cohesion and regression risk; type-heavy structs may drift from OHOS API evolution.
- **Study notes:** Use as an index of “officially supported” OHOS plugin capabilities.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosqpafunctionsimpl.cpp`
- **Purpose:** Concrete implementation of `QOhosQpaFunctions` bridging Qt calls to OHOS JS APIs and native C APIs.
- **Important symbols/config:** Start-options conversion (`convertStartOptionsToNapiObject`), config data-source plumbing (`makeOhosConfigValueDataSource`), ability/process startup APIs, ShareKit integration, file-share permission wrappers, restart logic (`restartApp` with retry+SIGKILL fallback).
- **Dependencies:** Extensive: JS bridge, platform window/integration, ShareKit, clipboard, file URI/share C APIs, device info, QWindowProxyRegistry, OHOS enums modules.
- **Integration role:** Operational backend for most platform-specific features consumed by theme, services, window, and app-facing APIs.
- **Risks:** Threading complexity and async callback lifetimes; multiple fatal aborts on bad input types; repeated `qScopeGuard(std::bind(::free, outputPtr))` pattern likely leaks converted URI buffers; SDK-version-gated options can silently be ignored with warnings.
- **Study notes:** This is the heaviest integration file; if investigating behavior mismatches, first check conversion/mapping helpers and JS promise error paths here.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosruntimedevicetypeandmode.cpp`
- **Purpose:** Determines runtime device-type/mode classification for OHOS.
- **Important symbols/config:** `queryQOhosRuntimeDeviceAndMode()`, `isHandheldDeviceType()`, uses 2-in-1 / phone/tablet + PC-window-mode setting.
- **Dependencies:** `QOhosDeviceInfo`, `QOhosSettings`, logger.
- **Integration role:** Shared decision point for behavior branches that depend on runtime form factor/mode.
- **Risks:** Unknown device type falls back to `_2in1` after critical log, which may misclassify new form factors.
- **Study notes:** Small but policy-significant; keep aligned with device taxonomy updates.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosruntimedevicetypeandmode.h`
- **Purpose:** Declares runtime device/mode enum and query helpers.
- **Important symbols/config:** `QOhosRuntimeDeviceTypeAndMode` bit-style enum values, `operator|` overload.
- **Dependencies:** Qt global/type traits.
- **Integration role:** Shared type used by runtime mode decision logic across plugin.
- **Risks:** Bitwise operator exists, but no helper for testing flags shown here; callers must handle bit semantics carefully.
- **Study notes:** Enum currently has three modes; extensions should preserve bit compatibility.

