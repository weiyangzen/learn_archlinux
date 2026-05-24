# Research: sources/gaming/wine/dlls/urlmon/usrmarshal.c

Source group: `group-019534-d2da08ce0c56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/urlmon/usrmarshal.c`

- **Purpose**: Implements URLMON COM/RPC proxy-stub glue for several interfaces (`IWinInetHttpInfo`, `IWinInetInfo`, `IBindHost`, `IBindStatusCallback(Ex)`, `IBinding`) plus custom marshalling helpers for `STGMEDIUM`/`BINDINFO`-related remote calls.
- **Important symbols/config**: `marshal_stgmed`, `unmarshal_stgmed`, `proxy_marshal_bindinfo`, `proxy_unmarshal_bindinfo`, `stub_unmarshal_bindinfo`, `stub_marshal_bindinfo`; `WINE_DEFAULT_DEBUG_CHANNEL(urlmon)`; many `TRACE`/`FIXME`/`WARN` diagnostics.
- **Dependencies**: `urlmon_main.h`, `wine/debug.h`, COM/OLE APIs (`CreateStreamOnHGlobal`, `CoMarshalInterface`, `CoUnmarshalInterface`, `ReleaseStgMedium`, `IStream_*`), URLMON/Win32 structs (`RemSTGMEDIUM`, `RemBINDINFO`, `RemFORMATETC`, `BINDINFO`, `FORMATETC`, `STGMEDIUM`).
- **Integration role**: Sits at RPC boundary for URL binding callbacks; converts in-memory COM structures into remotable representations and back so bind/status events can cross apartment/process boundaries.
- **Risks / gaps**:
- `STGMEDIUM` support is partial (`TYMED_NULL` and `TYMED_ISTREAM` only); other `tymed` values are logged unsupported.
- `GetBindInfo`/`GetBindInfoEx` path explicitly drops `stgmedData` content (comment notes observed Windows behavior, but still a data-loss edge).
- `IBinding_GetBindResult_{Proxy,Stub}` are `E_NOTIMPL`.
- Potential size/truncation concern: stream offset (`ULARGE_INTEGER`) is assigned to `ULONG size`.
- Read/write byte-count results are not strongly validated for short transfer cases.
- **Study notes**:
- Compare behavior against Windows tests for non-`ISTREAM` `TYMED_*` values and very large marshaled payloads.
- Confirm whether unimplemented `GetBindResult` affects any modern URLMON consumers in this tree.
- Review expected contract for lost `stgmedData` to ensure callers do not rely on it.

## `sources/gaming/wine/dlls/urlmon/zone_id.c`

- **Purpose**: Implements `PersistentZoneIdentifier` COM object exposing `IPersistFile` and `IZoneIdentifier` for Zone Identifier semantics in URLMON.
- **Important symbols/config**: `PersistentZoneIdentifier` struct (`save_file_name`, `load_file_name`, `zone`, `is_zone_removed`, `outer`, `ref`), vtables (`PZIUnkVtbl`, `PZIPersistFileVtbl`, `PZIZoneIdVtbl`), constructor `PersistentZoneIdentifier_Construct`, helper `is_known_zone`.
- **Dependencies**: `urlmon_main.h`, `wine/debug.h`, COM identity/aggregation patterns (`outer` unknown forwarding), Win32 file APIs (`CreateFileW`, `CloseHandle`), URL zone constants (`URLZONE_*`), module lifetime hooks (`URLMON_LockModule`/`URLMON_UnlockModule`).
- **Integration role**: Provides COM-facing zone ID object behavior used by URLMON clients; currently mostly lifecycle/interface plumbing plus minimal file existence/open behavior.
- **Risks / gaps**:
- `Load`/`Save` are marked semi-stub; they do **not** read/write the `Zone.Identifier` NTFS alternate data stream (core functionality missing).
- `PZIPersistFile_Load` appears to call `lstrcmpW(This->load_file_name, file_name)` without ensuring `load_file_name` is non-NULL when first loading with explicit filename (null-deref risk).
- `GetCurFile` intentionally `E_NOTIMPL`; `IsDirty` always returns `S_OK` regardless of state.
- `SetId` stores unknown zone IDs, then returns `E_INVALIDARG`; object can remain in invalid internal zone state.
- Several methods do not validate out-pointers (`ppv`, `pdwZone`) before dereference.
- **Study notes**:
- Prioritize fixing `Load` null-handling bug and adding pointer validation for COM robustness.
- Add behavioral tests around `GetId` return codes (`ERROR_NOT_FOUND`, `E_ACCESSDENIED`) and post-`SetId(E_INVALIDARG)` state.
- Implement ADS persistence path to match real Zone Identifier behavior.

