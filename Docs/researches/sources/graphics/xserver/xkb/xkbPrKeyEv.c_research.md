# Research: sources/graphics/xserver/xkb/xkbPrKeyEv.c

Source group: `group-022534-097815b8994b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/xkb/xkbAccessX.c`
- **Purpose:** Implements AccessX runtime behavior (SlowKeys, StickyKeys, BounceKeys, MouseKeys, AccessX timeout, keyboard response group toggles) and related timers/beeps.
- **Important symbols/config:**  
  - Global defaults: `XkbDfltRepeatDelay`, `XkbDfltRepeatInterval`, `XkbDfltAccessXTimeout*`, `XkbDfltAccessXFeedback`, `XkbDfltAccessXOptions`.  
  - Init path: `AccessXInit`, `AccessXComputeCurveFactor`.  
  - Event filters: `AccessXFilterPressEvent`, `AccessXFilterReleaseEvent`.  
  - Timer callbacks: `AccessXKRGExpire`, `AccessXSlowKeyExpire`, `AccessXRepeatKeyExpire`, `AccessXBounceKeyExpire`, `AccessXTimeoutExpire`.
- **Dependencies:** X server input/event core (`DeviceIntPtr`, `DeviceEvent`, timers), XKB server internals (`xkbsrv.h`), indicator/notify helpers (`XkbSend*Notify`, `XkbUpdateIndicators`), DDX hooks (`XkbDDXAccessXBeep`).
- **Integration role:** Sits between raw key events and `XkbProcessKeyboardEvent`, conditionally suppressing/synthesizing events and mutating XKB controls/state; coordinates with LEDs and client notifications.
- **Risks:** Heavy timer/state coupling (`krgTimerActive`, `slowKey`, `repeatKey`) can create subtle stuck-state bugs; magic-sequence toggles (Shift repeats/holds) are timing-sensitive; multiple side effects per key event (beep, notify, controls, indicators) increase regression surface.
- **Study notes:** Trace one press/release through `AccessXFilter*` + timer callback paths, then verify resulting `XkbProcessKeyboardEvent` calls and control-notify/indicator updates.

## FILE: `sources/graphics/xserver/xkb/xkbActions.c`
- **Purpose:** Core XKB action engine: resolves key/button actions, installs per-key filters, executes pointer/device/control side effects, and applies resulting state transitions.
- **Important symbols/config:**  
  - Wrapping infra: `xkbDevicePrivateKeyRec`, `XkbSetExtension`, `xkbUnwrapProc`.  
  - Action resolution: `_FixUpAction`, `XkbGetKeyAction`, `XkbGetButtonAction`.  
  - Filter handlers: `_XkbFilterSetState`, `_XkbFilterLatchState`, `_XkbFilterLockState`, `_XkbFilterISOLock`, pointer/button/control/message/redirect/device-private filters.  
  - State application: `_XkbEnsureStateChange`, `_XkbApplyState`, `XkbHandleActions`, `XkbPushLockedStateToSlaves`, `XkbClearAllLatchesAndLocks`.
- **Dependencies:** XKB state/types/actions (`xkbsrv.h`), input event pipeline wrapping/unwrapping, pointer injection helpers (`GetPointerEvents`, `mieqProcessDeviceEvent`), DDX callbacks (`XkbDDXTerminateServer`, `XkbDDXSwitchScreen`, `XkbDDXPrivate`).
- **Integration role:** Central dispatcher translating symbolic XKB actions into concrete server behavior and consistent state/indicator notifications; invoked by keyboard event processing (`xkbPrKeyEv.c`).
- **Risks:** Complex filter lifecycle (`active`, `keycode`, `priv`, `upAction`) is prone to reentrancy/repeat corner cases; redirect and injected events temporarily rewrite state, so restore correctness is critical; master/slave pointer/button handling can duplicate/miss events if invariants drift.
- **Study notes:** Build a matrix by action type (`Set/Latch/Lock`, pointer, redirect, message, controls) and verify press/release/repeat semantics plus `sendEvent` behavior.

