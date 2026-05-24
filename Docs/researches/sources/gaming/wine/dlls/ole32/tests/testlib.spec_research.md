# Research: sources/gaming/wine/dlls/ole32/tests/testlib.spec

Source group: `group-019296-625b2b8ac6f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ole32/tests/storage32.c`

- **Purpose**: Large OLE32 structured-storage conformance suite. Validates `IStorage`/`IStream`/`ILockBytes` behavior, flag validation, transaction semantics, locking/sharing behavior, object lifetime invalidation, and copy/rename/stat/class-id helpers.
- **Important symbols/configuration**:
- `test_stg_cls`: fixed CLSID used in `WriteClassStg`/`ReadClassStg` assertions.
- Global temp paths: `filenameA`/`filename`.
- Custom in-memory backend `TestLockBytes` with full `ILockBytesVtbl` to simulate lock support, failures, size growth, and invalid headers.
- Large matrix data for access/locking checks: `access_modes`, `share_modes`, `lock_tests`, expected lock-byte/fail-range arrays.
- **Dependencies**:
- COM/OLE APIs: `StgCreateDocfile*`, `StgOpenStorage*`, `IStorage_*`, `IStream_*`, `IPropertySetStorage_*`, `WriteFmtUserTypeStg`, `SetConvertStg`, `GetConvertStg`, `IDirectWriterLock`.
- Win32 filesystem/locking APIs: `CreateFile*`, `LockFileEx`, `UnlockFileEx`, `DeleteFile*`, path helpers.
- Wine test harness: `ok`, `todo_wine`, `broken`, `win_skip`.
- **Integration role**: Regression guard for Wine’s `ole32` storage implementation against Windows-observed behavior, including app-specific mode combinations (Excel/Word/MSI/Visio/Project patterns).
- **Risks / fragile areas**:
- Many tests encode exact HRESULTs and low-level lock-byte expectations; small implementation changes can break behavior-sensitive assertions.
- Version-specific allowances (`broken(...)`, `todo_wine`) indicate known divergence across old Windows versions and Wine.
- Heavy reliance on temp files and share/lock timing can be sensitive on unusual filesystems/environments.
- **Study notes**:
- Good entry points: `test_create_storage_modes`, `test_open_storage`, `test_transact`, `test_revert`, `test_locking`, `test_custom_lockbytes`.
- `START_TEST(storage32)` gives effective execution map of all covered scenarios.

## `sources/gaming/wine/dlls/ole32/tests/testlib.c`

- **Purpose**: Minimal helper test DLL implementing `DllGetClassObject` with deterministic return codes for specific GUID inputs.
- **Important symbols/configuration**:
- `CLSID_WineOOPTest`, `IID_Testiface7`.
- `DllGetClassObject()` returns custom HRESULTs `0x80001234` / `0x80001235` for those IDs; `E_NOTIMPL` otherwise.
- **Dependencies**: Basic Win32/COM headers and GUID helpers (`initguid.h`, `IsEqualGUID`).
- **Integration role**: Used by other OLE32 tests to verify out-of-proc/activation/class-factory error-path handling without needing a full COM server implementation.
- **Risks / quirks**:
- Intentional nonstandard HRESULTs are test fixtures; changing them will break callers expecting exact codes.
- No real class factory object is returned by design.

## `sources/gaming/wine/dlls/ole32/tests/testlib.spec`

- **Purpose**: Wine spec export definition for the helper DLL.
- **Important symbols/configuration**:
- Exports only `DllGetClassObject` as `stdcall` with signature `(ptr ptr ptr)`.
- **Dependencies**: Wine build/spec system for test DLL symbol export.
- **Integration role**: Ensures tests can load and call `DllGetClassObject` from `testlib` with correct ABI.
- **Risks / quirks**:
- ABI mismatch here would invalidate dependent tests even if `testlib.c` logic is correct.

## `sources/gaming/wine/dlls/ole32/tests/usrmarshal.c`

- **Purpose**: Comprehensive user-marshaling tests for OLE/RPC wire formats and proxy behavior (`ole32`/NDR marshalling helpers).
- **Important symbols/configuration**:
- `init_user_marshal_cb()` sets up `USER_MARSHAL_CB`, `MIDL_STUB_MESSAGE`, and custom alloc/free callbacks (`user_allocate`, `user_free`) with expectation flags.
- Host-thread marshalling harness: `host_object_proc`, `start_host_object2`, `end_host_object` for apartment-threaded `CoMarshalInterface`/`CoReleaseMarshalData` tests.
- Local test COM objects/streams: `TestUnknown`, `test_stream`, and `obj` (`IDataObject`) to probe refcount and proxy behavior.
- Key tested marshalers: `CLIPFORMAT`, `HWND`, `HGLOBAL`, `HENHMETAFILE`, `HMETAFILE`, `HMETAFILEPICT`, `HDC`, `HICON`, `HBRUSH`, `HBITMAP`, `SNB`, `WdtpInterfacePointer`, `STGMEDIUM`.
- **Dependencies**:
- COM/RPC infrastructure: `objbase.h`, `objidl.h`, user marshal entry points, `CoMarshalInterface`, `CoUnmarshalInterface`.
- GDI object creation APIs for marshal payload realism (metafiles, icons, brushes, bitmaps).
- Wine test macros including `broken`/`todo_wine` for native differences.
- **Integration role**: Validates wire-level compatibility and proxy semantics critical for cross-apartment/cross-process COM calls in Wine.
- **Risks / fragile areas**:
- Buffer-layout assertions are byte-precise and context-dependent (`MSHCTX_*`, in/out/client flags).
- Some native behavior is inconsistent/over-allocating; tests intentionally allow tolerated deviations.
- Refcount-sensitive tests (`WdtpInterfacePointer`, `STGMEDIUM`, `GetDataHere_Proxy`) can fail from subtle lifetime changes.
- **Study notes**:
- Start with `test_marshal_STGMEDIUM` and `test_marshal_WdtpInterfacePointer` for COM lifetime semantics.
- `test_GetDataHere_Proxy` is valuable for understanding proxy-side preservation of caller-owned `STGMEDIUM` members.

