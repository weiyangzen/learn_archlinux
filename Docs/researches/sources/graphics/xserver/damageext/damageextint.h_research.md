# Research: sources/graphics/xserver/damageext/damageextint.h

Source group: `group-022338-a7b52372f6b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/damageext/damageext.c`

**Purpose**
Implements the Xorg Damage extension server-side request/event machinery: client version negotiation, damage object lifecycle, reporting, subtraction, and optional Xinerama/PanoramiX behavior.

**Important symbols and configuration**
- Global extension state:
  - `DamageReqCode`, `DamageEventBase`: protocol opcode/event base from `AddExtension`.
  - `DamageExtType`: resource type for `DamageExtRec`.
  - `DamageClientPrivateKeyRec`: per-client private data (`DamageClientRec`).
- Core structs used:
  - `DamageExtRec` (from `damageextint.h`): binds protocol resource ID to `DamagePtr`, `DrawablePtr`, client, report level.
  - `DamageClientRec`: negotiated version + `critical` counter.
- Request handlers:
  - `ProcDamageQueryVersion`, `ProcDamageCreate`, `ProcDamageDestroy`, `ProcDamageSubtract`, `ProcDamageAdd`.
  - Swapped-endian counterparts `SProc*`.
  - Dispatch/version gating via `version_requests[]` and `ProcDamageDispatch`/`SProcDamageDispatch`.
- Reporting path:
  - `DamageExtReport` (Damage callback) -> `DamageExtNotify` (emits `xDamageNotifyEvent`).
  - `DamageExtRegister` sets `DamageSetReportAfterOp(TRUE)` and does optional initial report.
- Resource teardown:
  - `DamageExtDestroy` (Damage callback) and `FreeDamageExt` (resource free function).
- Critical output behavior:
  - `DamageExtSetCritical` and `DamageNoteCritical` interact with scheduling (`SetCriticalOutputPending`, `smart_priority`).
- `#ifdef PANORAMIX` path:
  - `PanoramiXDamageCreate`, `PanoramiXDamageReport`, `PanoramiXDamageInit/Reset`.
  - Extra resource type `XRT_DAMAGE`; wraps per-screen damages into protocol-facing damage.

**Dependencies**
- Internal X server subsystems: DIX resource lookup, drawable/window structs, region ops, extension registry, event writing, byte swapping.
- Damage core API: `DamageCreate/Register/Destroy/ReportDamage/Subtract/Empty/DamageRegion`.
- Xfixes/region verification macros (`VERIFY_REGION*`).
- Optional PanoramiX/Xinerama symbols and screen aggregation logic.

**Integration role**
Acts as the bridge between protocol requests (`damageproto`) and the underlying damage tracking engine. It converts internal region mutations into protocol events and enforces per-client protocol-version request availability.

**Risks / sharp edges**
- `DamageExtCreate`: on `AddResource` failure, created `DamagePtr` is not explicitly destroyed before returning `NULL` (possible leak path unless externally reclaimed).
- `DamageExtRegister` casts drawable to `WindowPtr` when `report==TRUE`; current caller ensures this (`type==DRAWABLE_WINDOW`), but this is a fragile contract.
- Region translation in several paths (especially PanoramiX/root windows) is correctness-sensitive; coordinate mistakes would produce wrong client-visible rectangles.
- Version gating relies on client querying version first; default major version behavior is controlled indirectly by `version_requests[0]`.

**Study notes**
Trace call graph in this order:
1. `DamageExtensionInit` (registration/setup),
2. `ProcDamageCreate` -> `doDamageCreate` -> `DamageExtCreate`,
3. Damage callback flow `DamageExtReport`/`DamageExtNotify`,
4. Client repair flow `ProcDamageSubtract`,
5. PanoramiX override of `X_DamageCreate` when enabled.

---

### `sources/graphics/xserver/damageext/damageext.h`

**Purpose**
Public extension entry-point declaration for this module.

**Important symbols and configuration**
- Declares only:
  - `DamageExtensionInit(void);`

**Dependencies**
- Optional config include `dix-config.h`.
- Include guard `_DAMAGEEXT_H_`.

**Integration role**
Used by higher-level server initialization code to call Damage extension registration without exposing internal implementation details.

**Risks**
- Minimal; effectively a stable narrow API surface.

**Study notes**
This header is intentionally thin; internal consumers should use `damageextint.h` instead.

---

### `sources/graphics/xserver/damageext/damageextint.h`

**Purpose**
Internal interface/types for the Damage extension implementation (`damageext.c`), including per-client/per-resource state and verification helpers.

**Important symbols and configuration**
- `DamageClientRec`:
  - `major_version`, `minor_version`, `critical`.
- `GetDamageClient(pClient)` macro:
  - fetches client private via `DamageClientPrivateKey`.
- `DamageExtRec`:
  - protocol resource wrapper around `DamagePtr`, drawable/client IDs, report level.
- `VERIFY_DAMAGEEXT(...)` macro:
  - standardized resource lookup and early return on error.
- Internal function declarations:
  - `DamageExtSetCritical`, `PanoramiXDamageInit`, `PanoramiXDamageReset`.

**Dependencies**
- Heavy internal X server headers: DIX structs, extension state, window/screen internals, damage API, xfixes, selection/os/misc layers.
- Protocol headers: `Xproto`, `damageproto`.

**Integration role**
Defines the internal contract between protocol handler code and other server subsystems; centralizes private state layout and lookup macros used throughout `damageext.c`.

**Risks**
- Macro-based lookup/error flow (`VERIFY_DAMAGEEXT`) can hide control flow and complicate refactoring/debugging.
- Tight coupling to many server internals increases blast radius of structural changes.

**Study notes**
Understand this header before reading handlers; it defines the two key state objects (`DamageClientRec`, `DamageExtRec`) that explain most control flow in `damageext.c`.

---

### `sources/graphics/xserver/damageext/meson.build`

**Purpose**
Build system definition for compiling the Damage extension module as a static library.

**Important symbols and configuration**
- `srcs_damageext = ['damageext.c']`
- `libxserver_damageext = static_library('libxserver_damageext', ...)`
  - Uses `include_directories: inc`
  - Uses shared dependency bundle `common_dep`.

**Dependencies**
- Meson build environment; inherited include paths and dependency objects from parent build scripts.

**Integration role**
Packages the extension implementation into `libxserver_damageext` for linkage into the X server build.

**Risks**
- If additional source files are added later and not listed here, features may compile out silently.
- Static-library linkage order can matter in larger builds, depending on parent Meson targets.

**Study notes**
Cross-check parent Meson files to see where `libxserver_damageext` is linked and whether `PANORAMIX` build options alter compile definitions.

