# Research: sources/gaming/wine/dlls/windows.gaming.input/condition_effect.c

Source group: `group-019661-c74fbffd6dd8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/windows.gaming.input/Makefile.in`
- **Purpose:** Build definition for `windows.gaming.input.dll` in Wine.
- **Important symbols/config:** `MODULE`, `IMPORTS` (`combase`, `uuid`, `user32`, `dinput8`, `setupapi`, `hid`), and `SOURCES` list defining compilation units.
- **Dependencies:** COM/WinRT base (`combase`), input stack (`dinput8`, HID, SetupAPI), user32 for window/message handling.
- **Integration role:** Declares full module composition; ties controller classes, provider bridge, async support, and force-feedback effect implementations into one DLL.
- **Risks:** Source list must stay in sync with runtime class exports and referenced globals (`*_factory` symbols); missing file entries break build/runtime activation.
- **Study notes:** Use as module map first, then trace runtime entrypoints in `main.c`.

### `sources/gaming/wine/dlls/windows.gaming.input/async.c`
- **Purpose:** Internal WinRT async machinery used by this DLL (`IAsyncInfoImpl`) plus concrete wrappers for `IAsyncOperation<boolean>` and `IAsyncOperation<ForceFeedbackLoadEffectResult>`.
- **Important symbols/config:** `struct async_info`, `IAsyncInfoImpl` vtbl, `HANDLER_NOT_SET`, `async_info_complete`, `async_operation_boolean_create`, `async_operation_effect_result_create`.
- **Dependencies:** `async_private.idl` contract, COM/WinRT interfaces, threadpool work APIs, `PROPVARIANT`.
- **Integration role:** Provides reusable async execution pattern for force-feedback motor async methods in `force_feedback.c`.
- **Risks:** Several WinRT metadata methods are stubbed (`GetIids`, `GetTrustLevel`); status constants include custom `Closed` define; callback error mapping depends on callback returning `STATUS_PENDING` for deferred execution.
- **Study notes:** Focus on state machine transitions (`Started`/`Completed`/`Error`/`Canceled`/`Closed`) and handler invocation timing (immediate invoke if already completed).

### `sources/gaming/wine/dlls/windows.gaming.input/async_private.idl`
- **Purpose:** Internal IDL for a pruned async abstraction (`Wine.Internal.IAsyncInfoImpl`) and callback delegate type.
- **Important symbols/config:** `AsyncOperationCompletedHandlerImpl`, `IAsyncInfoImpl` (`Completed`, `Result`, `Start`), `async_operation_callback` typedef.
- **Dependencies:** `propidl.idl`, `inspectable.idl`, `asyncinfo.idl`, WinRT contract IDLs.
- **Integration role:** Defines ABI used by `async.c` and consumers like force-feedback async operations.
- **Risks:** Internal-only interface; mismatch between IDL and C implementation would be hard to diagnose at runtime.
- **Study notes:** This is intentionally type-erased (`IInspectable` + `PROPVARIANT`) to reuse one core async pipeline.

### `sources/gaming/wine/dlls/windows.gaming.input/classes.idl`
- **Purpose:** Registers WinRT runtime classes exposed by this DLL.
- **Important symbols/config:** Runtime classes for `RawGameController`, `Gamepad`, `RacingWheel`, `GameControllerFactoryManager`, and force-feedback effects.
- **Dependencies:** Official Windows Gaming Input, Custom, ForceFeedback, Foundation/System/Devices IDLs.
- **Integration role:** Matches `DllGetActivationFactory` routing in `main.c`.
- **Risks:** Class registration drift from activation factory string checks can produce `CLASS_E_CLASSNOTAVAILABLE`.
- **Study notes:** Use this as authoritative list of externally activatable classes.

### `sources/gaming/wine/dlls/windows.gaming.input/condition_effect.c`
- **Purpose:** Implements `IConditionForceEffect` wrapper and factory.
- **Important symbols/config:** `struct condition_effect`, `effect_SetParameters`, `IConditionForceEffectFactory::CreateInstance`, global `condition_effect_factory`.
- **Dependencies:** `IWineForceFeedbackEffectImpl` from `force_feedback.c`, enums from WinRT + provider IDL.
- **Integration role:** Maps WinRT condition parameters into internal effect parameters and returns `IForceFeedbackEffect`.
- **Risks:** Many inspectable metadata methods are `E_NOTIMPL`; activation `ActivateInstance` stubbed (factory path is via `CreateInstance`).
- **Study notes:** Kind-to-type mapping uses `WineForceFeedbackEffectType_Condition + kind`, so enum ordering consistency is critical.

### `sources/gaming/wine/dlls/windows.gaming.input/constant_effect.c`
- **Purpose:** Implements `IConstantForceEffect` and activation factory.
- **Important symbols/config:** `effect_SetParameters`, `effect_SetParametersWithEnvelope`, `constant_effect_factory`.
- **Dependencies:** Internal effect backend (`force_feedback_effect_create`), WinRT force-feedback types.
- **Integration role:** Creates constant-force effects directly via activation (`ActivateInstance`) and configures backend parameters.
- **Risks:** Metadata methods mostly stubs; gain/duration conversion delegated downstream, so incorrect caller ranges may propagate.
- **Study notes:** Unlike condition/periodic, no secondary factory interface is exposed; activation instance path is primary.

