# Research: sources/graphics/xserver/Xi/exglobals.h

Source group: `group-022333-1d06d468ae5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/Xi/XIstubs.h`
- **Purpose:** Declares XI server-side backend hooks used by request handlers.
- **Important symbols/configuration:** `SetDeviceMode`, `SetDeviceValuators`, `ChangeDeviceControl`.
- **Dependencies:** Uses `ClientPtr`, `DeviceIntPtr`, `xDeviceCtl` types from core/XI headers.
- **Integration role:** Thin ABI boundary between protocol handlers and device/driver-level control logic.
- **Risks:** Contract-only header; mismatch between declaration and implementation elsewhere would fail late.
- **Study notes:** Trace callers in `setmode.c`, `setdval.c`, `chgdctl.c` to understand semantics and return-code mapping.

### `sources/graphics/xserver/Xi/allowev.c`
- **Purpose:** Implements XI1 `AllowDeviceEvents` request (and swapped variant).
- **Important symbols/configuration:** `SProcXAllowDeviceEvents`, `ProcXAllowDeviceEvents`, mode mapping (`ReplayThisDevice`, `SyncThisDevice`, etc.) to `AllowSome()` actions.
- **Dependencies:** `dixLookupDevice`, `ClientTimeToServerTime`, `AllowSome`, XI protocol request structs.
- **Integration role:** Unfreezes/replays queued device events during grabs; key flow-control point in input sync/async behavior.
- **Risks:** Mode validation is strict; bad mode sets `client->errorValue`. Behavior depends heavily on grab state correctness in DIX.
- **Study notes:** Compare with XI2 allow-events path (`xiallowev.c`) for ownership/touch-era differences.

### `sources/graphics/xserver/Xi/allowev.h`
- **Purpose:** Prototypes for allow-device-events handlers.
- **Important symbols/configuration:** `SProcXAllowDeviceEvents`, `ProcXAllowDeviceEvents`.
- **Dependencies:** Requires `ClientPtr`.
- **Integration role:** Included by extension dispatch/registration modules.
- **Risks:** None beyond declaration drift.
- **Study notes:** Keep aligned with dispatch table entries in `extinit.c`.

### `sources/graphics/xserver/Xi/chgdctl.c`
- **Purpose:** Implements XI1 `ChangeDeviceControl` (device resolution/core/enable controls).
- **Important symbols/configuration:** `SProcXChangeDeviceControl`, `ProcXChangeDeviceControl`, `SRepXChangeDeviceControl`, control selectors (`DEVICE_RESOLUTION`, `DEVICE_ENABLE`, etc.).
- **Dependencies:** `ChangeDeviceControl()` stub hook, `dixLookupDevice`, grab checks, device enable/disable helpers, presence notifications.
- **Integration role:** Protocol-to-device-control adapter; validates request lengths/ranges and emits `DevicePresenceNotify` on success.
- **Risks:** `ChangeDeviceControl()` is called before per-axis min/max resolution validation for resolution updates, so backend-side effects could occur before final `BadValue`.
- **Study notes:** Follow backend implementations of `ChangeDeviceControl` to verify idempotency/rollback expectations.

### `sources/graphics/xserver/Xi/chgdctl.h`
- **Purpose:** Prototypes for device-control change request/reply swap handlers.
- **Important symbols/configuration:** `SProcXChangeDeviceControl`, `ProcXChangeDeviceControl`, `SRepXChangeDeviceControl`.
- **Dependencies:** XI reply struct type.
- **Integration role:** Used by dispatch and reply swap routing.
- **Risks:** Low; interface-only.
- **Study notes:** Check that reply swap function is wired in `SReplyIDispatch`.

