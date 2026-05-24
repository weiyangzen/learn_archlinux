# Research: sources/virtualization-containers/podman/vendor/golang.org/x/sys/windows/registry/zsyscall_windows.go

Source group: `group-035875-593ddebf860b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/windows/registry/key.go`

- **Purpose**: Core Windows-registry key handle API (`Key`) for opening/closing keys, enumerating subkeys, creating/deleting keys, and reading key metadata (`Stat`/`KeyInfo`).
- **Important symbols/config**:
  - Access-right constants: `ALL_ACCESS`, `READ`, `WRITE`, `QUERY_VALUE`, `WOW64_32KEY`, `WOW64_64KEY`, etc.
  - Predefined root keys: `CLASSES_ROOT`, `CURRENT_USER`, `LOCAL_MACHINE`, `USERS`, etc.
  - `OpenKey`, `OpenRemoteKey`, `CreateKey`, `DeleteKey`, `ReadSubKeyNames`, `Stat`.
  - `KeyInfo.ModTime()` converts Windows FILETIME epoch (1601) to Unix time.
- **Dependencies**:
  - Go stdlib: `syscall`, `runtime`, `time`, `io`.
  - Local syscall wrappers: `regConnectRegistry`, `regCreateKeyEx`, `regDeleteKey`.
- **Integration role**:
  - Serves as the base key-management layer consumed by value operations in `value.go`.
  - Exposes Windows-specific semantics while keeping Go-style APIs and errors.
- **Risks/edge cases**:
  - `ReadSubKeyNames` uses `runtime.LockOSThread()` due to Windows API enumeration behavior; misuse elsewhere could cause subtle thread-affinity bugs.
  - Buffer-growth loops rely on `ERROR_MORE_DATA`; racey registry mutations during enumeration can still produce unstable results.
  - Remote registry access (`OpenRemoteKey`) depends on host/service availability and permissions.
- **Study notes**:
  - `ReadSubKeyNames` mirrors `os.File.Readdirnames` semantics (`n` count behavior, `io.EOF`).
  - `CreateKey` returns whether key existed via disposition (`_REG_OPENED_EXISTING_KEY`).

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/windows/registry/mksyscall.go`

- **Purpose**: Generation directive file used only during code generation.
- **Important symbols/config**:
  - Build tag: `//go:build generate`.
  - `go:generate` command invoking `golang.org/x/sys/windows/mkwinsyscall` to produce `zsyscall_windows.go` from `syscall.go`.
- **Dependencies**:
  - Tooling dependency on `mkwinsyscall`.
- **Integration role**:
  - Maintains reproducible Windows syscall wrapper generation; not part of runtime on normal builds.
- **Risks/edge cases**:
  - Generator/tool version drift can change generated ABI glue.
- **Study notes**:
  - Treat `zsyscall_windows.go` as generated artifact; manual edits should be avoided.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/windows/registry/syscall.go`

- **Purpose**: Declares low-level Windows registry syscall signatures and constants that feed code generation.
- **Important symbols/config**:
  - Constants: `_REG_OPTION_NON_VOLATILE`, `_REG_CREATED_NEW_KEY`, `_REG_OPENED_EXISTING_KEY`, `_ERROR_NO_MORE_ITEMS`.
  - `LoadRegLoadMUIString()` probes API availability (`procRegLoadMUIStringW.Find()`).
  - `//sys` declarations for `RegCreateKeyExW`, `RegDeleteKeyW`, `RegSetValueExW`, `RegEnumValueW`, `RegDeleteValueW`, `RegLoadMUIStringW`, `RegConnectRegistryW`, `ExpandEnvironmentStringsW`.
- **Dependencies**:
  - `syscall` package and generated file `zsyscall_windows.go`.
- **Integration role**:
  - Contract layer between high-level registry APIs and generated dynamic DLL call stubs.
- **Risks/edge cases**:
  - Incorrect signatures here would propagate into generated wrappers and cause runtime failures.
- **Study notes**:
  - This is the authoritative declaration source; `zsyscall_windows.go` should match it exactly after generation.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/windows/registry/value.go`

- **Purpose**: Value-level read/write API for registry entries (string, expand-string, multi-string, integer, binary) plus value enumeration and deletion.
- **Important symbols/config**:
  - Type constants: `SZ`, `EXPAND_SZ`, `MULTI_SZ`, `DWORD`, `QWORD`, `BINARY`, etc.
  - Error vars: `ErrShortBuffer`, `ErrNotExist`, `ErrUnexpectedType`.
  - Core methods: `GetValue`, `GetStringValue`, `GetMUIStringValue`, `GetStringsValue`, `GetIntegerValue`, `GetBinaryValue`, `Set*Value`, `DeleteValue`, `ReadValueNames`, `ExpandString`.
- **Dependencies**:
  - Stdlib: `syscall`, `unsafe`, `utf16`, `errors`, `io`.
  - Local wrappers: `regLoadMUIString`, `regSetValueEx`, `regEnumValue`, `regDeleteValue`, `expandEnvironmentStrings`.
  - `Key.Stat()` from `key.go` used for value-name buffer sizing.
- **Integration role**:
  - Implements typed convenience layer on top of raw registry value bytes/types.
  - Central for consumers needing safe-ish conversions from Windows registry formats.
- **Risks/edge cases**:
  - Heavy `unsafe` casting for UTF-16/byte conversion; correctness depends on buffer sizing/alignment assumptions.
  - `getValue` and enumeration loops handle `ERROR_MORE_DATA`, but concurrent external key/value mutation can still race.
  - `SetStringsValue` uses repeated string concatenation (`ss += ...`), which is less efficient for very large lists.
  - `GetMUIStringValue` assumes fallback lookup under `%SystemRoot%\system32\`; may not resolve all resource patterns.
- **Study notes**:
  - Type-checking behavior is explicit: wrong type returns actual type + `ErrUnexpectedType`.
  - `GetIntegerValue` validates exact byte lengths for `DWORD`/`QWORD` defensively.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/windows/registry/zsyscall_windows.go`

- **Purpose**: Generated runtime syscall glue that dynamically loads Windows DLL procedures and invokes them via `syscall.SyscallN`.
- **Important symbols/config**:
  - Lazy DLL/proc loaders: `modadvapi32`, `modkernel32`, `procReg*`, `procExpandEnvironmentStringsW`.
  - Wrapper funcs: `regConnectRegistry`, `regCreateKeyEx`, `regDeleteKey`, `regDeleteValue`, `regEnumValue`, `regLoadMUIString`, `regSetValueEx`, `expandEnvironmentStrings`.
  - `errnoErr` boxes common errno values to reduce allocations.
- **Dependencies**:
  - `golang.org/x/sys/windows` for `NewLazySystemDLL`.
  - `syscall`, `unsafe`.
- **Integration role**:
  - Concrete ABI bridge used by `key.go`/`value.go`; generated from `syscall.go` declarations.
- **Risks/edge cases**:
  - Generated code must stay synchronized with declaration file and upstream Windows signatures.
  - `expandEnvironmentStrings` returns `errERROR_EINVAL` when syscall reports zero + no mapped errno (via `errnoErr(0)`), which can hide nuanced failure causes.
- **Study notes**:
  - File is intentionally mechanical and should be regenerated, not hand-maintained.
  - Error mapping strategy is optimized for runtime allocation behavior, not rich diagnostics.