### `sources/gaming/wine/dlls/windows.gaming.input/controller.c`
- **Purpose:** Implements `RawGameController` projection, static events/list, and custom factory glue.
- **Important symbols/config:** global `controllers` vector, `controller_added_handlers`/`removed`, `controller_factory` global, `FromGameController` bridge via `manager_factory`.
- **Dependencies:** `IWineGameControllerProvider`, event helper module, vector helper, manager factory.
- **Integration role:** One of the type-specific wrappers created per provider by `manager.c`; provides raw readings and metadata.
- **Risks:** Some API surface stubbed (`GetButtonLabel`, `GetSwitchKind`, input sink callbacks); `GetCurrentReading` copies caller-sized buffers without explicit bounds checks vs provider-reported counts.
- **Study notes:** Pattern mirrors `gamepad.c`/`racing_wheel.c`; good reference for factory/event lifecycle.

### `sources/gaming/wine/dlls/windows.gaming.input/event_handlers.c`
- **Purpose:** Shared event token list management and notification fan-out.
- **Important symbols/config:** `event_handlers_append/remove/notify`, global `handlers_cs`, monotonic `next_token`.
- **Dependencies:** Wine list utilities, WinRT event handler interface.
- **Integration role:** Used by controller/gamepad/racing wheel statics for Added/Removed events.
- **Risks:** `remove` always returns `S_OK` even when token not found; token counter global across all event lists.
- **Study notes:** `notify` clones handlers first to avoid lock-held callbacks and mutation during dispatch.

### `sources/gaming/wine/dlls/windows.gaming.input/force_feedback.c`
- **Purpose:** Core force-feedback implementation: effect backend (`IWineForceFeedbackEffectImpl`/`IForceFeedbackEffect`) and motor (`IForceFeedbackMotor`).
- **Important symbols/config:** `force_feedback_effect_create`, `effect_impl_put_Parameters`, direction remapping, DirectInput effect GUID mapping, async motor operations (`LoadEffectAsync`, `TryEnableAsync`, etc.).
- **Dependencies:** DirectInput (`IDirectInputEffect`, `IDirectInputDevice8`), HID/usage headers, async helpers from `async.c`.
- **Integration role:** Backend used by all effect class files and provider motor exposure; central translation WinRT -> DirectInput.
- **Risks:** Axis handling assumptions (comment notes Y/Z often ignored); several methods return `E_UNEXPECTED` when effect not loaded; metadata methods stubs.
- **Study notes:** Parameter scaling heavily relies on `10000` DirectInput units and `TimeSpan` `/10` conversion to microseconds.

### `sources/gaming/wine/dlls/windows.gaming.input/gamepad.c`
- **Purpose:** Implements `Gamepad` WinRT class, statics, and factory integration.
- **Important symbols/config:** `gamepads` vector + add/remove handlers, `gamepad_GetCurrentReading`, `gamepad_factory`.
- **Dependencies:** Provider state/vibration APIs, manager bridge for `FromGameController`, event helper/vector helper.
- **Integration role:** Type-specific view for providers identified as gamepads; tracks list and raises events.
- **Risks:** Button/axis mapping is fixed positional mapping from provider arrays; API coverage incomplete (`GetButtonLabel` hardcoded none, sink callbacks stubbed).
- **Study notes:** `initial_state` + `state_changed` gate intentionally suppresses initial no-op reading changes.

### `sources/gaming/wine/dlls/windows.gaming.input/main.c`
- **Purpose:** DLL entry and activation routing; starts device monitor thread and provider initialization.
- **Important symbols/config:** `DllGetActivationFactory`, `monitor_thread_proc`, `devnotify_wndproc`, `initialize_providers`, `GUID_DEVINTERFACE_WINEXINPUT`.
- **Dependencies:** SetupAPI/HID enumeration, window message pump (`WM_DEVICECHANGE`), provider create/remove hooks.
- **Integration role:** Top-level bootstrap: discovers devices, tracks hotplug, serves WinRT activation factories.
- **Risks:** `DllGetClassObject` stubbed; monitor thread lifecycle depends on message loop and module ref management (`FreeLibraryAndExitThread`).
- **Study notes:** Activation by runtime class string must match `classes.idl` names exactly.

### `sources/gaming/wine/dlls/windows.gaming.input/manager.c`
- **Purpose:** Controller manager layer bridging providers to per-type factories and maintaining shared controller registry.
- **Important symbols/config:** `controller_list`, `manager_factory` (`IGameControllerFactoryManagerStatics2`), `manager_on_provider_created/removed`, `controller_create`.
- **Dependencies:** Provider interface, type-specific factories (`controller_factory`, `gamepad_factory`, `racing_wheel_factory`), WinRT custom manager contracts.
- **Integration role:** Central orchestration point: for each provider creates one or more wrapper controllers and dispatches add/remove notifications.
- **Risks:** Many `IGameController` and manager statics methods are stubs; lookup in `TryGetFactoryControllerFromGameController` depends on pointer identity and list consistency.
- **Study notes:** Supports game workaround noted in code (querying `IGameController` again when caller passes other interface).

