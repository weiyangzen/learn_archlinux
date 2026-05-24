# Research: sources/gaming/wine/dlls/olecli.dll16/olecli.dll16.spec

Source group: `group-019307-bfe3aea12f65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/olecli.dll16/Makefile.in`
- **Purpose**: Build definition for Wine’s 16-bit `olecli` compatibility DLL (`olecli.dll16`), tied to legacy OLE client APIs.
- **Important configuration**:
  - `MODULE = olecli.dll16`: identifies the produced module.
  - `IMPORTS = gdi32`: links against GDI32, needed by at least `OleIsDcMeta16` (`GetObjectType`).
  - `EXTRADLLFLAGS = -m16 -Wb,--main-module,olecli32.dll`: forces 16-bit build mode and associates this thunk/side module with 32-bit `olecli32.dll`.
  - `SOURCES = olecli.c`: single implementation unit.
- **Dependencies**: Wine build system + 16-bit toolchain path, GDI32 import surface.
- **Integration role**: Thin compatibility layer in Wine’s WOW architecture; likely meant to satisfy old 16-bit app imports while routing/aligning with modern module structure.
- **Risks**:
  - Heavy reliance on stubs in the only source file means runtime behavior is mostly placeholder.
  - Tight coupling to `olecli32.dll` naming/loader expectations.
- **Study notes**: Verify how `--main-module,olecli32.dll` affects export forwarding/thunk behavior in Wine’s 16/32-bit bridge.

## `sources/gaming/wine/dlls/olecli.dll16/olecli.c`
- **Purpose**: Partial 16-bit OLE client DLL implementation; currently mostly stubs returning success.
- **Important symbols**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(ole)`: debug channel for logging.
  - `OLEOBJECTVTBL` / `OLEOBJECT16`: local 16-bit-style vtable/object shape for legacy OLE object operations.
  - `static LONG OLE_current_handle`: monotonic pseudo-handle generator for `LHCLIENTDOC`.
  - Implemented exports include `OleRegisterClientDoc16`, `OleSavedClientDoc16`, `OleRenameClientDoc16`, `OleRevokeClientDoc16`, `OleRevertClientDoc16`, `OleEnumObjects16`, `OleCreate(Link)FromClip16`, `OleQuery(Link/Create)FromClip16`, `OleQueryType16`, and `OleIsDcMeta16`.
- **Behavior profile**:
  - Most functions emit `FIXME(...)` and return `OLE_OK`, with no real state/validation.
  - `OleRegisterClientDoc16` increments `OLE_current_handle` and returns it through `hRet`.
  - `OleIsDcMeta16` is the only non-stub-like function; checks `GetObjectType(HDC_32(hdc)) == OBJ_METADC`.
- **Dependencies**:
  - Wine 16-bit/WOW headers (`windef16`, `winbase16`, `wownt32.h`, `MapSL`, `HDC_32`).
  - Win32 GDI (`GetObjectType`, `OBJ_METADC`).
  - Local OLE type definitions from `olecli.h`.
- **Integration role**: Export target for 16-bit consumers mapped by spec file; provides ABI presence and minimal behavior for compatibility.
- **Risks**:
  - Returning `OLE_OK` from unimplemented paths can hide unsupported features and cause subtle app misbehavior later.
  - No parameter validation/null checks in many stubs.
  - `OLE_current_handle` is process-global and unsynchronized.
- **Study notes**:
  - Compare each implemented symbol to OLECLI ordinal contract in `.spec`.
  - Track where 16-bit callers expect side effects (registration tables, object lifecycle) that are currently absent.

## `sources/gaming/wine/dlls/olecli.dll16/olecli.dll16.spec`
- **Purpose**: Declares 16-bit export table/ordinals and calling conventions for `olecli.dll16`.
- **Important configuration**:
  - Explicit ordinal mapping (`#1`, `2`, … `954`) with `pascal` signatures and `-ret16` where needed.
  - Small subset mapped to real C implementations (`OleQueryLinkFromClip16`, `OleCreateFromClip16`, `OleRegisterClientDoc16`, `OleIsDcMeta16`, etc.).
  - Majority marked `stub`, including broad object operations (`LE*`, `MF*`, `BM*`, `DIB*`, `GEN*`, error handlers, PB* helpers).
- **Dependencies**:
  - Wine loader/spec machinery for 16-bit modules.
  - Symbol name/ordinal compatibility with historical OLECLI clients.
- **Integration role**: ABI contract surface; allows legacy binaries to resolve imports even when functionality is stubbed.
- **Risks**:
  - Large stub surface means high chance of “loads fine, fails at runtime semantics.”
  - Signature mismatch risk if `pascal`/arg types diverge from actual historical ABI.
- **Study notes**:
  - Use this file as authoritative export coverage checklist for implementation progress.
  - Prioritize non-stub ordinals by common app call paths (clipboard creation/linking, doc registration, draw/query flows).

## `sources/gaming/wine/dlls/olecli.dll16/olecli.h`
- **Purpose**: Legacy OLECLI type/status definitions used by the 16-bit implementation.
- **Important symbols**:
  - `OLESTATUS` enum: success/wait/busy plus extensive error catalog (`OLE_ERROR_*`) and warning (`OLE_WARN_DELETE_DATA = 1000`).
  - `OLEOPT_UPDATE` enum: link update policy modes.
  - `OLE_RELEASE_METHOD` enum: release/action reason codes (`OLE_CREATE`, `OLE_LOADFROMSTREAM`, etc.).
  - Typedefs bridging handles/pointers:
    - `LHCLIENTDOC` (`LONG`)
    - `_LPOLEOBJECT`, `LPOLECLIENT` opaque pointers
    - `OLECLIPFORMAT` (`LONG`)
    - `LPCOLESTR16` aliased to `LPCSTR`
- **Dependencies**: Assumes Windows base typedefs/macros (`LONG`, `LPCSTR`, etc.) from included platform headers in consumers.
- **Integration role**: Shared contract header between `olecli.c` and legacy API signatures in spec/consumers.
- **Risks**:
  - Some types are marked uncertain (`OLECLIPFORMAT` comment), indicating potential ABI/type-width ambiguity.
  - `LPCOLESTR16` as ANSI `LPCSTR` reflects old API expectations; can conflict with Unicode assumptions elsewhere.
- **Study notes**:
  - Treat this as compatibility, not modern COM OLE type system.
  - Cross-check enum numeric stability if interoperating with external serialized/status values.

