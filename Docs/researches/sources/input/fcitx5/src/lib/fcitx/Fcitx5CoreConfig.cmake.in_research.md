# Research: sources/input/fcitx5/src/lib/fcitx/Fcitx5CoreConfig.cmake.in

Source group: `group-022567-cc03e96bcdd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/fcitx5/src/lib/fcitx/CMakeLists.txt`
- **Purpose:** Builds and installs `Fcitx5Core` shared library and its development/export metadata.
- **Important symbols/config:** `FCITX_CORE_SOURCES`, `FCITX_CORE_HEADERS`, `ecm_setup_version(... SOVERSION 7)`, `generate_export_header`, `ENABLE_KEYBOARD`, `ENABLE_LIBUUID`.
- **Dependencies:** Public link to `Fcitx5::Config`, `Fcitx5::Utils`; private `LibIntl`, optional `XKBCommon`, `LibUUID`.
- **Integration role:** Produces CMake package (`Fcitx5CoreConfig*.cmake`), pkg-config file, exported target alias `Fcitx5::Core`.
- **Risks:** ABI changes must track `SOVERSION`; optional feature toggles can change runtime behavior/build portability.
- **Study notes:** This is the ABI/distribution contract for all core symbols in this folder.

### FILE: `sources/input/fcitx5/src/lib/fcitx/Fcitx5Core.pc.in`
- **Purpose:** pkg-config template for downstream non-CMake consumers.
- **Important symbols/config:** `Requires: Fcitx5Config Fcitx5Utils`, include/lib dirs, `-lFcitx5Core`.
- **Dependencies:** Mirrors CMake public deps.
- **Integration role:** Enables `pkg-config --cflags --libs Fcitx5Core`.
- **Risks:** Mismatch with CMake target deps can break mixed build systems.
- **Study notes:** Check consistency with `target_link_libraries(... PUBLIC ...)`.

### FILE: `sources/input/fcitx5/src/lib/fcitx/Fcitx5CoreConfig.cmake.in`
- **Purpose:** CMake package config for `find_package(Fcitx5Core)`.
- **Important symbols/config:** `find_dependency(Fcitx5Config @FCITX_VERSION@)`, `find_dependency(Fcitx5Utils @FCITX_VERSION@)`.
- **Dependencies:** Pulls exact-version core dependencies.
- **Integration role:** Imports `Fcitx5CoreTargets.cmake`.
- **Risks:** Strict version dependency can block partial upgrades.
- **Study notes:** Confirms public API dependency surface is `Config` + `Utils`.

### FILE: `sources/input/fcitx5/src/lib/fcitx/action.cpp`
- **Purpose:** Implements UI action abstraction and simple concrete action.
- **Important symbols/config:** `ActionPrivate`, signal `Update`, `setMenu` parent/child linkage, `SimpleAction::Activated`.
- **Dependencies:** `Element` hierarchy, `Menu`, `UserInterfaceManager`, `KeyList`.
- **Integration role:** Actions are registered globally and rendered/triggered by UI backends.
- **Risks:** `menu()` assumes first child is `Menu`; action ID lifecycle depends on manager.
- **Study notes:** `hotkey` is display-only metadata, not input dispatch logic.

### FILE: `sources/input/fcitx5/src/lib/fcitx/action.h`
- **Purpose:** Public action API for status/menu commands.
- **Important symbols/config:** `Action` abstract methods (`shortText`, `icon`, optional `isChecked`, `activate`), `registerAction`, `setCheckable`, `setSeparator`; `SimpleAction`.
- **Dependencies:** `connectableobject` signals, `Element`, `InputContext`.
- **Integration role:** Shared contract between addons and UI manager.
- **Risks:** Name uniqueness is convention-driven; misused names can create cross-addon collisions.
- **Study notes:** Good example of fcitx d-pointer + signal macros style.