### `sources/gaming/wine/dlls/windows.gaming.input/periodic_effect.c`
- **Purpose:** Implements `IPeriodicForceEffect` and its factory.
- **Important symbols/config:** `effect_get_Kind`, parameter setters, `IPeriodicForceEffectFactory::CreateInstance`, `periodic_effect_factory`.
- **Dependencies:** Internal force-feedback backend and provider enums.
- **Integration role:** Produces periodic effects mapped to internal periodic effect type range.
- **Risks:** Activation `ActivateInstance` is stubbed; many metadata methods stubbed; type mapping depends on enum offset math.
- **Study notes:** Uses `WineForceFeedbackEffectType_Periodic_SquareWave + kind`, so check enum alignment in `provider.idl`.

### `sources/gaming/wine/dlls/windows.gaming.input/private.h`
- **Purpose:** Internal shared header for this module.
- **Important symbols/config:** global factory externs, helper APIs (`vector_create`, provider/manager/event/async/force-feedback creation), `DEFINE_IINSPECTABLE*` macros, `debugstr_vector3`.
- **Dependencies:** WinRT generated headers, provider/async private headers, Wine debug/list utilities.
- **Integration role:** Defines common contracts and macro patterns used across almost every `.c` file.
- **Risks:** Macro-based forwarding can hide control flow and refcount ownership mistakes.
- **Study notes:** `DEFINE_IINSPECTABLE_OUTER` is key to COM aggregation-style outer interface delegation.

### `sources/gaming/wine/dlls/windows.gaming.input/provider.c`
- **Purpose:** Implements low-level provider objects backed by DirectInput/HID, plus provider registry and hotplug hooks.
- **Important symbols/config:** `provider_create/remove`, `IWineGameControllerProvider` vtbl, HID haptics discovery (`open_haptics_device`, `check_haptics_caps`), data format tables (`data_format_xusb`, `data_format_hid`).
- **Dependencies:** DirectInput8, HID parser APIs, manager callbacks, WinRT custom provider interfaces.
- **Integration role:** Hardware abstraction layer feeding controller/gamepad/racing wheel wrappers and force-feedback motor creation.
- **Risks:** Multiple methods return `S_OK` on underlying failures (e.g., state read warning path), several provider properties stubbed, large fixed mappings may not fit all devices.
- **Study notes:** Device classification heuristics combine path markers (`&XI_`) with DirectInput capabilities and actuator count.

### `sources/gaming/wine/dlls/windows.gaming.input/provider.idl`
- **Purpose:** Defines Wine-specific custom interfaces, enums, and structs extending Windows Gaming Input custom provider model.
- **Important symbols/config:** `IWineGameControllerProvider`, `IWineForceFeedbackEffectImpl`, `WineGameControllerState`/`Vibration`, `WineForceFeedbackEffectType`, `IGameControllerImpl`.
- **Dependencies:** Windows Gaming Input/custom/forcefeedback IDLs and Foundation types.
- **Integration role:** ABI contract between provider/backend implementation and higher WinRT wrappers.
- **Risks:** Numeric enum ordering is semantically significant (used by arithmetic mapping in C files).
- **Study notes:** `WineForceFeedbackEffectParameters` is a union with discriminant-style `type`; correctness relies on caller setting matching branch.

### `sources/gaming/wine/dlls/windows.gaming.input/racing_wheel.c`
- **Purpose:** Implements `RacingWheel` wrapper, statics/events, and custom factory hookup.
- **Important symbols/config:** `racing_wheels` vector, add/remove handlers, `racing_wheel_factory`, `get_WheelMotor` passthrough.
- **Dependencies:** Provider interface, event/vector helpers, manager bridge.
- **Integration role:** Type-specific projection for providers classified as racing wheels.
- **Risks:** Most racing-wheel-specific capabilities are unimplemented (`E_NOTIMPL` for clutch/handbrake/shifter/reading/labels).
- **Study notes:** Functional coverage currently strongest around enumeration/events and force-feedback motor retrieval.

### `sources/gaming/wine/dlls/windows.gaming.input/ramp_effect.c`
- **Purpose:** Implements `IRampForceEffect` and activation factory.
- **Important symbols/config:** `effect_SetParameters`, `effect_SetParametersWithEnvelope`, `ramp_effect_factory`.
- **Dependencies:** Internal force-feedback backend and provider parameter types.
- **Integration role:** Creates/configures ramp effects via direct activation path.
- **Risks:** Metadata methods largely stubbed; no extra factory interface (unlike periodic/condition) so activation behavior is central.
- **Study notes:** Envelope-enabled path composes total duration from attack+sustain+release before forwarding.

