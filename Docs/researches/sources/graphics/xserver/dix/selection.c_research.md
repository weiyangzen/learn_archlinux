# Research: sources/graphics/xserver/dix/selection.c

Source group: `group-022345-fb460e1a72fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/xserver/dix/ptrveloc.c`
- **Purpose:** Implements the “predictable” pointer acceleration pipeline: velocity estimation from motion history, pluggable acceleration profiles, optional softening, and constant/adaptive deceleration.
- **Important symbols/config:** `DeviceVelocityRec`, `PredictableAccelSchemeRec`, `InitVelocityData`, `ProcessVelocityData2D`, `ComputeAcceleration`, `SetAccelerationProfile`, `acceleratePointerPredictable`; XI properties `ACCEL_PROP_PROFILE_NUMBER`, `ACCEL_PROP_CONSTANT_DECELERATION`, `ACCEL_PROP_ADAPTIVE_DECELERATION`, `ACCEL_PROP_VELOCITY_SCALING`.
- **Dependencies:** X input property system (`XI*Property*`), valuator masks, device acceleration hooks (`dev->valuator->accelScheme`), math (`atan2`, `pow`, `sqrt`), and pointer feed controls (`dev->ptrfeed->ctrl` threshold/num/den).
- **Integration role:** Core runtime path for pointer motion scaling; exposes runtime tunables via XI device properties; supports both modern “predictable” and lightweight legacy behavior (`acceleratePointerLightweight`).
- **Risks/edge cases:** Heuristic velocity estimation is sensitive to timing and direction changes; tracker reset/time wrap can zero velocity and suppress smoothing; profile/property mismatch can return `BadValue`; behavior heavily depends on `ptrfeed` control values and profile semantics.
- **Study notes:** Follow flow `acceleratePointerPredictable -> ProcessVelocityData2D -> QueryTrackers -> ComputeAcceleration`; compare profile formulas (`Classic`, `Power`, `SmoothLinear`, `SmoothLimited`) and how `min_acceleration`/`const_acceleration` interact.

### FILE: `sources/graphics/xserver/dix/region.c`
- **Purpose:** Region algebra engine for X server geometry using y-x-banded rectangle representation; supports creation, normalization, append, union machinery, and validation/coalescing.
- **Important symbols/config:** `RegionRec`/`RegDataRec`, macros (`RECTALLOC`, `NEWRECT`, `Coalesce`), `RegionRectAlloc`, `RegionOp`, `RegionCoalesce`, `RegionValidate`, `RegionAppend`, `RegionFromRects`.
- **Dependencies:** `regionstr.h` APIs/macros, `pixman_region_*` init/fini static pointers, X protocol rectangle types, memory ops (`realloc`, `reallocarray`, `memmove`).
- **Integration role:** Foundational primitive used throughout rendering/exposure/input clipping paths; `RegionOp` is the generic kernel reused by set operations.
- **Risks/edge cases:** Heavy macro-based memory control is fragile; broken-region propagation (`RegionBreak`) must be handled by callers; `RegionAppend` can intentionally leave non-banded intermediate state requiring mandatory `RegionValidate`.
- **Study notes:** Focus on invariants: sorted by `(y1,x1)`, no touching boxes within a band, optional vertical coalescing; `RegionValidate` is the key recovery path from arbitrary rect lists.

### FILE: `sources/graphics/xserver/dix/registry.c`
- **Purpose:** Name registry for protocol requests/events/errors and resource type names, primarily for diagnostics/introspection.
- **Important symbols/config:** compile guards `X_REGISTRY_REQUEST` / `X_REGISTRY_RESOURCE`; parser constants (`FILENAME`, record tags `R/V/E`); lookup APIs (`LookupRequestName`, `LookupMajorName`, `LookupEventName`, `LookupErrorName`, `LookupResourceName`); lifecycle (`dixResetRegistry`, `dixFreeRegistry`, `dixCloseRegistry`).
- **Dependencies:** extension metadata (`ExtensionEntry`, `GetExtensionEntry`), resource type mask (`TypeMask`), server logging, protocol names file at `SERVER_MISC_CONFIG_PATH/protocol.txt`.
- **Integration role:** Populates human-readable names for core and extension opcodes/resources; called during extension registration and server init/reset.
- **Risks/edge cases:** Parser is strict and silently skips invalid lines with warning; dynamic table growth failures call `dixResetRegistry` from `double_size` path; behavior depends on optional compile flags and presence/format of `protocol.txt`.
- **Study notes:** Track how core names are preloaded via synthetic `ExtensionEntry { .name = "X11" }`; extension registration re-scans file and maps offsets to `base/eventBase/errorBase`.

