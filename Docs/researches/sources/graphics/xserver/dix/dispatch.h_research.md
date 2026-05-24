# Research: sources/graphics/xserver/dix/dispatch.h

Source group: `group-022341-f4ae0a170c63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/dix/dispatch.c`

- **Purpose:** Central DIX dispatcher: runs the main server loop (`Dispatch`), schedules client request execution, handles connection setup/teardown, and implements a large portion of core X11 `Proc*` request handlers (windows, drawables, fonts, GC, colormaps, cursors, images, host access, screensaver, etc.).
- **Important symbols/config:**
  - Scheduling/state: `ready_clients`, `saved_ready_clients`, `output_pending_clients`, `SmartSchedule*`, `dispatchException`, `isItTimeToYield`.
  - Grabs: `grabState`, `grabClient`, `grabWaiters`, `ProcGrabServer`, `UngrabServer`.
  - Client lifecycle: `NextAvailableClient`, `ProcInitialConnection`, `ProcEstablishConnection`, `SendConnSetup`, `CloseDownClient`, `KillAllClients`.
  - Protocol setup: `CreateConnectionBlock`, `connSetupPrefix`, `ConnectionInfo`.
  - Screen/GPU management: `AddScreen`, `AddGPUScreen`, `RemoveGPUScreen`, attach/detach helpers.
- **Dependencies:** Heavy use of DIX resource/security APIs (`dixLookup*`, `AddResource`, `FreeResource`, `XaceHook*`), OS/event APIs (`WaitForSomething`, timers, input processing), screen method vtables (`pScreen->...`), and optional features (`XSERVER_DTRACE`, `PANORAMIX`, `COMPOSITE/ROOTLESS`).
- **Integration role:** This is the core protocol-execution hub between networked clients and all server subsystems (window tree, rendering ops, font/colormap stacks, authorization, and per-screen backends).
- **Risks/hotspots:**
  - Very large monolithic file with many manual request-size/path validations.
  - Complex state interactions (sleeping clients, grabs, termination timers, smart scheduling penalties).
  - Security-sensitive boundary: all request handlers must correctly combine lookup + access checks.
  - Signal/async behavior (`volatile` flags, timer-driven exceptions) can be subtle.
- **Study notes:** Trace a request end-to-end via `Dispatch -> ReadRequestFromClient -> XaceHookDispatch -> requestVector[...]`; separately map lifecycle `NextAvailableClient -> ProcInitialConnection -> ProcEstablishConnection -> CloseDownClient`.

---

## `sources/graphics/xserver/dix/dispatch.h`

- **Purpose:** Public prototype surface for dispatch-related request handlers (`Proc*`) across `dispatch.c` and related DIX modules.
- **Important symbols/config:** Declarations for connection setup handlers (`ProcInitialConnection`, `ProcEstablishConnection`) and most core protocol requests (window/GC/pixmap/font/colormap/input/saver/host control).
- **Dependencies:** Relies on `ClientPtr` and shared DIX type definitions from included headers.
- **Integration role:** Acts as the compile-time contract linking request vectors and cross-module handler calls.
- **Risks:** Prototype drift vs implementations is a maintenance risk; broad API surface increases coupling.
- **Study notes:** Use as a quick index of core protocol handlers and to locate ownership by request family.

---

## `sources/graphics/xserver/dix/dixfonts.c`

- **Purpose:** DIX font subsystem orchestration: font path element (FPE) management, font open/close/query/list flows, async/suspend handling, and libxfont2 integration.
- **Important symbols/config:**
  - FPE state: `font_path_elements`, `fpe_functions`, `num_fpes`, `SetFontPathElements`.
  - Caching: `patternCache`/font pattern cache usage in `OpenFont`, `CloseFont`, path changes.
  - Async closures: `OFclosureRec`, `LFclosureRec`, `LFWIclosureRec`, `PTclosureRec`, `ITclosureRec`.
  - Text rendering entry points: `PolyText`, `ImageText`; helper `LoadGlyphs`.
  - libxfont2 bridge: `xfont2_client_funcs`, `InitFonts`, FPE function registration.
- **Dependencies:** `libxfont2`, DIX resource model, screen font realize/unrealize hooks, client sleep/wakeup/work-queue machinery, XACE access hooks.
- **Integration role:** Connects protocol requests (`OpenFont`, list/query text/font) to pluggable font backends and screen-specific font realization.
- **Risks/hotspots:**
  - Complex suspend/resume logic with scratch GCs and font refcount manipulation.
  - Alias-resolution loops are bounded (20), but alias chains remain a correctness/perf concern.
  - Multiple global cache pointers (`patternCache`, `fontPatternCache`) are easy to misread/maintain.
  - Frequent manual allocation/cleanup paths.
- **Study notes:** Follow `OpenFont -> doOpenFont`, `ListFonts -> doListFontsAndAliases`, and `StartListFontsWithInfo -> doListFontsWithInfo`; verify sleep-path invariants (resource lifetime, GC/font refs).

---

## `sources/graphics/xserver/dix/dixutils.c`

- **Purpose:** Shared DIX utilities: timestamp conversion/comparison, resource lookup wrappers, save-set management, block/wakeup handler registry, work queue, sleeping client queue, and callback manager.
- **Important symbols/config:**
  - Time helpers: `CompareTimeStamps`, `ClientTimeToServerTime`.
  - Lookup wrappers: `dixLookupDrawable`, `dixLookupWindow`, `dixLookupGC`, `dixLookupFontable`, `dixLookupClient`.
  - Event loop extension points: `RegisterBlockAndWakeupHandlers`, `BlockHandler`, `WakeupHandler`.
  - Deferred execution: `QueueWorkProc`, `ProcessWorkQueue`, `ProcessWorkQueueZombies`.
  - Client sleep API: `ClientSleep`, `ClientSignal`, `ClientWakeup`, `ClientIsAsleep`.
  - Callback manager: `AddCallback`, `CallCallbacks` path (`_CallCallbacks`), deletion-safe callback list handling.
  - GL coordination global: `lastGLContext`.
- **Dependencies:** DIX resource/XACE hooks, screen block/wakeup hooks, global client/screen arrays.
- **Integration role:** Foundational runtime infrastructure used by dispatch, font subsystem, and other server modules for async/reentrant-safe behavior.
- **Risks/hotspots:**
  - Global mutable queues/lists require strict reentrancy discipline.
  - Deferred-deletion logic (`inHandler`, `deleted` flags) is subtle and error-prone.
  - Sleep/work queue interactions can hide lifetime bugs if closures capture stale objects.
- **Study notes:** Build a mental model of three control planes: OS wait cycle (block/wakeup), deferred work queue, and sleeping-client resumption; many higher-level modules rely on this exact behavior.