### FILE: `sources/input/fcitx5/src/lib/fcitx/addonfactory.cpp`
- **Purpose:** Out-of-line virtual destructor definition.
- **Important symbols/config:** `AddonFactory::~AddonFactory()`.
- **Dependencies:** Header-defined abstract interface.
- **Integration role:** Ensures stable vtable emission in core library.
- **Risks:** None significant.
- **Study notes:** Minimal ABI anchor file.

### FILE: `sources/input/fcitx5/src/lib/fcitx/addonfactory.h`
- **Purpose:** Abstract factory for creating addon instances.
- **Important symbols/config:** `virtual AddonInstance *create(AddonManager*) = 0`.
- **Dependencies:** `AddonInstance`, `AddonManager`.
- **Integration role:** Loader boundary between module loading and runtime instantiation.
- **Risks:** Raw pointer ownership discipline required by caller.
- **Study notes:** Exported to addons via factory macros in `addoninstance.h`.

### FILE: `sources/input/fcitx5/src/lib/fcitx/addoninfo.cpp`
- **Purpose:** Parses/holds addon metadata from config.
- **Important symbols/config:** `FCITX_CONFIGURATION(AddonConfigBase...)`, dependency parsing with optional semver (`name:version`), `overrideEnabled`.
- **Dependencies:** `fcitx-config` options/rawconfig, `SemanticVersion`, `I18NString`.
- **Integration role:** Feeds loader/manager with type/library/dependency and enablement state.
- **Risks:** Invalid dependency version entries are silently dropped; validity check only enforces non-empty key fields.
- **Study notes:** `dependenciesWithVersion` is central for dependency resolution logic later in `AddonManager`.

### FILE: `sources/input/fcitx5/src/lib/fcitx/addoninfo.h`
- **Purpose:** Public metadata object for addons.
- **Important symbols/config:** enums `AddonCategory`, `UIType`, `OverrideEnabled`; getters for deps/version/enabled/configurable.
- **Dependencies:** config enum macros, semver, i18n strings.
- **Integration role:** Used across manager/loader/addon code for decisions and introspection.
- **Risks:** Typo in enum value `PhyscialKeyboard` is ABI/API-visible.
- **Study notes:** Encapsulates both default config and runtime override.

### FILE: `sources/input/fcitx5/src/lib/fcitx/addoninstance.cpp`
- **Purpose:** Implements runtime addon base behavior.
- **Important symbols/config:** callback registry map, `findCall` throws on missing exported function, restart capability flag.
- **Dependencies:** private struct in `addoninstance_p.h`, `AddonInfo`.
- **Integration role:** Dynamic function-call bridge between addons.
- **Risks:** `findCall` uses exception for control flow; missing function becomes runtime error.
- **Study notes:** `addonInfo_` is injected by manager after successful load.

### FILE: `sources/input/fcitx5/src/lib/fcitx/addoninstance.h`
- **Purpose:** Main addon base class + exported-function macro system.
- **Important symbols/config:** `call<MetaType>()`, `FCITX_ADDON_DECLARE_FUNCTION`, `FCITX_ADDON_EXPORT_FUNCTION`, factory/export/import macros.
- **Dependencies:** template metaprogramming in `addoninstance_details.h`, configuration API.
- **Integration role:** Standardizes addon cross-calls and shared-library entrypoints.
- **Risks:** Macro misuse can create ODR/signature mismatches; function names are string-based at runtime.
- **Study notes:** `FCITX_ADDON_DEPENDENCY_LOADER` caches dependency addon lookup lazily.

### FILE: `sources/input/fcitx5/src/lib/fcitx/addoninstance_details.h`
- **Purpose:** Type-erased adaptor layer for addon exported functions.
- **Important symbols/config:** `AddonFunctionAdaptorErasure`, `AddonFunctionAdaptor<member fn>`, `AddonFunctionSignatureType`.
- **Dependencies:** std function/type traits.
- **Integration role:** Connects compile-time signature declarations to runtime callback invocation.
- **Risks:** Incorrect cast path in caller is UB if signature declarations are inconsistent.
- **Study notes:** Registration happens in adaptor constructor.

