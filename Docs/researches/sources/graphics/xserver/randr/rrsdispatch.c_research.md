# Research: sources/graphics/xserver/randr/rrsdispatch.c

Source group: `group-022518-a8a4394bcdf8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/randr/rrscreen.c`
**Purpose**
- Core RandR screen-management logic: size changes, resource enumeration, event delivery, and RandR 1.0 compatibility paths.
- Implements server-side handlers for `Get/SetScreenSize`, `GetScreenResources`, `GetScreenInfo`, `SetScreenConfig`.

**Important symbols/configuration**
- `RRScreenSizeNotify`, `RRScreenSizeSet`: notify/apply screen size updates.
- `ProcRRGetScreenSizeRange`, `ProcRRSetScreenSize`: protocol handlers with bounds checks.
- `rrGetScreenResources` + `rrGetMultiScreenResources`: serialize CRTCs/outputs/modes (including output-secondary GPU screens).
- `RR10GetData`, `RR10CurrentSizeID`, `ProcRRGetScreenInfo`, `ProcRRSetScreenConfig`: RandR 1.0 emulation over RandR 1.2+ objects.
- Compile-time gates: `RANDR_12_INTERFACE`, `RANDR_10_INTERFACE`.
- Macros `update_totals` / `update_arrays` centralize resource packing.

**Dependencies**
- RandR private state (`rrScrPriv`, `RRCrtc`, `RROutput`, `RRMode`), DIX lookup APIs, event delivery (`WriteToClient`, `WriteEventsToClient`, `DeliverEvents`), pixman transform bounds checks, screen/global connection setup (`ConnectionInfo`).

**Integration role**
- Bridge between driver/backend updates and client-visible protocol state.
- Keeps root window geometry/events and connection-setup metadata synchronized after size/config changes.
- Handles both modern multi-provider/multi-screen resource reporting and legacy 1.0 clients.

**Risks**
- Complex manual buffer sizing/packing (`rep.length`, `extraLen`, name blobs) is error-prone.
- `update_arrays`/`update_totals` macros hide control flow and make invariants harder to audit.
- Legacy 1.0 path assumes `RRFirstOutput()`/single-output-centric behavior; edge cases on unusual topologies.
- Timestamp compatibility uses millisecond comparisons (intentional workaround), but time logic remains subtle.

**Study notes**
- Trace call flow: `RRGetInfo` -> resource builders -> reply packing.
- Compare single-screen vs multi-screen resource responses carefully.
- For behavior changes, verify both RandR 1.2+ and 1.0 compatibility handlers.

---

### `sources/graphics/xserver/randr/rrsdispatch.c`
**Purpose**
- Swapped-endian (`SProc*`) RandR request dispatch and argument byte-swapping.

**Important symbols/configuration**
- One `SProc*` per RandR request family (screen, output, CRTC, provider, monitor, lease).
- `SProcRandrVector[RRNumberRequests]`: opcode-to-handler table; comments track protocol version additions.

**Dependencies**
- X server request macros (`REQUEST_*`), swap helpers (`swapl`, `swaps`, `SwapRestL/S`, `SwapLongs`), primary dispatch vector `ProcRandrVector`.

**Integration role**
- Mandatory compatibility layer for clients with opposite byte order; normal `Proc*` handlers assume host-endian values.
- Performs validation (`REQUEST_SIZE_MATCH`/`AT_LEAST_SIZE`) before forwarding.

**Risks**
- Table/order drift vs protocol opcode definitions can break ABI.
- Incorrect `SwapRest*` usage can mis-parse variable-length payloads.
- Security-sensitive surface: malformed-length and format handling must stay strict.

**Study notes**
- Audit by opcode number against protocol headers when modifying.
- Treat `SProc` changes as lockstep with request struct changes.

---

### `sources/graphics/xserver/randr/rrtransform.c`
**Purpose**
- RandR transform lifecycle and matrix computation (rotation/reflection + client transform + CRTC offset).

**Important symbols/configuration**
- `RRTransformInit/Fini`, `RRTransformSetFilter`, `RRTransformCopy`, `RRTransformEqual`.
- `RRTransformCompute`: builds fixed-point + floating transform/inverse; returns whether result is more than translation.
- `RRTransformRescale`: overflow fallback for fixed-point conversion.

**Dependencies**
- pixman transform APIs (`pixman_transform_*`, `pixman_f_transform_*`), picture filter types (`PictFilterPtr`), fixed-point params (`xFixed`), allocation helper `xallocarray`.

**Integration role**
- Shared math utility used by RandR CRTC configuration paths and bounds calculations.
- Preserves both precise float transforms and protocol-facing fixed transforms.

**Risks**
- Equality uses pointer equality for `filter` (expected interned/shared semantics).
- Overflow path rescales matrix to fit fixed-point; may change effective precision.
- Lifetime discipline required: only `params` owned/freed here.

**Study notes**
- Read alongside CRTC set/transform request handling to understand when inverse matrices are consumed.
- Validate transform class return (`translation-only` vs complex) when debugging rendering/panning issues.

---

### `sources/graphics/xserver/randr/rrtransform.h`
**Purpose**
- Public/internal RandR transform type and API declarations.

**Important symbols/configuration**
- `RRTransformRec`: fixed transform, float transform/inverse, filter + params + source dimensions.
- Exported APIs mirror `rrtransform.c` functions.

**Dependencies**
- RandR protocol types (`Rotation`), render/picture types (`PictTransform`, `PictFilterPtr`, `xFixed`).

**Integration role**
- Contract between RandR core and transform consumers (CRTC/output config code).

**Risks**
- Struct layout is tightly coupled to pixman/picture type definitions; ABI changes require coordinated updates.

**Study notes**
- Use as the canonical ownership guide: callers manage struct lifetime, `RRTransformFini` only releases `params`.

---

### `sources/graphics/xserver/randr/rrxinerama.c`
**Purpose**
- RandR-backed Xinerama compatibility extension implementation.

**Important symbols/configuration**
- Dispatchers: `ProcRRXineramaDispatch` / `SProcRRXineramaDispatch`.
- Query handlers: version/state/screen count/screen size/active/query screens.
- `RRXineramaExtensionInit` gates enabling:
  - disabled if real PanoramiX is active,
  - disabled by `noRRXineramaExtension`,
  - disabled when `screenInfo.numScreens > 1`.
- Fixed screen selection: `RR_XINERAMA_SCREEN 0`.

**Dependencies**
- Xinerama protocol structs (`panoramiXproto.h`), RandR monitor APIs (`RRMonitorMakeList`, `RRMonitorCountList`, `RRGetInfo`), extension registration (`AddExtension`).

**Integration role**
- Presents legacy Xinerama view derived from RandR monitor geometry for old clients/toolkits.

**Risks**
- Intentionally single-protocol-screen only; multi-screen setups get no extension.
- Semantics are compatibility-oriented, not full Xinerama feature parity.
- `GetScreenSize` effectively reports root size, not per-monitor dimensions.

**Study notes**
- If monitor behavior looks wrong in legacy apps, inspect `RRMonitorMakeList(..., TRUE, ...)` output first.
- Keep in mind this is a shim layer; authoritative geometry comes from RandR monitors.

