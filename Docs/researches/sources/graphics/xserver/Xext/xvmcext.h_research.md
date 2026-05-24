# Research: sources/graphics/xserver/Xext/xvmcext.h

Source group: `group-022332-1bbb65859629`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/Xext/xvmain.c`

**Purpose**
- Device-independent core of the XVideo (Xv) server extension.
- Initializes extension globals/resource types, installs screen hooks, mediates port/video operations, and emits Xv events (`VideoNotify`, `PortNotify`).

**Important Symbols / Configuration**
- Extension lifecycle/state: `XvExtensionGeneration`, `XvScreenGeneration`, `XvResourceGeneration`, `XvReqCode`, `XvEventBase`, `XvErrorBase`.
- Resource types: `XvRTPort`, `XvRTEncoding`, `XvRTGrab`, `XvRTVideoNotify`, `XvRTVideoNotifyList`, `XvRTPortNotify`.
- Screen private key: `XvScreenKeyRec` (`XvScreenKey`) storing wrapped callbacks.
- Wrappers/hooks: `XvScreenInit`, `XvCloseScreen`, `XvDestroyPixmap`, `XvDestroyWindow`.
- Request-side DI entry points: `XvdiPutVideo/GetVideo/PutStill/GetStill/PutImage`, `XvdiGrabPort/UngrabPort`, `XvdiStopVideo`, `XvdiSetPortAttribute/GetPortAttribute`, `XvdiMatchPort`.
- Event/byte-order helpers: `WriteSwappedVideoNotifyEvent`, `WriteSwappedPortNotifyEvent`.
- Safety macro: `CHECK_SIZE` rejects zero dimensions and values >32767.

**Dependencies**
- X server DIX internals: private keys, resources, extension registration, event writing, GC/scratch GC, drawables/regions.
- Xv protocol/types: `<X11/extensions/Xv.h>`, `<X11/extensions/Xvproto.h>`, local `xvdix.h`, `xvdisp.h`.
- Optional PANORAMIX/Xinerama callback path (`XineramaRegisterConnectionBlockCallback`).

**Integration Role**
- Bridges protocol handling and DDX adaptor callbacks (`ddPutVideo`, `ddGetVideo`, `ddStopVideo`, attribute accessors).
- Maintains per-port runtime state (`pDraw`, `client`, `time`, grab ownership) and client notification lists via fake client resources.
- Ensures cleanup/preemption behavior when drawables are destroyed or replaced.

**Risks / Edge Cases**
- Notify-list handling is manual linked-list/resource bookkeeping; subtle leak/stale-pointer risks if resource registration fails mid-path.
- Some destroy handlers intentionally only null `client` pointers (not full stop/teardown), so behavior depends on other cleanup paths.
- `XvdiStopVideo` sends `XvStopped` even if port wasn’t active for that drawable (intentional historical behavior; may surprise callers).
- Concurrency assumptions are single-threaded X server style; not safe for parallel mutation without broader server guarantees.

**Study Notes**
- Understand fake-resource pattern (`FakeClientID` + `AddResource`) for auto-nulling client refs on disconnect.
- Trace state transitions around preemption: old drawable notify (`XvPreempted`) → DDX op → started notify (`XvStarted`).
- Review wrapper prologue/epilogue macros: classic Xorg screen-function interception pattern.
- `XvFillColorKey` is a utility path for key-color region fills using scratch GC and `PolyFillRect`.

---

### `sources/graphics/xserver/Xext/xvmc.c`

**Purpose**
- Implements XvMC extension server side: protocol dispatch for motion-comp/video decode contexts, surfaces, subpictures, and direct-rendering info.
- Owns XvMC resource lifecycle and adaptor routing per screen.

**Important Symbols / Configuration**
- Globals: `XvMCReqCode`, `XvMCEventBase`, `XvMCInUse`.
- Screen private: `XvMCScreenRec` (`num_adaptors`, adaptor table, close hook, DR driver metadata/version).
- Resource types: `XvMCRTContext`, `XvMCRTSurface`, `XvMCRTSubpicture`.
- Dispatch vector: `ProcXvMCVector[xvmcNumRequest]`; entry dispatcher `ProcXvMCDispatch`.
- Major request handlers:
  - Query/enum: `ProcXvMCQueryVersion`, `ProcXvMCListSurfaceTypes`, `ProcXvMCListSubpictureTypes`, `ProcXvMCGetDRInfo`.
  - lifecycle: `ProcXvMCCreate/DestroyContext`, `ProcXvMCCreate/DestroySurface`, `ProcXvMCCreate/DestroySubpicture`.
- Cleanup callbacks:
  - `XvMCDestroyContextRes` decrements `refcnt`, destroys only at zero.
  - Surface/subpicture destroyers free child, then decrement parent context.
- Optional `HAS_XVMCSHM`: shared-memory locality probe in `ProcXvMCGetDRInfo`.

**Dependencies**
- X server core DIX/resource/extension APIs and request validation macros.
- Xv/XvMC protocol headers: `XvMC.h`, `XvMCproto.h`, `Xvproto.h`.
- Local interface contract: `xvmcext.h` (adaptor callbacks and structs).
- Optional SysV SHM APIs (`shmat`, `shmdt`) when enabled.

**Integration Role**
- Sits between protocol clients and driver/DDX-specific XvMC adaptor callbacks (`CreateContext/Surface/Subpicture`, destroys).
- Maps Xv ports to matching XvMC adaptors per screen and validates compatibility (surface type, subpicture image IDs, size limits).
- Registers extension error mappings for bad context/surface/subpicture IDs.

**Risks / Edge Cases**
- `SProcXvMCDispatch` returns `BadImplementation`: swapped-endian/non-local client support is intentionally absent.
- Correctness depends on driver/adaptor-provided tables; mismatches can trigger `BadMatch`/`BadImplementation`.
- Manual resource + heap ownership requires strict ordering; failures after allocations rely on explicit frees.
- SHM locality test trusts provided key and pattern semantics; guarded by compile-time flag.

**Study Notes**
- Focus on reference-count relationship: context owns surfaces/subpictures transitively via resource teardown.
- Follow adaptor resolution chain: `port -> screen -> screen private adaptors -> matched xv_adaptor`.
- `GetDRInfo` reply length fields are in 4-byte units during protocol framing, then shifted for byte writes.

---

### `sources/graphics/xserver/Xext/xvmcext.h`

**Purpose**
- Public/internal interface header defining XvMC server-side data structures and adaptor callback ABI used by `xvmc.c` and DDX drivers.

**Important Symbols / Configuration**
- Capability/format structs: `XvMCImageIDList`, `XvMCSurfaceInfoRec`.
- Runtime objects:
  - `XvMCContextRec` (`context_id`, dimensions, flags, `refcnt`, private pointers).
  - `XvMCSurfaceRec` (links to context).
  - `XvMCSubpictureRec` (palette/component metadata + context link).
- Driver callback typedefs:
  - Create/destroy for context, surface, subpicture; create returns private data buffer (`num_priv`, `CARD32 **priv`).
- Adaptor contract: `XvMCAdaptorRec` ties an Xv adaptor to XvMC capabilities and callback table.
- Exported APIs: `XvMCScreenInit`, `XvMCFindXvImage`, `xf86XvMCRegisterDRInfo`.

**Dependencies**
- Xv core types from `<X11/extensions/Xv.h>`.
- X server-side Xv internals via `"xvdix.h"` (for `XvPortPtr`, `XvAdaptorPtr`, `XvImagePtr`, etc.).

**Integration Role**
- Defines the handshake boundary between core extension logic and hardware/driver-specific implementations.
- Enables per-screen registration of XvMC adaptors and DR metadata consumed by protocol handlers.

**Risks / Edge Cases**
- ABI-sensitive layout: changes to structs/callback signatures can break driver modules.
- `void *port_priv/driver_priv` and similar opaque pointers shift safety burden to adaptor implementations.
- `component_order[4]` in subpicture object differs from larger image-format component arrays elsewhere; requires careful translation.

**Study Notes**
- Read this header before `xvmc.c` to understand ownership and callback expectations.
- Verify how `refcnt` is managed across context/surface/subpicture creation/destruction paths in implementation.