### FILE: `sources/input/fcitx5/src/lib/fcitx/addoninstance_p.h`
- **Purpose:** Private storage for `AddonInstance`.
- **Important symbols/config:** `callbackMap_`, `addonInfo_`, `canRestart_`.
- **Dependencies:** unordered_map, public addon headers.
- **Integration role:** Keeps ABI-stable private members.
- **Risks:** `canRestart_` default `true` here vs docs indicating context-dependent default; behavior depends on manager/init path.
- **Study notes:** No ownership of callback objects (registered by addon fields).

### FILE: `sources/input/fcitx5/src/lib/fcitx/addonloader.cpp`
- **Purpose:** Implements static/shared addon loading.
- **Important symbols/config:** semicolon-separated `Library` field parsing; optional `export:` prefix sets `ExportExternalSymbolsHint`.
- **Dependencies:** `Library`, `StandardPaths`, `SharedLibraryFactory`, logging.
- **Integration role:** Runtime bridge from `AddonInfo` to instantiated `AddonInstance`.
- **Risks:** Partial multi-lib failures abort load; errors logged but not escalated except null return.
- **Study notes:** Shared loader caches factories per addon unique name.

### FILE: `sources/input/fcitx5/src/lib/fcitx/addonloader.h`
- **Purpose:** Loader interface + static registry type alias.
- **Important symbols/config:** `AddonLoader::type()`, `load(...)`.
- **Dependencies:** `AddonInfo`, `AddonInstance`.
- **Integration role:** Enables pluggable loading strategies.
- **Risks:** Type-string matching is fragile if inconsistent.
- **Study notes:** Used by `AddonManager::registerLoader`.

### FILE: `sources/input/fcitx5/src/lib/fcitx/addonloader_p.h`
- **Purpose:** Internal shared/static loader implementations.
- **Important symbols/config:** factory symbol names `fcitx_addon_factory_instance[_<Addon>]`, cache object `SharedLibraryFactory`.
- **Dependencies:** low-level dynamic symbol resolution.
- **Integration role:** Encapsulates ABI entrypoint lookup and library lifetime retention.
- **Risks:** Anonymous-namespace constant in header gives internal linkage per TU (fine here but unusual); corrupted symbol naming fails load.
- **Study notes:** Only last library resolves symbols in multi-lib chain.

### FILE: `sources/input/fcitx5/src/lib/fcitx/addonmanager.cpp`
- **Purpose:** Discovers addons, resolves dependencies, controls load/unload lifecycle.
- **Important symbols/config:** `DependencyCheckStatus`, on-demand request set `requested_`, non-reentrant guard `inLoadAddons_`, reverse unload/save order.
- **Dependencies:** `StandardPaths`, INI parser, `AddonInfo`, loaders, `Instance`.
- **Integration role:** Core orchestrator for all addon modules.
- **Risks:** Cycles/dead dependencies end in failed or pending state; constructor-time `addon(..., true)` triggers runtime error by design.
- **Study notes:** Supports versioned dependency on `"core"` via `FCITX_VERSION_STRING`.

### FILE: `sources/input/fcitx5/src/lib/fcitx/addonmanager.h`
- **Purpose:** Public addon manager API.
- **Important symbols/config:** loader registration, `load(enabled,disabled)`, `addon(name, load)`, `checkUpdate`, addon options map.
- **Dependencies:** semantic version, addon classes.
- **Integration role:** Main control point used by `Instance` and addons.
- **Risks:** `load` expected one-shot semantically; repeated calls may retain old state unless unloaded first.
- **Study notes:** `lookupAddon` gives const-context access without forced load.