## FILE: `sources/graphics/xserver/xkb/xkbDflts.h`
- **Purpose:** Auto-generated built-in XKB defaults: key types, compat symbol interpretations, virtual mod names, and default indicator names.
- **Important symbols/config:**  
  - Virtual mods: `vmod_*`, `vmod_*Mask`.  
  - Default key types: `dflt_types`, `map_*`, `preserve_ALPHABETIC`, `initTypeNames()`.  
  - Compat map: `dfltSI[]` (many symbol→action interpretations), `compatMap`.  
  - Indicator naming: `initIndicatorNames()`.
- **Dependencies:** Consumed by initialization code (`xkbInit.c`) via static include; relies on XKB structs/macros (`XkbKTMapEntryRec`, `XkbSymInterpretRec`, etc.).
- **Integration role:** Seed data used when keymap components are absent or incomplete; establishes baseline server behavior for common modifiers, keypad mousekeys, ISO group behavior, etc.
- **Risks:** Generated file is not hand-maintained; stale generation inputs can silently affect defaults; broad default `dfltSI` table makes behavior debugging non-obvious.
- **Study notes:** Correlate specific `dfltSI` entries (e.g., keypad pointer, AccessX enable, group actions) with handlers in `xkbActions.c` and AccessX logic.

## FILE: `sources/graphics/xserver/xkb/xkbEvents.c`
- **Purpose:** Emits XKB protocol events and compatibility mapping notifications (core/XI), plus per-client XKB event filtering/state translation.
- **Important symbols/config:**  
  - Legacy bridge: `XkbSendLegacyMapNotify`.  
  - Event senders: `XkbSendNewKeyboardNotify`, `XkbSendStateNotify`, `XkbSendMapNotify`, `XkbSendControlsNotify`, `XkbSendIndicatorNotify`, `XkbSendAccessXNotify`, `XkbSendActionMessage`, etc.  
  - Controls diffing: `XkbComputeControlsNotify`.  
  - Outbound event rewrite for clients: `XkbFilterEvents`.  
  - Client-interest resource tracking: `XkbFindClientResource`, `XkbAddClientResource`, `XkbRemoveResourceClient`.
- **Dependencies:** Global client tables/state (`clients`, `currentMaxClients`), XI helpers, byte-swap macros, XKB interest lists on devices.
- **Integration role:** Notification hub tying state/map/control/LED changes to client-visible protocol events while preserving backward compatibility semantics.
- **Risks:** Per-client mask logic is dense and historically bug-prone (noted in comments); swapped-client handling must stay exact; resource cleanup path can accidentally leave auto-controls active if mishandled.
- **Study notes:** Follow one change path via `XkbSendNotification` to see which event families fire and which masks gate delivery.

## FILE: `sources/graphics/xserver/xkb/xkbInit.c`
- **Purpose:** XKB subsystem/device initialization, defaults/rules management (RMLVO), keymap compilation/caching, and teardown.
- **Important symbols/config:**  
  - Rules/default globals: `XkbBaseDirectory`, `XkbBinDirectory`, `XkbWantAccessX`, `Xkb*Dflt`, `Xkb*Used`, `XkbWantRulesProp`.  
  - Rules API: `XkbGetRulesDflts`, `XkbSetRulesDflts`, `XkbSetRulesUsed`, `XkbWriteRulesProp`.  
  - Init path: `InitKeyboardDeviceStructInternal` (compile/copy keymap, allocate maps, init names/controls/indicators, actions).  
  - Cleanup: `XkbFreeInfo`, `XkbDeleteRulesDflts`, `XkbDeleteRulesUsed`.  
  - CLI parsing: `XkbProcessArguments`, `XkbUseMsg`.
- **Dependencies:** XKB compiler/load pieces (`XkbCompileKeymap*`, `xkbfile`, `XKMformat`), server property system, device/key feedback setup, defaults from included `xkbDflts.h`.
- **Integration role:** Bootstraps per-device `xkbInfo` and keyboard semantics before runtime processing in action/access/LED/event modules.
- **Risks:** Large init function with many unwind labels is sensitive to partial-allocation failures; cached-keymap reuse relies on RMLVO comparison correctness; command-line knobs directly alter global defaults across devices.
- **Study notes:** Audit unwind paths and object ownership; map initialization order to later runtime assumptions (`AccessXInit`, indicator maps, `XkbUpdateActions`).