### `sources/graphics/xserver/Xi/chgfctl.c`
- **Purpose:** Implements XI1 `ChangeFeedbackControl` for keyboard/pointer/integer/string/bell/LED feedback classes.
- **Important symbols/configuration:** Per-class helpers (`ChangeKbdFeedback`, `ChangePtrFeedback`, etc.), `DO_ALL` sentinel, mask bits (`DvPercent`, `DvLed`, `DvAutoRepeatMode`, etc.).
- **Dependencies:** Device feedback linked lists and per-class `CtrlProc` callbacks; defaults from global keyboard/pointer controls.
- **Integration role:** Central mutation path for legacy XI feedback state.
- **Risks:** In-place byte swapping on request payload; many class-specific validation branches; partial semantics differ per class (e.g., `DvKey` requires `DvAutoRepeatMode`).
- **Study notes:** Map each mask bit to XIproto fields; verify which drivers still honor these callbacks versus properties/XI2.

### `sources/graphics/xserver/Xi/chgfctl.h`
- **Purpose:** Prototypes for feedback-control change handlers.
- **Important symbols/configuration:** `SProcXChangeFeedbackControl`, `ProcXChangeFeedbackControl`.
- **Dependencies:** `ClientPtr`.
- **Integration role:** Dispatch include.
- **Risks:** Declaration drift only.
- **Study notes:** Pair with `getfctl.c` for state/read symmetry.

### `sources/graphics/xserver/Xi/chgkbd.c`
- **Purpose:** Stub for XI1 `ChangeKeyboardDevice`.
- **Important symbols/configuration:** `ProcXChangeKeyboardDevice` returns `BadDevice` after size check.
- **Dependencies:** Request macros; includes legacy headers but no active backend call.
- **Integration role:** Keeps opcode behavior defined while feature is effectively disabled.
- **Risks:** Clients relying on old core-keyboard switching semantics will always fail.
- **Study notes:** Historical behavior was superseded by master/slave model (XI2 hierarchy).

### `sources/graphics/xserver/Xi/chgkbd.h`
- **Purpose:** Prototype for keyboard-device change request.
- **Important symbols/configuration:** `ProcXChangeKeyboardDevice`.
- **Dependencies:** `ClientPtr`.
- **Integration role:** Dispatch declaration.
- **Risks:** None.
- **Study notes:** Treat as legacy compatibility surface.

### `sources/graphics/xserver/Xi/chgkmap.c`
- **Purpose:** Implements XI1 `ChangeDeviceKeyMapping`.
- **Important symbols/configuration:** `SProcXChangeDeviceKeyMapping`, `ProcXChangeDeviceKeyMapping`, `count = keyCodes * keySymsPerKeyCode`.
- **Dependencies:** `dixLookupDevice`, shared helper `ChangeKeyMapping` (in `exevents.c`), request-size macros.
- **Integration role:** Protocol entry point for device keymap mutation.
- **Risks:** Product `keyCodes * keySymsPerKeyCode` trusted for fixed-size checks; robust length checks mitigate but still a critical parser area.
- **Study notes:** Confirm XKB-side side effects through `XkbApplyMappingChange`.

### `sources/graphics/xserver/Xi/chgkmap.h`
- **Purpose:** Prototypes for keymap change handlers.
- **Important symbols/configuration:** `SProcXChangeDeviceKeyMapping`, `ProcXChangeDeviceKeyMapping`.
- **Dependencies:** `ClientPtr`.
- **Integration role:** Dispatch include.
- **Risks:** Low.
- **Study notes:** Paired with `getkmap.c` read path.

### `sources/graphics/xserver/Xi/chgprop.c`
- **Purpose:** Implements XI1 `ChangeDeviceDontPropagateList`.
- **Important symbols/configuration:** `SProcXChangeDeviceDontPropagateList`, `ProcXChangeDeviceDontPropagateList`, modes `AddToList` / `DeleteFromList`.
- **Dependencies:** Window lookup, `CreateMaskFromList`, `DeviceEventSuppressForWindow`, per-window `OtherInputMasks`.
- **Integration role:** Controls per-window suppression of propagation for extension event masks.
- **Risks:** Bad-mode path sets `errorValue` to `window` (not mode), which is surprising for debugging/clients.
- **Study notes:** Understand `dontPropagateMask` merge behavior with `RecalculateDeviceDeliverableEvents`.