### FILE: `sources/input/fcitx5/src/lib/fcitx/candidateaction.cpp`
- **Purpose:** Value-type implementation for candidate-level actions.
- **Important symbols/config:** properties `id/text/icon/separator/checkable/checked` via macros; copy/move enabled.
- **Dependencies:** macro-based d-pointer utilities.
- **Integration role:** Used by actionable/tabbed candidate list APIs.
- **Risks:** Pure data object, no validation on property combinations.
- **Study notes:** Newer API surface (`2024`) aimed at richer candidate interactions.

### FILE: `sources/input/fcitx5/src/lib/fcitx/candidateaction.h`
- **Purpose:** Public `CandidateAction` data contract.
- **Important symbols/config:** declared mutable properties and copy/move semantics.
- **Dependencies:** fcitx macro/property system.
- **Integration role:** Returned by `ActionableCandidateList` and `TabbedCandidateList`.
- **Risks:** ID meaning depends on producer contract.
- **Study notes:** Lightweight object designed for transport to UI layer.

### FILE: `sources/input/fcitx5/src/lib/fcitx/candidatelist.cpp`
- **Purpose:** Core candidate-list implementations (`DisplayOnlyCandidateList`, `CommonCandidateList`) and helper adapters.
- **Important symbols/config:** pagination, cursor movement modes, filtering (`setFilter` disables modifiable interface), label generation from keys, placeholder skipping.
- **Dependencies:** `Text`, `Key`, ranges/views, `CandidateWord`, optional actionable/tabbed implementations.
- **Integration role:** Primary candidate data model consumed by UI and input methods.
- **Risks:** `setContent` appends without clear (possible accumulation surprise); several methods throw `invalid_argument` on bad indices/pages.
- **Study notes:** Adapter classes expose optional interfaces without multiple inheritance on main type.

### FILE: `sources/input/fcitx5/src/lib/fcitx/candidatelist.h`
- **Purpose:** Public candidate model and capability interfaces.
- **Important symbols/config:** `CandidateList` + mixin interfaces (`Pageable`, `Bulk`, `Modifiable`, `Cursor*`, `Actionable`, `Tabbed`), `CommonCandidateList` behavior controls.
- **Dependencies:** `Text`, `Key`, `CandidateAction`.
- **Integration role:** Shared contract between engines/modules and UI.
- **Risks:** Caller must probe `toXxx()` before using optional interfaces.
- **Study notes:** `DisplayOnlyCandidateWord` provides no-op `select`, useful for informational lists.

### FILE: `sources/input/fcitx5/src/lib/fcitx/event.cpp`
- **Purpose:** Implements key parts of event behavior (`Event` dtor, key normalization, virtual keyboard conversions).
- **Important symbols/config:** `KeyEventBase` constructor normalization; `VirtualKeyboardEvent::toKeyEvent()` adds `KeyState::Virtual`.
- **Dependencies:** key/types from `event.h`.
- **Integration role:** Converts frontend virtual input into normal key pipeline when possible.
- **Risks:** `toKeyEvent` returns null on invalid key; callers need fallback.
- **Study notes:** Property accessors are macro-generated, consistent with broader core style.

### FILE: `sources/input/fcitx5/src/lib/fcitx/event.h`
- **Purpose:** Central event type system for fcitx core.
- **Important symbols/config:** `EventType` bitmask scheme; many concrete event classes; filtering/accept semantics.
- **Dependencies:** `InputContext`, `Key`, capability flags, UI component enums.
- **Integration role:** Shared language for frontend/core/inputmethod/UI communication.
- **Risks:** Event ordering and filtered-vs-accepted semantics are subtle; misused filter can suppress downstream handlers.
- **Study notes:** `InputContextEvent` vs `Instance` events separation is explicit in enum flags.

### FILE: `sources/input/fcitx5/src/lib/fcitx/focusgroup.cpp`
- **Purpose:** Manages a display-scoped set of input contexts and current focus.
- **Important symbols/config:** automatic manager registration/unregistration; focus change posts `FocusGroupFocusChangedEvent`.
- **Dependencies:** `InputContextManager`, `Instance`, `InputContext`.
- **Integration role:** Enables multi-context focus tracking per display/session.
- **Risks:** Uses asserts for membership invariants; invalid frontend behavior can crash in debug builds.
- **Study notes:** Destructor detaches all member contexts safely before unregistering group.

