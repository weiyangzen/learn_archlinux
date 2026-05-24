# Research: sources/graphics/xserver/Xext/sleepuntil.h

Source group: `group-022330-841adb925f08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/Xext/shape.c`
- **Purpose:** Implements the X Shape extension server-side protocol (query/version, set/modify/query shapes, event subscription, event delivery).
- **Important symbols/config:** `RegionOperate()` is the core mutator; `CreateBoundingShape()`/`CreateClipShape()` build default regions; `SendShapeNotify()` emits `xShapeNotifyEvent`; `ShapeExtensionInit()` registers request/event handlers and resource types (`ClientType`, `ShapeEventType`).
- **Dependencies:** X server DIX resource/window APIs, region ops (`RegionUnion/Intersect/Subtract/Translate`), screen hook `SetShape`, SHAPE protocol structs, optional `PANORAMIX`.
- **Integration role:** Updates per-window optional shapes (`boundingShape`, `clipShape`, `inputShape`), notifies listeners, and exposes exported helpers used by Xfixes.
- **Risks:** Many shape ops mutate/shared region state; correctness depends on careful ownership/destruction of `RegionPtr`. Event-list resource cleanup is manual and easy to regress.
- **Study notes:** Note spec-driven behavior when source is `None` (shape removal, notify only on actual modification), and per-client event subscription lifecycle (`ProcShapeSelectInput` + resource delete callbacks).

### `sources/graphics/xserver/Xext/shm.c`
- **Purpose:** Implements MIT-SHM extension: attach/detach shared segments, shm image transfer (`PutImage`/`GetImage`), and shared pixmap creation.
- **Important symbols/config:** `ShmDescRec` list `Shmsegs`; validation macros `VERIFY_SHMSEG/VERIFY_SHMPTR/VERIFY_SHMSIZE`; `ProcShmDispatch()` gates most ops to `client->local`; optional `SHM_FD_PASSING` (`AttachFd`, `CreateSegment`).
- **Dependencies:** SysV SHM (`shmget/shmat/shmctl`), `mmap`/FD passing, X server drawable/GC/pixmap APIs, XACE (`XaceCensorImage`, resource access hook), optional PANORAMIX/Xinerama.
- **Integration role:** Hooks per-screen SHM funcs (`ShmRegisterFuncs`), wraps `DestroyPixmap` to detach segment refs, sends completion events, and provides shared-pixmap fast paths when backend supports it.
- **Risks:** Security-sensitive memory sharing: permission checks (`shm_access`) and local-client restriction are critical. Integer/size overflow checks are present but this path remains high-risk. FD-backed segments handle truncation via busfault callback.
- **Study notes:** Compare fast-path `PutImage` conditions vs fallback `doShmPutImage()`. `ProcShmGetImage()` window path includes visibility constraints and censorship for untrusted reads.

### `sources/graphics/xserver/Xext/shmint.h`
- **Purpose:** Internal MIT-SHM header exposing extension-private types and registration hooks.
- **Important symbols/config:** `ShmFuncs` callback table (`CreatePixmap`, `PutImage`), `ShmDescRec` descriptor, `SHM_FD_PASSING` compile switch via `XTRANS_SEND_FDS`.
- **Dependencies:** SHM protocol headers and core X server screen/pixmap/GC types.
- **Integration role:** Contract between `shm.c` and DDX/backends for shm pixmap creation and segment tracking.
- **Risks:** ABI/struct layout sensitivity; conditional fields under `SHM_FD_PASSING` must stay consistent with implementation.
- **Study notes:** `SHMDESC_IS_FD()` abstracts SysV vs fd-backed segments and is used heavily in teardown logic.

### `sources/graphics/xserver/Xext/sleepuntil.c`
- **Purpose:** Provides timed client suspension/resume (`ClientSleepUntil`) using server block/wakeup handlers.
- **Important symbols/config:** `SertafiedRec` queue (`pPending`) ordered by `TimeStamp`; resource type `SertafiedResType`; handlers `SertafiedBlockHandler`/`SertafiedWakeupHandler`.
- **Dependencies:** DIX client/resource APIs (`IgnoreClient`, `AttendClient`, `FakeClientID`, `FreeResource`), server timing (`GetTimeInMillis`, `CompareTimeStamps`), wait-delay control.
- **Integration role:** Generic scheduling primitive used to defer client processing until a target timestamp.
- **Risks:** Timing wraparound handling (`months` rollover) is subtle. Resource cleanup correctness is essential to avoid stuck ignored clients.
- **Study notes:** Wake path is resource-driven: deleting the sleep resource triggers notify callback and list unlink.

### `sources/graphics/xserver/Xext/sleepuntil.h`
- **Purpose:** Public declaration for `ClientSleepUntil`.
- **Important symbols/config:** Function signature includes optional callback and closure invoked on wake.
- **Dependencies:** `dix.h` types (`ClientPtr`, `TimeStamp`).
- **Integration role:** Minimal API boundary for other server modules needing delayed client wakeups.
- **Risks:** None in header itself; behavior depends on `sleepuntil.c` implementation.
- **Study notes:** Caller can pass `NULL` callback to default to `AttendClient`.

