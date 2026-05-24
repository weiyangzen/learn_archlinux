# Research: sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/winapi/zsyscall_windows.go

Source group: `group-032929-a7c3396951dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/winapi/bindflt.go`
- **Purpose:** Declares Bind Filter flags and the `BfSetupFilter` syscall binding for Windows bind-filter virtualization setup.
- **Important symbols/config:** `BINDFLT_FLAG_READ_ONLY_MAPPING`, `...MERGED_BIND_MAPPING`, `...USE_CURRENT_SILO_MAPPING`; `BfSetupFilter(...)`.
- **Dependencies:** Generated call target in `zsyscall_windows.go` via `bindfltapi.dll`.
- **Integration role:** Lets higher layers configure file virtualization mappings (likely per-job/silo/container).
- **Risks/study notes:** Pointer-heavy args (`*uint16`, `**uint16`) require careful UTF-16 and array lifetime handling; HRESULT-style errors need consistent interpretation.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/winapi/cimfs.go`
- **Purpose:** Windows CIMFS API surface for mounting, creating, mutating, sealing, verifying, and merging CIM images.
- **Important symbols/config:** `FsHandle`, `StreamHandle`, `CimFsFileMetadata`, `CimFsImagePath`; broad syscall set (`CimCreateImage*`, `CimMount*`, `CimSealImage`, `CimGetVerificationInformation`, etc.).
- **Dependencies:** `golang.org/x/sys/windows`, `github.com/Microsoft/go-winio/pkg/guid`; calls resolved in `zsyscall_windows.go` against `cimfs.dll`.
- **Integration role:** Core filesystem image plumbing for Windows container layer/image operations.
- **Risks/study notes:** Many raw pointers (`unsafe.Pointer`) and size fields must match ABI exactly; stream/image handle lifecycle (`Close*`, `Commit`) is critical to avoid leaks/corruption.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/winapi/console.go`
- **Purpose:** Wraps Windows pseudoconsole APIs with Go-friendly helpers.
- **Important symbols/config:** `PSEUDOCONSOLE_INHERIT_CURSOR`; `CreatePseudoConsole`, `ResizePseudoConsole`, `ClosePseudoConsole`.
- **Dependencies:** `windows.Coord`, `windows.Handle`, `unsafe`; kernel32 proc bindings.
- **Integration role:** Enables ConPTY-backed console I/O for process/container terminal experiences.
- **Risks/study notes:** Wrapper intentionally bit-casts `windows.Coord` to `uint32`; ABI assumptions around struct layout are critical.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/winapi/devices.go`
- **Purpose:** ConfigMgr device enumeration/property query bindings.
- **Important symbols/config:** `CMGetDeviceInterfaceList*`, `CMGetDeviceIDList*`, `CMLocateDevNode`, `CMGetDevNodeProperty`, `DevPropKey`.
- **Dependencies:** `cfgmgr32.dll`, GUID type alias from go-winio.
- **Integration role:** Device discovery/lookup for host/container integration scenarios involving Windows device interfaces.
- **Risks/study notes:** Mixed ANSI (`...ListA`) and wide (`...W`) APIs; callers must parse multi-string buffers correctly.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/winapi/doc.go`
- **Purpose:** Package-level statement: `winapi` extends low-level Windows bindings beyond `x/sys/windows`.
- **Important symbols/config:** Documentation only.
- **Dependencies:** None direct.
- **Integration role:** Defines intended scope of package.
- **Risks/study notes:** No functional code.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/winapi/elevation.go`
- **Purpose:** Convenience check for process token elevation.
- **Important symbols/config:** `IsElevated() bool`.
- **Dependencies:** `windows.GetCurrentProcessToken().IsElevated()`.
- **Integration role:** Gate privileged operations (user/account/system manipulation paths).
- **Risks/study notes:** Simple boolean check; authorization decisions should still handle runtime privilege failures.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/winapi/errors.go`
- **Purpose:** Error/status helpers and constants for NT/Win32 handling.
- **Important symbols/config:** `RtlNtStatusToDosError`, `NTSuccess(status==0)`, constants like `STATUS_REPARSE_POINT_ENCOUNTERED`, `ERROR_MORE_DATA`.
- **Dependencies:** `ntdll.RtlNtStatusToDosError`, `syscall.Errno`.
- **Integration role:** Bridges NTSTATUS-style returns to consumable Win32 errors.
- **Risks/study notes:** `NTSuccess` is strict equality to zero (not full NT_SUCCESS macro semantics), so callers must know intended status interpretation.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/winapi/filesystem.go`
- **Purpose:** NT/Win32 filesystem and object-manager syscall bindings plus struct/constant definitions.
- **Important symbols/config:** `NtCreateFile`, `NtSetInformationFile`, `NtOpenDirectoryObject`, `NtQueryDirectoryObject`, `CopyFileW`; many flags/classes (`FILE_OPEN_REPARSE_POINT`, `OBJ_DONT_REPARSE`, `FileDispositionInformationExClass`, etc.); structs (`ObjectAttributes`, `UnicodeString`, `FILE_ID_INFO`, `FileLinkInformation`).
- **Dependencies:** kernel32 + ntdll bindings; shared `UnicodeString` from package.
- **Integration role:** Low-level file/link/delete/object-namespace operations needed for container filesystem manipulation.
- **Risks/study notes:** ABI-sensitive struct layouts and constants; misuse can bypass reparse handling or perform destructive file operations.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/winapi/jobobject.go`
- **Purpose:** Job object constants, structs, and syscalls for process grouping/resource governance.
- **Important symbols/config:** message IDs (`JOB_OBJECT_MSG_*`), access rights, CPU/IO control flags, info class constants (`JobObject*`), structs for accounting/memory/IO attribution/silo info; methods `AllPids()`.
- **Dependencies:** `windows` types, `unsafe`, kernel32 and ntdll job APIs.
- **Integration role:** Container-like process isolation, accounting, and throttling on Windows.
- **Risks/study notes:** `AllPids()` uses large unsafe slice cast; callers must trust backing buffer size. IO rate APIs may allocate return buffers with ownership expectations not represented here.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/winapi/logon.go`
- **Purpose:** `LogonUserW` binding and logon type/provider constants.
- **Important symbols/config:** `LogonUser(...)`; `LOGON32_LOGON_*`; `LOGON32_PROVIDER_*`.
- **Dependencies:** advapi32 binding in generated file; `windows.Token` type.
- **Integration role:** Credential-based token acquisition for user-context operations.
- **Risks/study notes:** File lacks a visible `windows` import in snippet; successful build depends on generation/import context. Credential handling must avoid plaintext leakage.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/winapi/memory.go`
- **Purpose:** Exposes `LocalAlloc`/`LocalFree`.
- **Important symbols/config:** Two syscall bindings only.
- **Dependencies:** kernel32.
- **Integration role:** Interop with APIs expecting LocalAlloc-managed memory.
- **Risks/study notes:** Allocation/free pairing must be exact; mixing allocators is unsafe.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/winapi/net.go`
- **Purpose:** Binds `SetJobCompartmentId`.
- **Important symbols/config:** `SetJobCompartmentId(handle, compartmentId)`.
- **Dependencies:** `iphlpapi.dll`; `windows.Handle`.
- **Integration role:** Assigns network compartment to job objects, relevant to network isolation.
- **Risks/study notes:** Requires proper privileges and valid job handle; error semantics are Win32-style.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/winapi/offlinereg.go`
- **Purpose:** Offline registry hive/key/value management bindings.
- **Important symbols/config:** `ORHKey`, `RegType` enum (`REG_TYPE_*`), APIs `ORCreateHive`, `OROpenHive`, `ORMergeHives`, `OR*Key`, `ORGetValue`, `ORSetValue`, `ORSaveHive`.
- **Dependencies:** `offreg.dll` via generated syscalls.
- **Integration role:** Build/modify registry hives without loading them into live registry, useful for image preparation.
- **Risks/study notes:** Hive handle lifecycle (`CloseHive`/`CloseKey`) and version parameters on save need care; binary data typing (`RegType`) must match payload.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/winapi/path.go`
- **Purpose:** `SearchPathW` binding.
- **Important symbols/config:** `SearchPath(...) (size uint32, err error)`.
- **Dependencies:** kernel32.
- **Integration role:** Locates executables/files in path search logic.
- **Risks/study notes:** Caller must handle two-call buffer sizing pattern and UTF-16 conversion.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/winapi/process.go`
- **Purpose:** Process constants, `NtQueryInformationProcess`, and VM counter struct definitions.
- **Important symbols/config:** `PROCESS_ALL_ACCESS`, proc-thread attribute constants, `ProcessVmCounters=3`, `VM_COUNTERS_EX`, `VM_COUNTERS_EX2`.
- **Dependencies:** ntdll binding; `windows.Handle`, `unsafe`.
- **Integration role:** Enables querying low-level process memory/counter metrics and setting advanced process attributes.
- **Risks/study notes:** `PROCESS_ALL_ACCESS` portability across Windows versions can vary; struct size/class coupling is strict.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/winapi/processor.go`
- **Purpose:** Processor group-aware CPU count binding.
- **Important symbols/config:** `ALL_PROCESSOR_GROUPS`, `GetActiveProcessorCount`.
- **Dependencies:** kernel32.
- **Integration role:** Capacity/placement logic on multi-group systems.
- **Risks/study notes:** Group semantics matter on high-core-count hosts; callers should not assume single group.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/winapi/system.go`
- **Purpose:** System-wide process enumeration primitives via `NtQuerySystemInformation`.
- **Important symbols/config:** `SystemProcessInformation=5`, `STATUS_INFO_LENGTH_MISMATCH`, `SYSTEM_PROCESS_INFORMATION` struct.
- **Dependencies:** `windows` + `unsafe`, ntdll binding, package `UnicodeString`.
- **Integration role:** Low-level process snapshot collection for monitoring/lookup.
- **Risks/study notes:** Variable-length linked-record parsing required (`NextEntryOffset`); status `INFO_LENGTH_MISMATCH` implies retry with larger buffer.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/winapi/thread.go`
- **Purpose:** `CreateRemoteThread` binding.
- **Important symbols/config:** Single syscall declaration with standard thread creation parameters.
- **Dependencies:** kernel32, `windows` types.
- **Integration role:** Cross-process thread injection/remote execution primitive.
- **Risks/study notes:** High-privilege/high-risk API from a security perspective; caller must validate access rights and architecture compatibility.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/winapi/user.go`
- **Purpose:** NetAPI user/local-group management structs, constants, raw syscalls, and string-friendly wrappers.
- **Important symbols/config:** constants (`USER_PRIV_*`, `UF_*`, `NERR_UserNotFound`), structs (`UserInfo1`, `LocalGroupInfo1`, `LocalGroupMembersInfo0`), wrappers `NetUserAdd/Del`, `NetLocalGroupGetInfo`, `NetLocalGroupAddMembers`.
- **Dependencies:** `netapi32.dll`, `x/sys/windows` for UTF-16 conversion.
- **Integration role:** Programmatic local account and group membership operations.
- **Risks/study notes:** Buffers returned by NetAPI often require dedicated free routines (not shown here); wrapper only handles UTF-16 conversion, not resource cleanup.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/winapi/utils.go`
- **Purpose:** Shared utility helpers for UTF-16/Unicode strings and multi-string parsing.
- **Important symbols/config:** `UnicodeString` type + `String()`/`NewUnicodeString`, `Uint16BufferToSlice`, `ConvertStringSetToSlice`, `ParseUtf16LE`, `NTSTRSAFE_UNICODE_STRING_MAX_CCH`.
- **Dependencies:** `unsafe`, `syscall`, `errors`, `x/sys/windows`.
- **Integration role:** Central conversion layer used by multiple low-level bindings.
- **Risks/study notes:** `NewUnicodeString` returns pointer into Go-managed slice; safe only while referenced. `ParseUtf16LE` assumes non-empty buffer and null termination.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/winapi/winapi.go`
- **Purpose:** Generation directive for syscall glue.
- **Important symbols/config:** `//go:generate ... mkwinsyscall -output zsyscall_windows.go ./*.go`.
- **Dependencies:** `github.com/Microsoft/go-winio/tools/mkwinsyscall`.
- **Integration role:** Single source of truth for regenerating syscall wrappers from `//sys` declarations.
- **Risks/study notes:** Manual edits to generated file are ephemeral; regeneration required after signature changes.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/winapi/zsyscall_windows.go`
- **Purpose:** Generated implementation of all declared `//sys` bindings, plus DLL/proc loaders and error translation helpers.
- **Important symbols/config:** lazy DLL handles (`modkernel32`, `modntdll`, etc.), `proc*` symbols, per-API wrappers, `errnoErr` optimization, HRESULT handling logic (`int32(r0) < 0` and facility adjustment), UTF-16 string marshaling helpers.
- **Dependencies:** `syscall`, `unsafe`, `x/sys/windows`, generated from all package files.
- **Integration role:** Execution backbone for every low-level Windows API call in this package.
- **Risks/study notes:** Auto-generated and large; correctness depends on `//sys` signatures. Inconsistent return conventions across APIs (BOOL/NTSTATUS/HRESULT/Win32 codes) are normalized differently per wrapper, so callers must use each function’s documented contract.