### FILE: `sources/input/fcitx5/src/lib/fcitx/focusgroup.h`
- **Purpose:** Public FocusGroup API.
- **Important symbols/config:** `setFocusedInputContext`, `foreach`, `display`, `size`.
- **Dependencies:** input context types.
- **Integration role:** Used by frontends to cluster contexts (typically per display connection).
- **Risks:** Caller must ensure input context belongs to group before focusing.
- **Study notes:** Protected mutators used by `InputContext`.

### FILE: `sources/input/fcitx5/src/lib/fcitx/focusgroup_p.h`
- **Purpose:** Private FocusGroup state.
- **Important symbols/config:** `display_`, manager ref, focused IC pointer, `unordered_set` of ICs, intrusive list node.
- **Dependencies:** intrusive list infrastructure.
- **Integration role:** Enables manager-level group enumeration/lifecycle.
- **Risks:** Raw pointers assume coordinated lifetime with manager/context ownership.
- **Study notes:** Thin storage object; logic is in public cpp.

### FILE: `sources/input/fcitx5/src/lib/fcitx/globalconfig.cpp`
- **Purpose:** Defines and implements global config schema + accessors.
- **Important symbols/config:** `HotkeyConfig`, `BehaviorConfig`, `GlobalConfig` via `FCITX_CONFIGURATION`; defaults for triggers, paging, preedit, addon overrides, autosave, timeout.
- **Dependencies:** `fcitx-config`, i18n annotations, platform helpers (`isApple`, `isAndroid`), monotonic clock helper.
- **Integration role:** Central policy/config source consumed by manager/input pipeline/UI.
- **Risks:** Behavior is heavily default-driven; platform-conditional defaults can surprise cross-platform users.
- **Study notes:** `checkModifierOnlyKeyTimeout` encapsulates timing policy for modifier-only shortcuts.

### FILE: `sources/input/fcitx5/src/lib/fcitx/globalconfig.h`
- **Purpose:** Public wrapper around global configuration.
- **Important symbols/config:** rich getter set for hotkeys/behavior/security-ish options, load/save/safeSave, raw `Configuration` access.
- **Dependencies:** `RawConfig`, `KeyList`, property policy enum.
- **Integration role:** Stable API consumed across addons/core.
- **Risks:** Exposing mutable `Configuration&` allows bypassing typed helpers.
- **Study notes:** Includes addon force-enable/disable vectors used by addon manager loading stage.

### FILE: `sources/input/fcitx5/src/lib/fcitx/icontheme.cpp`
- **Purpose:** Freedesktop icon theme resolution with inheritance, scaling, and cache support.
- **Important symbols/config:** `IconThemeDirectory` parsing and size matching; `IconThemeCache` mmap parser for `icon-theme.cache`; fallback logic (theme inheritance, dash truncation, generic icons path); desktop-specific default theme detection.
- **Dependencies:** filesystem, INI parsing, environment/standard paths, optional `mmap`.
- **Integration role:** Supplies icon file paths for UI/action/input method visuals.
- **Risks:** Complex cache parsing includes many validity checks but malformed caches may still reduce reliability; filesystem scans can be costly without cache.
- **Study notes:** `iconName()` rewrites fcitx icon IDs for Flatpak packaging namespace.

### FILE: `sources/input/fcitx5/src/lib/fcitx/icontheme.h`
- **Purpose:** Public API for icon theme data and lookup.
- **Important symbols/config:** `IconThemeDirectoryType`, `findIconPath`, deprecated string-returning `findIcon`, `defaultIconThemeName`, `iconName`.
- **Dependencies:** `RawConfig`, `StandardPath(s)`, `I18NString`.
- **Integration role:** Consumer-facing wrapper for UI/icon resolution.
- **Risks:** Deprecated non-const/const `findIcon` kept for ABI; callers should migrate to `findIconPath`.
- **Study notes:** Supports both legacy `StandardPath` and newer `StandardPaths`.