### `sources/graphics/xserver/Xext/sync.c`
- **Purpose:** Full X Sync extension implementation: counters, awaits, alarms, fences, system counters, events, and protocol dispatch/swapping.
- **Important symbols/config:** Resource types `RTCounter/RTAwait/RTAlarm/RTFence`; trigger plumbing (`SyncInitTrigger`, `SyncAddTriggerToSyncObject`, `SyncDeleteTriggerFromSyncObject`); event senders; system counters (`SERVERTIME`, `IDLETIME`).
- **Dependencies:** `syncsrv.h`/`syncsdk.h`/`misync*`, DIX resources/clients, block-wakeup handlers, input idle-time hooks, optional `HAVE_XSHMFENCE`.
- **Integration role:** Central synchronization substrate for X clients and other server components; initializes per-screen `miSyncSetup`, publishes extension requests/errors/events, and provides exported fence/system-counter helpers.
- **Risks:** High complexity and lifecycle coupling (triggers can fire while iterating and free resources). Overflow/relative-value math and edge-trigger semantics are correctness-critical. System counter handler registration/unregistration must remain balanced.
- **Study notes:** Read in layers: trigger truth functions, alarm state machine (`delta`, transitions), await unblock/event batching, then system counter bracket optimization (`SyncComputeBracketValues`) and idletime wake logic.

### `sources/graphics/xserver/Xext/syncsdk.h`
- **Purpose:** Small SDK-style header for other modules to interact with Sync fences/objects.
- **Important symbols/config:** `SyncVerifyFence()`, `SyncCreate()`, helper macros `VERIFY_SYNC_FENCE` and `VERIFY_SYNC_FENCE_OR_NONE`.
- **Dependencies:** `misync.h` plus DIX core types.
- **Integration role:** Provides safe lookup helpers and shared creation entrypoints outside `sync.c`.
- **Risks:** Macro-based early-return patterns require callers to respect control-flow assumptions.
- **Study notes:** Intended for internal module consumers, not wire-protocol handling.

### `sources/graphics/xserver/Xext/syncsrv.h`
- **Purpose:** Internal server header for Sync extension data structures and exported service APIs.
- **Important symbols/config:** `SyncCounterType`, `SysCounterInfo`, `SyncAlarm`, `SyncAwait*`, system counter callbacks (`QueryValue`, `BracketValues`).
- **Dependencies:** list utilities, `misync` structures, device/drawable/client types.
- **Integration role:** Defines cross-file contract between `sync.c` and other server subsystems (system counters, fences, trigger registration).
- **Risks:** Structure contracts are tightly coupled to runtime resource/free logic in `sync.c`.
- **Study notes:** Useful map for understanding object ownership and who registers trigger callbacks.

### `sources/graphics/xserver/Xext/vidmode.c`
- **Purpose:** XF86VidMode extension implementation (legacy mode management, monitor timings, viewport, gamma/gamma ramp, permissions).
- **Important symbols/config:** Compiled under `XF86VIDMODE`; per-client protocol version private (`VidModePrivRec`) for old/new request translation; screen-private `VidModeRec` callbacks do actual driver work.
- **Dependencies:** XF86VidMode protocol structs, screen/driver hooks via `VidModePtr`, extension framework, byte-swap handlers, optional local-client policy (`VidModeAllowNonLocal`).
- **Integration role:** Thin protocol layer over driver-provided mode/gamma operations; enforces validation and access policy before invoking DDX callbacks.
- **Risks:** Hardware-affecting operations are permission-sensitive; local/non-local gating is critical. Legacy compatibility paths (`major < 2`) add complexity and parsing/swap risk.
- **Study notes:** `MODEMATCH` and modeline validation paths are central; many requests ignore legacy “privates” payload intentionally for compatibility.

### `sources/graphics/xserver/Xext/xace.c`
- **Purpose:** Core XACE hook dispatcher and image-censor helper for security policy integration.
- **Important symbols/config:** Global hook table `XaceHooks[]`; hook wrappers (`XaceHook*`) that call registered callbacks; `XaceHookDispatch()` can deny extension dispatch; `XaceCensorImage()` redacts non-visible regions.
- **Dependencies:** Callback framework, drawable/region/gc/pixmap utilities, extension registry, client fd/local helpers.
- **Integration role:** Security mediation layer used across server paths (including MIT-SHM `GetImage` censorship and resource/device/client access checks).
- **Risks:** Security-critical fail-open/deny behavior; callback ordering and status propagation must be correct. `XaceCensorImage()` has fail-safe full-buffer wipe on internal failure, which protects confidentiality but can affect output.
- **Study notes:** `XaceHookIsSet()` is a cheap feature probe; `XaceCensorImage()` region math converts obscured areas into fill rects on a scratch pixmap backed by the output buffer.