### `sources/graphics/xserver/Xi/chgprop.h`
- **Purpose:** Prototypes for dont-propagate list mutation handlers.
- **Important symbols/configuration:** `SProcXChangeDeviceDontPropagateList`, `ProcXChangeDeviceDontPropagateList`.
- **Dependencies:** `ClientPtr`.
- **Integration role:** Dispatch declaration.
- **Risks:** None.
- **Study notes:** Legacy XI1 window-mask management interface.

### `sources/graphics/xserver/Xi/chgptr.c`
- **Purpose:** Stub for XI1 `ChangePointerDevice`.
- **Important symbols/configuration:** `ProcXChangePointerDevice` only validates request size then returns `BadDevice`.
- **Dependencies:** None beyond request macros.
- **Integration role:** Explicitly unsupported legacy request in modern hierarchy model.
- **Risks:** Legacy clients cannot repoint core pointer via XI1.
- **Study notes:** Modern equivalent is XI2 hierarchy manipulation.

### `sources/graphics/xserver/Xi/chgptr.h`
- **Purpose:** Prototype header for pointer-device change logic plus focus-class cleanup symbol.
- **Important symbols/configuration:** `ProcXChangePointerDevice`, `DeleteFocusClassDeviceStruct`.
- **Dependencies:** `DeviceIntPtr` for cleanup declaration.
- **Integration role:** Cross-file declaration surface.
- **Risks:** `DeleteFocusClassDeviceStruct` not implemented here; ensure linkage from other module.
- **Study notes:** Track actual owner of focus cleanup implementation.

### `sources/graphics/xserver/Xi/closedev.c`
- **Purpose:** Implements XI1 `CloseDevice` cleanup.
- **Important symbols/configuration:** `ProcXCloseDevice`, recursive helpers `DeleteDeviceEvents`/`DeleteEventsFromChildren`.
- **Dependencies:** Screen/window tree traversal, passive grab resource deletion, client matching.
- **Integration role:** Removes a client’s selections/grabs for a device and deactivates its active grab.
- **Risks:** Full window-tree scan on each screen; expensive in large hierarchies.
- **Study notes:** Confirm resource cleanup invariants with `RT_INPUTCLIENT` management in `exevents.c`.

### `sources/graphics/xserver/Xi/closedev.h`
- **Purpose:** Prototype for close-device request handler.
- **Important symbols/configuration:** `ProcXCloseDevice`.
- **Dependencies:** `ClientPtr`.
- **Integration role:** Dispatch include.
- **Risks:** None.
- **Study notes:** Legacy XI1 lifecycle endpoint.

### `sources/graphics/xserver/Xi/devbell.c`
- **Purpose:** Implements XI1 `DeviceBell`.
- **Important symbols/configuration:** `ProcXDeviceBell`, supports `KbdFeedbackClass` and `BellFeedbackClass`; percent transform formula.
- **Dependencies:** Device lookup with `DixBellAccess`, feedback lists, class-specific `BellProc`.
- **Integration role:** Runtime bell trigger with per-device/per-feedback targeting.
- **Risks:** Percent math is nontrivial and legacy-specific; invalid `BellProc` pointer returns `BadValue`.
- **Study notes:** Compare behavior with core bell semantics for compatibility testing.

### `sources/graphics/xserver/Xi/devbell.h`
- **Purpose:** Prototype for device bell request.
- **Important symbols/configuration:** `ProcXDeviceBell`.
- **Dependencies:** `ClientPtr`.
- **Integration role:** Dispatch declaration.
- **Risks:** None.
- **Study notes:** Pair with feedback state accessors in `getfctl.c`.

