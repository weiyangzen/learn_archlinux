# Research: sources/gaming/wine/dlls/olecli32/olecli32.spec

Source group: `group-019308-fd2757251f16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/olecli32/Makefile.in`
- **Purpose:** Build definition for Wine’s `olecli32.dll` module.
- **Important configuration:**
  - `MODULE = olecli32.dll`
  - `IMPORTLIB = olecli32`
  - `IMPORTS = ole32 gdi32`
  - `SOURCES = olecli_main.c` (single compilation unit)
- **Dependencies:** Links against `ole32` (modern OLE/COM entry points) and `gdi32` (graphics/DC helpers).
- **Integration role:** Minimal wrapper DLL in Wine tree; most behavior is expected from forwarded exports or stubs in `olecli_main.c`.
- **Risks:** Single-source design plus many stubs means API surface exists but behavior is largely incomplete.
- **Study notes:** Start here to confirm this DLL intentionally stays thin and depends on forwarders/spec for most exported behavior.

### `sources/gaming/wine/dlls/olecli32/olecli.h`
- **Purpose:** Local OLECLI type/enum definitions for legacy OLE 1.x-style APIs.
- **Important symbols:**
  - `OLESTATUS` enum with many legacy status/error codes plus `OLE_WARN_DELETE_DATA = 1000`.
  - Render/update option enums: `OLEOPT_RENDER`, `OLEOPT_UPDATE`.
  - `OLE_RELEASE_METHOD` enum describing object release reasons/actions.
  - Handles/types: `LHCLIENTDOC`, `_LPOLEOBJECT`, `LPOLECLIENT`, `OLECLIPFORMAT`, `LPCOLESTR16`.
  - Forward decl: `struct _OLESTREAM`.
- **Dependencies:** Relies on Win16/Win32-compatible scalar types (`LONG`, `LPCSTR`, etc.) from platform headers.
- **Integration role:** Contract layer shared by implementation and vtable dispatch in `olecli_main.c`.
- **Risks:** Some typing is explicitly uncertain (`OLECLIPFORMAT` comment says “dunno about this type”), which can hide ABI mismatches.
- **Study notes:** Useful map of intended legacy API model even where function bodies are not implemented.

### `sources/gaming/wine/dlls/olecli32/olecli32.spec`
- **Purpose:** Export table/ABI declaration for `olecli32` (ordinals, calling convention, forwarding vs stub).
- **Important configuration:**
  - Forwarded to `ole32`: `OleSaveToStream`, `OleLoadFromStream`, `OleCreate`, `OleCreateFromFile`.
  - Implemented in local C: ordinals including `OleRegisterClientDoc` (41), `OleRevokeClientDoc` (42), `OleRenameClientDoc` (43), `OleSavedClientDoc` (45), `OleIsDcMeta` (60), etc.
  - Large number of `stub` exports.
- **Dependencies:** Tight runtime coupling to `ole32` for core creation/stream APIs.
- **Integration role:** Primary compatibility surface for apps expecting legacy `olecli32` exports by ordinal/name.
- **Risks:** Many exports are stubs, so callers can resolve symbols but get non-functional behavior.
- **Study notes:** Treat spec as authoritative ABI index; cross-reference ordinal comments in `olecli_main.c`.

### `sources/gaming/wine/dlls/olecli32/olecli_main.c`
- **Purpose:** Stub-heavy implementation of legacy OLE client APIs plus minimal object/vtable scaffolding.
- **Important symbols/logic:**
  - `WINE_DEFAULT_DEBUG_CHANNEL(ole)` for trace/fixme logging.
  - `OLEOBJECTVTBL` and `OLEOBJECT` model legacy method dispatch.
  - `static LONG OLE_current_handle;` used by `OleRegisterClientDoc` to allocate doc handles (`++OLE_current_handle`).
  - Implemented exports mostly log `FIXME` and return `OLE_OK`.
  - `OleQueryType` is partially real: null-checks object, then calls `oleob->lpvtbl->QueryType`.
  - `OleIsDcMeta` is functional: `GetObjectType(hdc) == OBJ_METADC`.
- **Dependencies:**
  - Win32/Win16 bridge headers (`wine/windef16.h`, `wownt32.h`) and GDI/OLE headers (`wingdi.h`, `objbase.h`).
  - Uses `GetObjectType` from GDI path.
- **Integration role:** Compatibility shim for old OLECLI API shape while Wine relies on `ole32` for modern/forwarded operations.
- **Risks:**
  - Stub functions returning `OLE_OK` can falsely signal success and mask missing functionality.
  - `OLE_current_handle` increment is unsynchronized (potential concurrency issue).
  - `OleQueryType` only validates `oleob`, not vtable/method pointer integrity before indirect call.
  - Magic return `0x10` for null object in `OleQueryType` is non-self-documenting.
- **Study notes:**
  - This file is mostly ABI plumbing and placeholders, not full OLE behavior.
  - Prioritize behavior verification around the few non-stub paths (`OleIsDcMeta`, `OleQueryType`, doc-handle lifecycle) and forwarded calls defined in `.spec`.

