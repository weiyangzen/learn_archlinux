# Research: sources/gaming/wine/dlls/msado15/server_cursor.c

Source group: `group-019049-810415a8004f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/msado15/server_cursor.c`

### Purpose
Implements a COM wrapper (`rowsetex`) around an OLE DB rowset to provide/augment ADO server-cursor behavior, especially `IRowsetExactScroll`, `IAccessor`, and `IRowsetFind`, with fallbacks when providers lack some interfaces.

### Important symbols / configuration
- `struct rowsetex`: central state holder for wrapped interfaces and cached provider interfaces.
- `NO_INTERFACE ((void*)-1)`: sentinel to memoize failed `QueryInterface` probes.
- `rowsetex_vtbl`, `accessor_vtbl`, `find_vtbl`: COM vtables for exposed interfaces.
- `init_rowset_es()`: lazy acquisition of provider `IRowsetExactScroll`.
- `get_bookmark()`: builds/uses bookmark accessor and extracts bookmark bytes.
- `find_FindNextRow()`: major fallback implementation for search if provider lacks `IRowsetFind`.
- `create_server_cursor()`: factory; probes rowset capabilities and infers bookmark type from `IColumnsInfo`.

### Dependencies
- OLE DB COM interfaces: `IRowset`, `IRowsetLocate`, `IRowsetExactScroll`, `IAccessor`, `IRowsetFind`, `IColumnsInfo`.
- COM/OLE helpers: `VariantChangeType`, `VarBstrCmp`, `CompareStringW`, `Safe` memory APIs (`CoTaskMem*`).
- Internal helpers/macros: `MAKE_ADO_HRESULT`, `dbtype_free`, `ARRAY_SIZE`, Wine debug macros.

### Integration role
Acts as compatibility glue between ADO (`msado15`) expectations and varying provider capabilities:
- Directly forwards supported rowset operations.
- Emulates missing exact-position/find behaviors using bookmark iteration and type-aware comparisons.
- Normalizes interface exposure and lazy capability detection for callers.

### Risks / potential issues
- `rowsetex_Hash()` delegates to `IRowsetLocate_GetRowsByBookmark` (not hash API), which may be semantically incorrect.
- In `find_FindNextRow()`, allocation check appears inverted:
  - `if (*hrows) hr = E_OUTOFMEMORY;` after `CoTaskMemAlloc` likely should test `!(*hrows)`.
- Fallback `GetExactPosition()` is O(n) scan over rowset; can be expensive on large datasets.
- Several paths return `E_NOTIMPL` for unsupported compare/status/type cases, so behavior is partial.
- Correctness relies on strict accessor shape assumptions (`bindings_no == 1`, rowdata/value part).

### Study notes
- This file is primarily a capability-adapter with lazy interface caching and fallbacks.
- Bookmark typing (`I4`/`I8`/`BYREF BYTES`) is critical to fallback navigation/search correctness.
- Good candidate for targeted tests around `FindNextRow` memory handling and `Hash` behavior.

---

## FILE: `sources/gaming/wine/dlls/msado15/stream.c`

### Purpose
Implements ADO `_Stream` COM object for Wine `msado15`, backing stream data with an in-memory byte buffer and supporting core binary/text read/write operations.

### Important symbols / configuration
- `struct stream`: object state (`state`, `mode`, `type`, `sep`, `charset`, `size`, `pos`, buffer).
- `stream_vtbl`: `_Stream` method table.
- `resize_buffer()`: dynamic growth/zero-fill policy (`max(requested, allocated*2)`).
- `create_byte_array()`: packs bytes into `VARIANT` `SAFEARRAY(VT_UI1)`.
- `Stream_create()`: factory defaults:
  - `type = adTypeText`
  - `sep = adCRLF`
  - initial closed state (from zero-init).

### Dependencies
- COM automation: `IDispatch`, `ITypeInfo`, `SafeArray*`, `VARIANT/BSTR` functions.
- ADO enums/errors via `msado15_backcompat.h` and private headers.
- Win32/Wine base utilities and debug logging.

### Integration role
Provides local `_Stream` behavior used by ADO consumers/scripts:
- Supports stateful open/close and position tracking.
- Binary `Read`/`Write` via byte arrays.
- Text `ReadText`/`WriteText` for Unicode-only charset path.
- Many advanced I/O features are stubs (`E_NOTIMPL`), so this is a partial implementation.

### Risks / potential issues
- Several methods unimplemented: `SkipLine`, `CopyTo`, `Flush`, `SaveToFile`, `LoadFromFile`, `Cancel`.
- `Open()` ignores source/auth/options semantics and only flips state.
- Charset support effectively limited to `"Unicode"`.
- `ReadText()` length math in non-`adReadAll` path appears suspicious due to precedence:
  - `stream->size - stream->pos / sizeof(WCHAR)` likely intended `(stream->size - stream->pos) / sizeof(WCHAR)`.
- `WriteText()` writes terminating NUL (`+1` chars), which may differ from some caller expectations.
- `put_Type`/`put_Mode` lack state/validation checks.

### Study notes
- This implementation is intentionally minimal and memory-backed.
- Behavioral compatibility likely depends on consumers using only a subset of `_Stream`.
- Highest-value follow-up tests: text length/position correctness, `WriteText` NUL behavior, and binary/text mode guardrails.

