# Research: sources/desktop/qtbase/src/plugins/platforms/ohos/qohossinglethreadexecutor.cpp

Source group: `group-014590-9cc801e771b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosscreenmanager.cpp`
- **Purpose:** Owns OHOS display lifecycle for Qt: enumerate displays, register JS listeners (`change/add/remove/availableAreaChange`), create/remove `QOhosPlatformScreen`, and notify Qt (`QWindowSystemInterface`).
- **Important symbols/config:** `shouldIgnoreDisplay()` filters mirrored/virtual displays; `m_primaryDisplayId`; `JsScopeData` stores listener handles and per-display notifier map; callback event names are `"change"`, `"add"`, `"remove"`.
- **Dependencies:** `@ohos.display` JS APIs, `QOhosDisplayInfo`, `QOhosPlatformScreen`, thread bridges (`runInJsThreadAndWait`, `visitInQtThreadIfAlive`), `QWindowSystemInterface`.
- **Integration role:** Core bridge between OHOS display events and Qt screen model, including primary-screen switching.
- **Risks:** Fatal abort if primary display removed; duplicate add/remove events are only logged; display filtering policy may hide expected screens; race windows between JS event delivery and screen map updates.
- **Study notes:** `QOhosPlatformScreenHolder` RAII drives `handleScreenAdded/Removed`; primary change path can add missing primary on demand.

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosscreenmanager.h`
- **Purpose:** Declares `QOhosScreenManager` API and internal ownership model for platform screens and JS listener scope.
- **Important symbols/config:** `QOhosPlatformScreenHolder`, nested `JsScopeData::CreateInfo` callback bundle, maps keyed by `JsDisplayId`.
- **Dependencies:** `QObject`, `QPointer`, `qohoscommon`, `QNapi`, `QOhosDisplayInfo`, `QOhosPlatformScreen`.
- **Integration role:** Contract used by platform plugin to query screen by display id and keep display callbacks alive.
- **Risks:** Non-thread-safe container access assumptions (must remain on expected threads).
- **Study notes:** `platformScreenForDisplayIdOrFail()` is intended for invariant-enforced call sites.

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohossettings.cpp`
- **Purpose:** Reads OHOS settings via JS (`@ohos.settings`) and exposes Qt-facing helpers.
- **Important symbols/config:** property names `font_scale`, `window_pcmode_switch_status`; domain from `@ohos.settings.domainName.USER_PROPERTY`; typed parse via `tryParseStringAsFiniteDouble`.
- **Dependencies:** `QtOhos::evalInJsThreadWithConsumer`, default `QAbility` context, `QOhosDeviceInfo::is2in1`.
- **Integration role:** Supplies runtime UI behavior flags (font scale and PC mode).
- **Risks:** Silent fallback defaults on errors can mask platform issues; stringly-typed boolean check (`"true"/"false"` only).
- **Study notes:** 2-in-1 devices hard-force PC mode `true` before settings lookup.

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohossettings.h`
- **Purpose:** Minimal interface for OHOS settings access.
- **Important symbols/config:** `QOhosSettings::fontSizeScale()`, `isWindowPcModeEnabled()`.
- **Dependencies:** Qt global namespace only.
- **Integration role:** Thin cross-module API surface.
- **Risks:** None in header; behavior/risk is in cpp.
- **Study notes:** Intent is stable utility namespace, not QObject service.

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohossharekit.cpp`
- **Purpose:** Implements data sharing through OHOS ShareKit (`SharedData`, `ShareController`), including records, options, and dismiss callback handling.
- **Important symbols/config:** `tryMakeShareKitSharedDataRecordObject()`, `mimeTextUriList` special mapping to hyperlink UDMF meta, `ControllerOptions` mapping to OHOS enums, async callback wrapper `makeAsyncConsumer`.
- **Dependencies:** `@kit.ShareKit.systemShare`, `QOhosPlatformServices` URI mapping, UDMF MIME/type conversion, JS thread/Qt thread bridges.
- **Integration role:** Backend for Qt share actions that can emit panel-closed callback on Qt thread.
- **Risks:** Invalid records are skipped with warnings (partial share possible); requires `QUiAbilityPeer`, otherwise share disabled; thumbnail copy assumes raw byte integrity.
- **Study notes:** Returns `shared_ptr<void>` handle mainly to keep listener lifetime (dismiss event notifier).

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohossharekit.h`
- **Purpose:** Defines ShareKit data model and public `shareData()` API.
- **Important symbols/config:** `SharedRecord`, `ControllerOptions`, enums (`SelectionMode`, `SharePreviewMode`, `ShareAbilityType`), MIME constant `text/uri-list`.
- **Dependencies:** Qt core/gui types, `qohoscommon`, enum mapping specialization `QtOhos::OhosEnumMeta`.
- **Integration role:** Shared contract between callers and ShareKit implementation.
- **Risks:** Record fields are mostly optional; invalid combinations checked at runtime only.
- **Study notes:** Enum meta ties C++ enums to exact OHOS JS enum type names.

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohossinglethreadexecutor.cpp`
- **Purpose:** Provides a lightweight single-worker executor backed by `pthread`.
- **Important symbols/config:** `SingleThreadExecutor`, sentinel empty task for shutdown, optional `threadPreferredStackSize`.
- **Dependencies:** `pthread_*`, condition variable queue, OHOS fatal logger helpers.
- **Integration role:** Reusable serial async execution primitive in plugin internals.
- **Risks:** Tasks can outlive caller expectations unless handle retained; no bounded queue/backpressure; destructor blocks on join.
- **Study notes:** Thread lifecycle is hidden behind returned consumer closure capturing shared executor.

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohossinglethreadexecutor.h`
- **Purpose:** Declares executor config and factory returning task consumer.
- **Important symbols/config:** `SingleThreadExecutorConfig::threadPreferredStackSize`; `makeSingleThreadExecutor`.
- **Dependencies:** `QOhosConsumer`, `<functional>`.
- **Integration role:** Small API to serialize work off-thread.
- **Risks:** Caller must handle task exceptions/crashes inside task body.
- **Study notes:** Default config yields default pthread attrs except optional stack override.

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosstatusbarmenu.cpp`
- **Purpose:** Implements OHOS status bar menu model over `QPlatformMenu/QPlatformMenuItem`, including JS serialization and click event routing.
- **Important symbols/config:** `QOhosStatusBarMenuItem` with generated `menuCode`; separator grouping logic in `makeJsStatusBarGroupMenusFactory`; unsupported submenu constraints in sub-menu path.
- **Dependencies:** `@kit.StatusBarExtensionKit.statusBarManager` event `rightMenuClick`, `QPlatformTheme::removeMnemonics`, Qt thread-safe refs.
- **Integration role:** Supplies menu payloads consumed by system tray/status bar integration and maps JS menu click back to `activated()`.
- **Risks:** Many setters are no-ops (icon/enabled/check states ignored); separator semantics differ from desktop Qt; menu code is process-local monotonic counter.
- **Study notes:** Separator emits empty optional object, used as group boundary in JS array-of-arrays.

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosstatusbarmenu.h`
- **Purpose:** Abstract base for OHOS-specific menu capable of producing JS group-menu factory.
- **Important symbols/config:** pure virtual `makeJsStatusBarGroupMenusFactory()`, `makeQOhosStatusBarMenu()`.
- **Dependencies:** `QPlatformMenu`, `QNapi`/`JsState` types via plugin core.
- **Integration role:** Type-safe bridge used by tray icon code (`static_cast<QOhosStatusBarMenu*>`).
- **Risks:** Callers must ensure menu object is OHOS implementation before cast.
- **Study notes:** Keeps construction behind factory to hide concrete impl class.

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohossystemlocale.cpp`
- **Purpose:** Implements `QSystemLocale` queries using a stored locale id plus preferred language list.
- **Important symbols/config:** large `query()` switch mapping Qt query types; helper `currencyToString`.
- **Dependencies:** `QLocale`, `QVariant`, Qt locale/private API behavior.
- **Integration role:** Provides locale/date/number formatting backend for OHOS platform plugin.
- **Risks:** Returns empty `QVariant` for unsupported/unhandled query types; fallback locale construction relies on input locale id validity.
- **Study notes:** `UILanguages` bypasses `QLocale` and returns explicit `m_preferredLanguages`.

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohossystemlocale.h`
- **Purpose:** Declares locale adapter class.
- **Important symbols/config:** stores `m_systemLocaleId` and `m_preferredLanguages`.
- **Dependencies:** `QSystemLocale` private header.
- **Integration role:** Instantiated by platform integration when locale context changes.
- **Risks:** Private API dependency may shift across Qt versions.
- **Study notes:** `fallbackLocale()` is explicit override, not inherited default.

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohossystemtrayicon.cpp`
- **Purpose:** Implements OHOS system tray/status bar icon, menu updates, click activation, and notifications.
- **Important symbols/config:** fixed tray geometry `24x24`; quick operation height `300`; icon conversion to monochrome white/black pixelmaps; notification request builder with optional `autoDeletedTime`.
- **Dependencies:** `@kit.StatusBarExtensionKit.statusBarManager`, `@kit.NotificationKit.notificationManager.publish`, pixelmap conversion helpers, `QOhosStatusBarMenu`.
- **Integration role:** Qt `QPlatformSystemTrayIcon` backend for OHOS desktop-like behavior.
- **Risks:** Assumes menu is `QOhosStatusBarMenu` when present; icon scaling/density rounding may alter sharpness; tooltip unsupported.
- **Study notes:** Left click emits `Trigger`; update paths no-op until `init()` completes.

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohossystemtrayicon.h`
- **Purpose:** Factory declaration for OHOS tray icon implementation.
- **Important symbols/config:** `makeQOhosSystemTrayIcon()`.
- **Dependencies:** `QPlatformSystemTrayIcon`.
- **Integration role:** Entry point for platform integration to create tray backend.
- **Risks:** None in header.
- **Study notes:** Uses factory to hide concrete class in cpp.

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosudmf.cpp`
- **Purpose:** RAII wrappers over OHOS UDMF C API: record/data creation, type queries, entry add/get, provider-based lazy fetch setup.
- **Important symbols/config:** `QOhosUdmfRecord`, `QOhosUdmfData`, `m_invalidated` guard after abnormal API failures, provider creation with custom fetch/free callbacks.
- **Dependencies:** `database/udmf` APIs, `QArkUi` call wrappers, logger/fatal helpers.
- **Integration role:** Foundation layer used by conversions/clipboard/drag-share code.
- **Risks:** Invalidated-record model prevents further reliable operations; provider callbacks allocate heap functor and depend on correct platform cleanup callback execution.
- **Study notes:** `makeAsView` creates non-owning record wrapper (deleter no-op) for records owned by `QOhosUdmfData`.

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosudmf.h`
- **Purpose:** Declares UDMF RAII classes and typed template helpers for UDS-backed entries.
- **Important symbols/config:** `UdmfRecordMeta` specializations for plain/html/file/hyperlink/pixelmap; templated `addEntry/getEntry`; move-only semantics.
- **Dependencies:** OHOS UDMF/UDS headers, `QOhosUdsObject`.
- **Integration role:** Type-safe façade over C API for higher-level conversion modules.
- **Risks:** Template misuse with unsupported `T` fails at compile-time; runtime invalidation on get failures.
- **Study notes:** `getEntry()` mutates record state (`m_invalidated`) on failure, so it is not logically const behavior.

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosudmfconversions.cpp`
- **Purpose:** Bi-directional conversion between `QMimeData` and `QOhosUdmfData`, including lazy provider/fetch modes and MIME↔UTD mapping helpers.
- **Important symbols/config:** pseudo MIME marker `io.qt.ohos.appInfoData` for same-process detection; timeout `2s` for Qt-thread lazy processing; MIME constants for text/html/uri/image; `shareInAppOnly` maps to UDMF share options.
- **Dependencies:** `QOhosUdmf*`, `QOhosUdsObject`, OHOS UTD/UDMF meta APIs, pixelmap conversion, URI mapping, Qt thread/JS thread bridging.
- **Integration role:** Central interoperability layer for clipboard/drag/drop/share payload exchange across Qt and OHOS systems.
- **Risks:** Multiple TODO/FIXME around UTD list-order semantics (front element chosen); lazy provider can timeout and return null data; only first record used for many MIME types by design.
- **Study notes:** Adds per-process fingerprint record to detect self-originated converted data; can generate dummy MIME payload when OHOS delays drag data until drop.

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosudmfconversions.h`
- **Purpose:** Declares conversion factory APIs and type-mapping helpers.
- **Important symbols/config:** eager/lazy UDMF data factories, eager/lazy QMimeData factories, dummy factory, process-origin check, mapping functions.
- **Dependencies:** `QMimeData`, `QOhosUdmfData`, optional helpers.
- **Integration role:** Public interface for other OHOS plugin components handling data exchange.
- **Risks:** Consumers must choose lazy vs eager path carefully for thread/lifetime constraints.
- **Study notes:** Function signatures intentionally use factories/suppliers to defer heavy conversion.

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosudsobject.cpp`
- **Purpose:** Implements special-case `QOhosUdsObject` behavior for pixelmap and file URI UDS types.
- **Important symbols/config:** file URI constructor also sets file type to `UDMF_META_GENERAL_FILE`; pixelmap getter fills empty native pixelmap handle.
- **Dependencies:** UDS C API via `QArkUi`, pixelmap conversion helpers.
- **Integration role:** Completes template specializations needed by UDMF record conversions.
- **Risks:** Pixelmap getter uses non-fail path (`callArkUi`) and trusts API output.
- **Study notes:** Plain template behavior in header is overridden where content ownership semantics differ.

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosudsobject.h`
- **Purpose:** Generic typed wrapper for OHOS UDS objects with meta traits per UDS type.
- **Important symbols/config:** `QOhosUdsMeta` specializations define `udmfMetaId` and content type; `details::UdsMeta` maps create/destroy/get/set functions.
- **Dependencies:** OHOS UDS/meta/pixelmap headers, `QArkUi`.
- **Integration role:** Building block used by UDMF wrappers and conversion code.
- **Risks:** For non-specialized types, missing `UdsMeta` members produce compile-time errors; pointer/string content lifetime must align with API expectations.
- **Study notes:** `getContent()` for string-like types gracefully returns empty fallback on null API return.

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosutils.cpp`
- **Purpose:** Implements generic utility helpers (parsing, formatted string construction, bool formatting, window→ability mapping).
- **Important symbols/config:** `tryParseStringAsFiniteDouble`, `printfToString` (two-pass `vsnprintf`), `tryMapOptMainWindowToAbilityPeer`.
- **Dependencies:** C stdlib parsing/formatting, OHOS logging/abort, JS state ability lookup.
- **Integration role:** Shared utility layer reused across settings/share/window code.
- **Risks:** `printfToString` aborts on formatting failure; ability lookup may return null with warning if window peer vanished.
- **Study notes:** Numeric parsers intentionally reject partial parses and non-finite values.

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosutils.h`
- **Purpose:** Utility template hub for typed IDs, tuple iteration, async consumer helpers, parse helpers, and property-agnostic algorithms.
- **Important symbols/config:** `TypedId`, `removeMatchingWithLookahead`, `tupleForEach`, `makeCompressingAsyncConsumer`, `makeCallOnceConsumerWrapper`, unsigned parse template.
- **Dependencies:** `qohoscommon` functional aliases, STL type traits/limits, logging.
- **Integration role:** Common low-level abstractions used across plugin.
- **Risks:** `makeCompressingAsyncConsumer` drops intermediate values by design (keeps latest); algorithms assume caller-defined thread safety beyond internal mutex.
- **Study notes:** `Conjuction` appears to be compile-time conjunction utility (spelling as in source).

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohoswatchdog.cpp`
- **Purpose:** Integrates Qt main-thread liveness checks with OHOS HiCollie stuck detection and big-data event logging.
- **Important symbols/config:** check interval `3s` (or `45s` with ASAN), `resetRatio=2`, freeze events `enterFreezeState` / `recoveredFromFreezeState`.
- **Dependencies:** `hicollie` APIs (`OH_HiCollie_Init_StuckDetection`, `OH_HiCollie_Report`), Qt event loop, big-data logging builder.
- **Integration role:** Runtime reliability/observability component that detects UI thread freezes and reports telemetry.
- **Risks:** Timing heuristics can suppress or misclassify reports under scheduling jitter; global singleton pointer guarded by mutex can mask lifecycle coupling.
- **Study notes:** Uses high-priority posted custom event to verify main-thread responsiveness each cycle.

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohoswatchdog.h`
- **Purpose:** Declares watchdog factory.
- **Important symbols/config:** `QtOhosWatchdog::makeWatchdog()` returns lifetime handle.
- **Dependencies:** `<memory>`.
- **Integration role:** Allows platform startup code to enable/disable watchdog via handle ownership.
- **Risks:** Caller must keep returned handle alive to keep watchdog active.
- **Study notes:** `nullptr` return means HiCollie init failed and watchdog is disabled.

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohoswindowmanager.cpp`
- **Purpose:** Wraps OHOS `DocumentViewPicker` for open/save/authorization dialogs, converting between Qt file URLs and OHOS URIs.
- **Important symbols/config:** helper `startOhosFilePicker`; `ohosMaxValueForMaxSelectNumber=500`; uses `selectedIndex` from picker for save choice.
- **Dependencies:** `@ohos.file.picker.DocumentViewPicker`, window/ability registries (`QWindowProxyRegistry`, `QOhosJsWindowRegistry`), `QOhosPlatformServices`.
- **Integration role:** File dialog backend for OHOS platform windows with context-aware ability/window binding.
- **Risks:** Errors collapse to empty optional/bool false; picker context fallback to default ability may target unexpected UI context.
- **Study notes:** Results always marshaled back to Qt thread before invoking client callback.

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohoswindowmanager.h`
- **Purpose:** Declares file-picker operations and related enums/result structs.
- **Important symbols/config:** `DocumentSelectMode`, `ResultMultiplicity`, `OpenResult`, `SaveResult`; enum meta for JS mapping.
- **Dependencies:** Qt string/container types, `qohoscommon`, internal window id type.
- **Integration role:** Public API used by platform dialog plumbing.
- **Risks:** Save result index semantics rely on OHOS picker behavior.
- **Study notes:** Separate authorization helper uses file-picker auth mode rather than dedicated permission API.

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohoswindowproperty.h`
- **Purpose:** Template framework for strongly-typed dynamic QObject properties plus write-notification subscriptions.
- **Important symbols/config:** `QOhosPropertyDescriptor<T>` (unique key), `set/tryGetQOhosPropertyOnQObject`, `QOhosPropertiesStore`, `QOhosPropertiesProvider`, generated property names `_q_platform_ohos_<metatype>_<descriptorptr>`.
- **Dependencies:** `QVariant`, `QObject`, `QPointer`, `QWindow`, `QtOhos::printfToString`.
- **Integration role:** Shared mechanism for attaching OHOS-specific metadata and observing property writes without hardcoded property names.
- **Risks:** Property key uniqueness depends on descriptor address stability; callbacks stored as weak refs can vanish silently; type mismatch logged at runtime only.
- **Study notes:** Special QVariant mapping for `QWindow*` handles null/`QObject*` conversion explicitly.

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosxcomponentkeyevent.cpp`
- **Purpose:** Converts OHOS NativeXComponent key events into normalized Qt key events.
- **Important symbols/config:** large static maps for keycode translation, shift-modified symbols map, numpad-special map, `isKeyFromNumPad()`, `convertKeyCode()` precedence rules (shift, numlock, default map).
- **Dependencies:** `OH_NativeXComponent_*` enums, `QOhosKeyEvent` abstraction, `QtKeyEventHelpers`.
- **Integration role:** Input layer bridge for embedded/native XComponent paths.
- **Risks:** Unmapped codes become `Qt::Key_unknown`; mapping tables are US-layout-centric for shifted punctuation; maintenance burden with evolving OHOS key enums.
- **Study notes:** `equals()` enforces exact type+payload equality, useful for dedup/filter logic upstream.

## `sources/desktop/qtbase/src/plugins/platforms/ohos/qohosxcomponentkeyevent.h`
- **Purpose:** Declares factory for XComponent key-event wrapper.
- **Important symbols/config:** `makeQOhosXComponentKeyEvent(...)`.
- **Dependencies:** OHOS XComponent key types, key conversion helper headers.
- **Integration role:** External creation point used by native input event handlers.
- **Risks:** None in header; correctness depends on cpp mapping completeness.
- **Study notes:** Returns shared polymorphic `QOhosKeyEvent` for uniform downstream processing.