### FILE: `sources/graphics/xserver/dix/resource.c`
- **Purpose:** Central XID resource manager: type/class registration, per-client hash tables, add/lookup/free paths, fake ID allocation, and resource size/subresource accounting hooks.
- **Important symbols/config:** `ResourceRec`, `ClientResourceRec`, `resourceTypes[]`, predefined types (`X11_RESTYPE_*`), `CreateNewResourceType/Class`, `AddResource`, `FreeResource`, `dixLookupResourceByType/Class`, `FakeClientID`, `GetXIDRange`, `TypeMask`.
- **Dependencies:** many DIX subsystems (windows/pixmaps/gc/fonts/cursors/colormaps/grabs), XACE access hooks, optional DTrace probes, registry naming, client/global tables (`clients`, `LimitClients`).
- **Integration role:** Core ownership/lifetime authority for almost all server objects; lookup paths enforce access control; deletion callbacks drive subsystem teardown.
- **Risks/edge cases:** Mutation during iteration is explicitly supported but tricky; hash rebuild preserves insertion order for DDX assumptions; exhaustion path in `FakeClientID` can mark client exception/fatal for server client; accounting hooks must avoid recursion/invalid refs.
- **Study notes:** Understand separation of **resource type bits** vs **class bits** (`TypeMask`, `lastResourceClass`), and why lookups return type-specific errors; review callback `ResourceStateCallback` for observability hooks.

### FILE: `sources/graphics/xserver/dix/selection.c`
- **Purpose:** Implements X11 selection ownership and conversion request routing, including callbacks for policy/bridging.
- **Important symbols/config:** global list `CurrentSelections`; APIs `dixLookupSelection`, `dixSetSelectionOwner`, `ProcSetSelectionOwner`, `ProcGetSelectionOwner`, `ProcConvertSelection`; callbacks `SelectionCallback`, `SelectionBridgeCallback`.
- **Dependencies:** window lookup/access checks, atom validation, timestamp comparison (`CompareTimeStamps`), event delivery (`WriteEventsToClient`), XACE selection access hook.
- **Integration role:** Server-global clipboard/selection control point; routes `SelectionRequest`, `SelectionClear`, `SelectionNotify` events between requestor and owner.
- **Risks/edge cases:** Lookup can allocate new selection objects on demand; stale owner window/client is cleaned on window/client teardown; time ordering strictly gates ownership changes and future timestamps are ignored.
- **Study notes:** Conversion flow fallback is important: if no valid owner path, requestor gets `SelectionNotify` with `property=None`; bridge callback path activates only for `serverClient`-owned selections.

### FILE: `sources/graphics/xserver/dix/stubmain.c`
- **Purpose:** Minimal default entry point that delegates to `dix_main`.
- **Important symbols/config:** `main(argc, argv, envp)` and external `dix_main`.
- **Dependencies:** none beyond linker-provided `dix_main` implementation from server core/DDX build.
- **Integration role:** Allows DDXs/platform targets to override `main` while providing a default.
- **Risks/edge cases:** None in logic; correctness is build/link integration.
- **Study notes:** Useful as build plumbing marker, not behaviorally complex.