### FILE: `sources/input/fcitx5/src/lib/fcitx/inputcontext.cpp`
- **Purpose:** Implements client session object: focus, capabilities, events, UI updates, surrounding text, commit/forward paths.
- **Important symbols/config:** preedit disable regex (`FCITX_NO_PREEDIT_APPS`), capability recalculation, focus-group interaction, blocked event queue with strict-order helper, commit sanitization (`utf8::replaceInvalid`).
- **Dependencies:** manager, instance, events, panel/status objects, surrounding text, UI manager.
- **Integration role:** Core runtime object linking frontend clients to IM engine/UI/event system.
- **Risks:** `setBlockEventToClient` enforces strict toggling and throws on invalid usage; event behavior differs when no `Instance` is attached.
- **Study notes:** `commitStringWithCursor` validates UTF-8 length-based cursor bounds.

### FILE: `sources/input/fcitx5/src/lib/fcitx/inputcontext.h`
- **Purpose:** Public abstract input-context contract for frontend implementations.
- **Important symbols/config:** lifecycle (`created`/`destroy`), focus/capability APIs, event entrypoints, client-output virtuals (`commitStringImpl`, `forwardKeyImpl`, etc.), `InputContextV2`, RAII blocker.
- **Dependencies:** event types, capability flags, rect/surrounding text/property abstractions.
- **Integration role:** Main extension point frontends must implement.
- **Risks:** Frontends must call `created()`/`destroy()` at correct times or manager invariants break.
- **Study notes:** `frontendName()` is a small convenience over raw `const char *frontend()`.

### FILE: `sources/input/fcitx5/src/lib/fcitx/inputcontext_p.h`
- **Purpose:** Private backend for event posting/delivery and per-context state.
- **Important symbols/config:** `pushEvent` buffering, `deliverEvent` switch for commit/forward/preedit/commit-with-cursor, property slot storage.
- **Dependencies:** `Instance::postEvent`, many event classes.
- **Integration role:** Bridges abstract context API and concrete event transport.
- **Risks:** `deliverEvent` switch has intentional fallthrough risk surface around commit-with-cursor case (logic currently harmless but easy to regress).
- **Study notes:** Commit coalescing buffer is used when draining blocked events.

### FILE: `sources/input/fcitx5/src/lib/fcitx/inputcontextmanager.cpp`
- **Purpose:** Tracks all input contexts/focus groups/properties and propagation behavior.
- **Important symbols/config:** intrusive lists, UUID map, per-program map, dummy input context for `PropertyPropagatePolicy::All`, property slot registration and migration.
- **Dependencies:** `InputContext`, `FocusGroup`, property private structs, `Instance`.
- **Integration role:** Central registry and state propagation hub.
- **Risks:** finalize/destruction order is delicate; property slot compaction must stay in sync with context property vectors.
- **Study notes:** `mostRecentInputContext()` falls back to dummy context in global-propagation mode.

### FILE: `sources/input/fcitx5/src/lib/fcitx/inputcontextmanager.h`
- **Purpose:** Public manager API for input contexts and property propagation.
- **Important symbols/config:** `PropertyPropagatePolicy`, `findByUUID`, iterators (`foreach*`), focus queries, preedit default toggles.
- **Dependencies:** `InputContext`, `FocusGroup`.
- **Integration role:** Exposed control surface used by `Instance` and addons.
- **Risks:** Many mutating methods are private/friend-only; external misuse is limited, but extension authors depend on registration order.
- **Study notes:** Designed for both runtime querying and setup-time property registration.