### `sources/graphics/xserver/Xi/exevents.c`
- **Purpose:** Core XI event engine: state updates, delivery, grabs, touch/gesture ownership, class copying, per-window selection/mask plumbing.
- **Important symbols/configuration:** `ProcessOtherEvent`, `UpdateDeviceState`, `ProcessTouchEvent`, `ProcessGestureEvent`, `DeepCopyDeviceClasses`, `SetScrollValuator`, `GrabButton/GrabKey/GrabTouchOrGesture`, `SelectForWindow`, `RecalculateDeviceDeliverableEvents`, `XISetEventMask`.
- **Dependencies:** Nearly all DIX input/window/grab/XKB/XACE subsystems; XI1 + XI2 conversion/delivery helpers.
- **Integration role:** Primary integration point where low-level device events become XI/core client-visible events and where grabs/focus/masks are enforced.
- **Risks:** Very high complexity and broad side effects; concurrency/ordering assumptions (`input_lock`, event replay), ownership state machines (touch), and memory-lifecycle edges (class deep copy, listener resources).
- **Study notes:** Read in slices:  
  1) device-state updates,  
  2) touch ownership pipeline,  
  3) gesture pipeline,  
  4) window mask/resource lifecycle.  
  Add targeted tests around touch replay, passive-grab activation, and device-changed class propagation.

### `sources/graphics/xserver/Xi/exglobals.h`
- **Purpose:** External declarations for XI globals shared across modules.
- **Important symbols/configuration:** error codes (`BadDevice`, `BadMode`, etc.), event masks/constants, event type globals, `RT_INPUTCLIENT`, `XIClientPrivateKey`.
- **Dependencies:** Defined mostly in `extinit.c`.
- **Integration role:** Shared state contract for extension-wide request/event code.
- **Risks:** Global mutable state; initialization order matters.
- **Study notes:** Use alongside `extinit.c` to understand final runtime values.

### `sources/graphics/xserver/Xi/extinit.c`
- **Purpose:** XI extension bootstrap, request dispatch tables, swap dispatch/reply/event swap wiring, event-mask/type registration, teardown.
- **Important symbols/configuration:** `ProcIVector`/`SProcIVector`, `XInputExtensionInit`, `FixExtensionEvents`, `SEventIDispatch`, `XI2EventSwap`, global mask constants.
- **Dependencies:** Extension framework (`AddExtension`, swap vectors), GE for XI2, many XI request modules, barrier/property init.
- **Integration role:** Control plane for opcode routing and protocol compatibility across byte order and XI versions.
- **Risks:** Dispatch table integrity is critical; opcode misalignment or missing swap handlers causes protocol breakage. Many globals reset on teardown.
- **Study notes:** Verify opcode-to-handler map against XI protocol specs; this file is the canonical index of supported requests.

### `sources/graphics/xserver/Xi/getbmap.c`
- **Purpose:** Implements XI1 `GetDeviceButtonMapping`.
- **Important symbols/configuration:** `ProcXGetDeviceButtonMapping`, `SRepXGetDeviceButtonMapping`.
- **Dependencies:** device lookup (`DixGetAttrAccess`), `ButtonClassPtr`.
- **Integration role:** Read-side counterpart of button mapping mutation path.
- **Risks:** Returns `BadMatch` for non-button devices; straightforward otherwise.
- **Study notes:** Pair with `SetButtonMapping` in `exevents.c` and XI1 set request module.

### `sources/graphics/xserver/Xi/getbmap.h`
- **Purpose:** Prototypes for get-button-map request and swapped reply.
- **Important symbols/configuration:** `ProcXGetDeviceButtonMapping`, `SRepXGetDeviceButtonMapping`.
- **Dependencies:** XI reply struct type.
- **Integration role:** Dispatch/reply swap declarations.
- **Risks:** Low.
- **Study notes:** Keep signature in sync with reply dispatcher.

### `sources/graphics/xserver/Xi/getdctl.c`
- **Purpose:** Implements XI1 `GetDeviceControl` for resolution/core/enable state.
- **Important symbols/configuration:** `SProcXGetDeviceControl`, `ProcXGetDeviceControl`, `CopySwapDeviceResolution/Core/Enable`, `SRepXGetDeviceControl`.
- **Dependencies:** device class presence (`valuator`), dynamic buffer allocation, swapped output encoding.
- **Integration role:** Query side for control states changed via `ChangeDeviceControl`.
- **Risks:** Buffer construction depends on computed `total_length`; safe but critical wire-format builder.
- **Study notes:** Deprecated controls (`ABS_CALIB`, `ABS_AREA`) intentionally return `BadMatch`.