### FILE: `sources/graphics/xserver/dix/swaprep.c`
- **Purpose:** Byte-order conversion for replies/events/connection setup when serving clients with opposite endianness.
- **Important symbols/config:** bulk helpers `Swap32Write`, `CopySwap32Write`, `CopySwap16Write`; many `S*Reply` and `S*Event` functions; setup swappers `SwapConnSetupInfo`, `WriteSConnectionInfo`; fallback `ReplyNotSwappd`.
- **Dependencies:** protocol structs from `Xproto.h`, swap macros (`swapl`, `swaps`, `cpswap*`), client write path `WriteToClient`, mapping tables in `tables.c`.
- **Integration role:** Critical compatibility layer for mixed-endian clients; called via `ReplySwapVector`/`EventSwapVector` dispatch.
- **Risks/edge cases:** Incorrect struct-field swapping causes protocol corruption; some paths mutate buffers in place while others copy; `ReplyNotSwappd` fatals if incorrectly dispatched.
- **Study notes:** Study with `tables.c` to see which opcodes/events use which swapper; connection setup swapping (`roots/depths/visuals`) is high-impact and easy to break.

### FILE: `sources/graphics/xserver/dix/swapreq.c`
- **Purpose:** Byte-order conversion for incoming client requests before dispatching to normal `ProcVector`.
- **Important symbols/config:** generic helpers `SwapLongs`, `SwapShorts`; per-request `SProc*` handlers; uses `SwapRestL/SwapRestS` and request size guards.
- **Dependencies:** request structs (`Xproto.h`/`Xprotostr.h`), dispatch vectors (`ProcVector`), event swap vector for `SendEvent`, request parsing macros (`REQUEST_*`).
- **Integration role:** Front door for swapped clients; validates and canonicalizes request payloads so core handlers can stay endian-agnostic.
- **Risks/edge cases:** Must match each request layout exactly; malformed or unsupported event payloads in `SProcSendEvent` return `BadValue`; variable-length payload swapping (properties/colors/etc.) is error-prone.
- **Study notes:** Pair each `SProc*` with corresponding opcode entry in `SwappedProcVector` (`tables.c`) to verify coverage.

### FILE: `sources/graphics/xserver/dix/tables.c`
- **Purpose:** Central dispatch tables wiring opcodes/events/replies to normal vs swapped handlers.
- **Important symbols/config:** `InitialVector`, `ProcVector[256]`, `SwappedProcVector[256]`, `EventSwapVector[MAXEVENTS]`, `ReplySwapVector[256]`.
- **Dependencies:** request handlers (`Proc*`, `SProc*`), swap/event functions from `swaprep.c`/`swapreq.c`, extension/event constants.
- **Integration role:** Dispatch contract for protocol execution; any new core opcode/reply/event must be mapped here (and in swapped path).
- **Risks/edge cases:** Table misalignment causes wrong handler invocation; many entries are `ProcBadRequest`/`ReplyNotSwappd`, so missing updates can become runtime protocol errors or fatal swap path.
- **Study notes:** Use as the authoritative matrix for “what opcode uses which parser/swapper”; especially useful when auditing endian bugs.

### FILE: `sources/graphics/xserver/dix/touch.c`
- **Purpose:** Server-side touch tracking and delivery: DDX touch IDs to client touch IDs, listener/grab ownership, pointer emulation, and touch history replay for ownership transitions.
- **Important symbols/config:** globals `touchEmulatePointer`, `TOUCH_HISTORY_SIZE`; key APIs `TouchFindByDDXID`, `TouchBeginDDXTouch`, `TouchBeginTouch`, `TouchSetupListeners`, `TouchAcceptReject`, `TouchEmitTouchEnd`, `TouchListenerGone`.
- **Dependencies:** input/event subsystems (`eventstr`, `exevents`, `mieqProcessDeviceEvent`), grabs (`dixgrabs`), sprite/window tracing, XI2 masks and touch ownership events.
- **Integration role:** Core XI2 touch arbitration layer between raw device events and per-client delivery semantics; coordinates grabs, ownership, replay, and emulated pointer behavior.
- **Risks/edge cases:** Dynamic queue/touch growth can fail; history overflow is only clamped with debug message; listener lists are mutable and ownership transitions are complex; several `FIXME` comments indicate known incomplete paths (e.g., pointer-grab removal/replay subtleties).
- **Study notes:** Follow lifecycle in two planes: DDX touch (`dev->last.touches`) and protocol touch (`dev->touch->touches`); then study listener state transitions and how replay is used when ownership changes.