### FILE: `sources/input/fcitx5/src/lib/fcitx/inputcontextproperty.cpp`
- **Purpose:** Factory lifecycle glue for input-context properties.
- **Important symbols/config:** factory auto-unregister in destructor, `registered()` query.
- **Dependencies:** manager + private factory data.
- **Integration role:** Prevents stale registrations during addon teardown.
- **Risks:** Destruction order with manager must be respected (documented in header).
- **Study notes:** Small but critical for avoiding dangling manager pointers.

### FILE: `sources/input/fcitx5/src/lib/fcitx/inputcontextproperty.h`
- **Purpose:** Base property and factory abstractions for per-context state.
- **Important symbols/config:** `InputContextProperty::copyTo/needCopy`, generic factories (`Simple...`, `Lambda...`, `FactoryFor` alias).
- **Dependencies:** trackable object infrastructure.
- **Integration role:** Enables addon-defined per-context state with optional propagation.
- **Risks:** Incorrect `copyTo` implementations can leak or cross-contaminate state.
- **Study notes:** Factory-based typed access (`propertyFor`) is faster than string lookup.

### FILE: `sources/input/fcitx5/src/lib/fcitx/inputcontextproperty_p.h`
- **Purpose:** Private storage for property factory registration metadata.
- **Important symbols/config:** back-pointer to manager, slot index, property name.
- **Dependencies:** manager declaration + macros.
- **Integration role:** Internal bookkeeping for slot-based property arrays.
- **Risks:** Slot integrity is crucial during unregister/compaction.
- **Study notes:** Keeps public factory ABI clean.

### FILE: `sources/input/fcitx5/src/lib/fcitx/inputmethodconfig_p.h`
- **Purpose:** Internal config schema for input method groups and entries.
- **Important symbols/config:** `InputMethodGroupConfig`, `InputMethodConfig`, `InputMethodInfo`, helper `toInputMethodEntry`.
- **Dependencies:** `fcitx-config` and `InputMethodEntry`.
- **Integration role:** Parses config files into runtime input-method descriptors.
- **Risks:** Data validation is minimal in conversion helper.
- **Study notes:** `nativeName` is conditionally set only when language-specific translation differs from default.

### FILE: `sources/input/fcitx5/src/lib/fcitx/inputmethodengine.cpp`
- **Purpose:** Version-bridging default behavior for input method engine API evolution (V2/V3/V4).
- **Important symbols/config:** dynamic_cast-based dispatch for submode icon/label, invoke action, virtual keyboard handling.
- **Dependencies:** `InputContext`, `InputPanel`, event types.
- **Integration role:** Preserves compatibility while adding newer extension points.
- **Risks:** default V4 virtual keyboard implementation throws `logic_error` if not overridden.
- **Study notes:** Default invoke-action commits preedit then resets/filter event.

### FILE: `sources/input/fcitx5/src/lib/fcitx/inputmethodengine.h`
- **Purpose:** Public base class for IM engines.
- **Important symbols/config:** mandatory `keyEvent`, optional lifecycle methods (`activate/deactivate/reset/filterKey`), config getters/setters, submode APIs, virtual keyboard support classes V2/V3/V4.
- **Dependencies:** `AddonInstance`, events, `InputMethodEntry`.
- **Integration role:** Primary addon API for input method implementations.
- **Risks:** Engines that ignore newer hooks rely on fallback behavior that may not fit advanced UI/frontends.
- **Study notes:** `deactivate` default calls `reset`, which is a behavioral contract many engines implicitly depend on.

### FILE: `sources/input/fcitx5/src/lib/fcitx/inputmethodentry.cpp`
- **Purpose:** Implements input method metadata value object.
- **Important symbols/config:** chainable setters (`setIcon`, `setLabel`, etc.), `userData` ownership, `isKeyboard()` heuristic (`uniqueName` prefix + addon name).
- **Dependencies:** private d-pointer class.
- **Integration role:** Runtime identity/label/icon/configurability carrier for IM lists and switching.
- **Risks:** `isKeyboard()` is convention-based and may misclassify nonstandard naming.
- **Study notes:** Move-enabled, non-copy details hidden behind d-pointer for ABI stability.

