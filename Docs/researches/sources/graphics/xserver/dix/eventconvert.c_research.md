# Research: sources/graphics/xserver/dix/eventconvert.c

Source group: `group-022342-fe43bcf979a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/dix/enterleave.c`

- **Purpose:** Implements server-side policy for pointer enter/leave and keyboard focus in/out delivery across core X11, XI1, and XI2 in MPX (multiple master devices) scenarios, including suppression rules so core clients see at most one coherent logical transition per window.
- **Important symbols/configuration:**  
  - Global per-device trackers: `PointerWindows[MAXDEVICES]`, `FocusWindows[MAXDEVICES]`.  
  - State mutators: `EnterWindow`, `LeaveWindow`, `SetFocusIn`, `SetFocusOut`.  
  - Transition engines: `DoEnterLeaveEvents`, `DoFocusEvents`, with branching for ancestor/descendant/nonlinear and PointerRoot/None cases.  
  - Core/XI dispatch helpers: `CoreEnterLeaveEvent`, `DeviceEnterLeaveEvent`, `CoreFocusEvent`, `DeviceFocusEvent`, plus recursive path walkers (`*Notifies`, `*Focus*Events`).  
  - XI focus payload construction includes modifier/group state and button bitmap (`xXIFocusInEvent`), plus XI1 fallback and optional `DeviceStateNotify`.
- **Dependencies:** X protocol/XI headers, DIX input/window internals (`inputstr.h`, `windowstr.h`, `scrnintstr.h`), event conversion/filtering (`eventconvert.h`), XKB state (`xkbsrv.h`), global screen info (`exglobals.h`), utility macros (`inpututils.h`).
- **Integration role:** Central policy layer between device/sprite/focus changes and actual wire event delivery (`DeliverEventsToWindow`). It relies on current device hierarchy and sprite position and is invoked by broader input/focus management paths.
- **Risks/edge cases:**  
  - Explicit FIXME: grabbed-device handling in `HasPointer()` is a workaround and may mis-model true pointer presence.  
  - Several comments mark protocol-subwindow behavior as “WRONG”, signaling known spec/model mismatches in some Inferior transitions.  
  - `MAXDEVICES` indexing by `dev->id` assumes valid stable IDs and array bounds discipline elsewhere.  
  - Complex suppression logic (`HasPointer/HasFocus` + first-child checks) is fragile and hard to reason about across multi-device races.
- **Study notes:**  
  - Read this as two parallel state machines: pointer enter/leave and keyboard focus, each with core suppression + XI device notifications.  
  - The numbered “Case” comments are the semantic contract; map each branch helper to those cases when debugging regressions.  
  - `NotifyPointer` focus events are tightly coupled to the keyboard’s paired pointer (master relationship), not all pointers.

## `sources/graphics/xserver/dix/enterleave.h`

- **Purpose:** Public interface for enter/leave and focus event orchestration and low-level emitters used across DIX.
- **Important symbols/configuration:** Declares `DoEnterLeaveEvents`, `EnterLeaveEvent`, `CoreEnterLeaveEvent`, `DeviceEnterLeaveEvent`, `DeviceFocusEvent`, `CoreFocusEvent`, `EnterWindow`, `SetFocusIn`, `SetFocusOut`.
- **Dependencies:** Includes `dix.h` for core types/prototypes; relies on `DeviceIntPtr`, `WindowPtr`, and X11 `Window` IDs from wider server headers.
- **Integration role:** Contract boundary so other subsystems can trigger synthesized transitions without depending on `enterleave.c` internals.
- **Risks/edge cases:** Minimal header guards and externs only; correctness risk is API misuse (wrong mode/detail/window pairing) by callers.
- **Study notes:** Treat this header as the event-policy API surface; implementation details (suppression and traversal) are intentionally hidden in `enterleave.c`.

## `sources/graphics/xserver/dix/eventconvert.c`

- **Purpose:** Converts internal DIX `InternalEvent` structures into protocol wire formats for core, XI1, and XI2 clients.
- **Important symbols/configuration:**  
  - Entry points: `EventToCore`, `EventToXI`, `EventToXI2`.  
  - Type mappers: `GetCoreType`, `GetXIType`, `GetXI2Type`, gesture helpers `GestureTypeToBegin/End`.  
  - Key converters: `eventToKeyButtonPointer` (XI1), `eventToDeviceEvent` (XI2 cooked), `eventToRawEvent`, `eventToDeviceChanged`, gesture/barrier/touch ownership converters.  
  - Valuator packing: `countValuators`, `getValuatorEvents`, segmented XI1 `deviceValuator` chains via `MORE_EVENTS`.  
  - Repeat flag hack: `EventSetKeyRepeatFlag`/`EventIsKeyRepeat` stores repeat info in `sequenceNumber`.
- **Dependencies:** XI/XI2 protocol headers, DIX event/input structs (`eventstr.h`, `inputstr.h`), device query/XKB helpers, bit/packing utilities, global request extension code `IReqCode`.
- **Integration role:** Serialization layer between server-internal event production and client-facing protocol delivery; used broadly before filtering/sending events.
- **Risks/edge cases:**  
  - Known protocol constraints: XI1 drops events for large `deviceid`/detail values and certain motion cases without valuators.  
  - Hardcoded max-mask sizing (`MAX_BUTTONS`, `MAX_VALUATORS`) may over-allocate and couples wire payload size to compile-time constants.  
  - Repeat hack uses `sequenceNumber` side-channel; fragile if assumptions change.  
  - Some event families intentionally return `BadMatch`/`BadImplementation`; callers must handle partial coverage.
- **Study notes:**  
  - Start with `EventToXI2` to understand modern path; XI1/core paths are compatibility layers with tighter limits.  
  - Pay attention to variable-length payload layout (`[header][mask][values]`) and length fields in 4-byte units.  
  - Conversion code mixes semantic mapping and wire packing; protocol regressions often come from mask/length/count mismatches.