## FILE: `sources/graphics/xserver/xkb/xkbLEDs.c`
- **Purpose:** Computes and applies indicator (LED) state/map/name changes, including LED-driven keyboard side effects and extension-device LED syncing.
- **Important symbols/config:**  
  - Update selection: `XkbIndicatorsToUpdate`, `XkbCheckIndicatorMaps`.  
  - Auto/effective state: `ComputeAutoState`, `XkbUpdateLedAutoState`, `XkbUpdateIndicators`.  
  - Explicit LED set path: `XkbSetIndicators`, `XkbApplyLedStateChanges`, `XkbApplyLedMapChanges`, `XkbApplyLedNameChanges`.  
  - Feedback objects: `XkbAllocSrvLedInfo`, `XkbFindSrvLedInfo`, `XkbFlushLedEvents`, `XkbForceUpdateDeviceLEDs`.
- **Dependencies:** XKB state/controls/events, DDX LED update hook (`XkbDDXUpdateDeviceIndicators`), device feedback classes (keyboard/LED feedback), input device list.
- **Integration role:** Converts XKB logical state/control changes into LED hardware state and protocol notifications, and in reverse allows explicit LED changes to affect locks/latches/controls when maps request it.
- **Risks:** Bidirectional coupling (LED state can drive keyboard state) can introduce loops or surprising side effects; default-vs-nondefault `XkbSrvLedInfo` ownership is delicate; master/slave propagation adds consistency risks.
- **Study notes:** Track `explicitState`, `autoState`, `effectiveState` transitions and when `XkbFlushLedEvents` is called to understand event batching behavior.

## FILE: `sources/graphics/xserver/xkb/xkbPrKeyEv.c`
- **Purpose:** Keyboard event entry point for XKB processing; enforces key behaviors (lock/radio/overlay) and routes through AccessX filters/action handling.
- **Important symbols/config:**  
  - Core processing: `XkbProcessKeyboardEvent`.  
  - Wrapper hook: `ProcessKeyboardEvent` (checks event type, dispatches to AccessX filter or direct processing).  
  - Behavior handling: `XkbKB_Default`, `XkbKB_Lock`, `XkbKB_RadioGroup`, `XkbKB_Overlay1/2` with `overlay_perkey_state`.
- **Dependencies:** Action engine (`XkbHandleActions`), AccessX filters (`AccessXFilterPressEvent/ReleaseEvent`), input wrapping macros.
- **Integration role:** Front door from input events to XKB state machine; ensures low-level behavior rewriting occurs before action execution.
- **Risks:** Behavior transforms mutate `event->type` and `event->detail.key` in-place, which can be fragile; overlay tracking relies on per-key bit correctness across press/release ordering.
- **Study notes:** Validate each behavior branch against repeated keys and out-of-order releases; especially overlay case with “key pressed while overlay active.”

## FILE: `sources/graphics/xserver/xkb/xkbSwap.c`
- **Purpose:** Byte-order swap handlers for all XKB extension requests from clients with opposite endianness.
- **Important symbols/config:**  
  - Per-request swap procs: `SProcXkb*` family (UseExtension, SelectEvents, Set/Get* map/names/controls/geometry/device info, etc.).  
  - Dispatcher: `SProcXkbDispatch`.
- **Dependencies:** X request structs/protocol headers, core swap macros (`swaps`, `swapl`), normal request handlers (`ProcXkb*`).
- **Integration role:** Protocol boundary layer ensuring request payloads are converted before reaching semantic handlers.
- **Risks:** Any missing/incorrect field swap causes silent protocol corruption; `SProcXkbSelectEvents` variable-length payload parsing is particularly error-prone.
- **Study notes:** Compare each `SProc` field swaps against corresponding request struct definitions; prioritize auditing variable-length and mask-dependent paths.