### `sources/graphics/xserver/Xi/getdctl.h`
- **Purpose:** Prototypes for get-device-control handlers and reply swap.
- **Important symbols/configuration:** `SProcXGetDeviceControl`, `ProcXGetDeviceControl`, `SRepXGetDeviceControl`.
- **Dependencies:** XI reply struct.
- **Integration role:** Dispatch include.
- **Risks:** None.
- **Study notes:** Complements `chgdctl.c`.

### `sources/graphics/xserver/Xi/getfctl.c`
- **Purpose:** Implements XI1 `GetFeedbackControl`.
- **Important symbols/configuration:** per-class copy/swap helpers (`CopySwapKbdFeedback`, etc.), `ProcXGetFeedbackControl`, `SRepXGetFeedbackControl`.
- **Dependencies:** All feedback class linked lists and their control structs.
- **Integration role:** Serializes current feedback state for clients; mirror of `chgfctl.c`.
- **Risks:** Variable-sized output (especially string feedback keysyms); serialization correctness is essential.
- **Study notes:** Good reference for exact wire representation of each feedback class.

### `sources/graphics/xserver/Xi/getfctl.h`
- **Purpose:** Prototypes for get-feedback-control and swapped reply.
- **Important symbols/configuration:** `ProcXGetFeedbackControl`, `SRepXGetFeedbackControl`.
- **Dependencies:** XI reply type.
- **Integration role:** Dispatch/reply declarations.
- **Risks:** Low.
- **Study notes:** Keep in sync with reply dispatch in `extinit.c`.

### `sources/graphics/xserver/Xi/getfocus.c`
- **Purpose:** Implements XI1 `GetDeviceFocus`.
- **Important symbols/configuration:** `ProcXGetDeviceFocus`, maps internal focus sentinels (`NoneWin`, `PointerRootWin`, `FollowKeyboardWin`) to protocol constants; `SRepXGetDeviceFocus`.
- **Dependencies:** device focus class, focus access lookup.
- **Integration role:** Exposes per-device focus state to clients.
- **Risks:** Returns `BadDevice` when `dev->focus` missing, which differs from many other queries that use `BadMatch`.
- **Study notes:** Pair with focus mutation logic in XI1/XI2 set-focus handlers and focus transitions in `exevents.c`.

### `sources/graphics/xserver/Xi/getfocus.h`
- **Purpose:** Prototypes for get-focus request and swapped reply.
- **Important symbols/configuration:** `ProcXGetDeviceFocus`, `SRepXGetDeviceFocus`.
- **Dependencies:** XI reply struct.
- **Integration role:** Dispatch include.
- **Risks:** None.
- **Study notes:** Minimal wrapper header.

### `sources/graphics/xserver/Xi/getkmap.c`
- **Purpose:** Implements XI1 `GetDeviceKeyMapping`.
- **Important symbols/configuration:** `ProcXGetDeviceKeyMapping`, `SRepXGetDeviceKeyMapping`; uses `XkbGetCoreMap`.
- **Dependencies:** XKB descriptor bounds (`min_key_code`/`max_key_code`), swap reply helper `CopySwap32Write`.
- **Integration role:** Read-side keymap query bridge from XKB internals to XI1 wire format.
- **Risks:** Allocates temporary core map and writes variable payload; correctness tied to XKB map width/count validation.
- **Study notes:** Complements `ChangeKeyMapping` path (`chgkmap.c` + `exevents.c`).

### `sources/graphics/xserver/Xi/getkmap.h`
- **Purpose:** Prototypes for get-key-map request and swapped reply.
- **Important symbols/configuration:** `ProcXGetDeviceKeyMapping`, `SRepXGetDeviceKeyMapping`.
- **Dependencies:** XI reply type.
- **Integration role:** Dispatch declaration.
- **Risks:** Low.
- **Study notes:** Keep aligned with `SReplyIDispatch` and handler signatures.

