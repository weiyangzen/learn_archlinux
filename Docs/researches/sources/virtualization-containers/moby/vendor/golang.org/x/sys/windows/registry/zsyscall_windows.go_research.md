# Research: sources/virtualization-containers/moby/vendor/golang.org/x/sys/windows/registry/zsyscall_windows.go

Source group: `group-034328-f9d89110c71b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/windows/registry/key.go`
- **Purpose:** Core key-handle layer for Windows Registry access: open/close keys, create/delete keys, enumerate subkeys, query key metadata.
- **Important symbols/configuration:**
  - Access-right constants (`ALL_ACCESS`, `READ`, `WRITE`, `WOW64_32KEY`, `WOW64_64KEY`, etc.).
  - `type Key syscall.Handle` plus predefined roots (`CURRENT_USER`, `LOCAL_MACHINE`, etc.).
  - `OpenKey`, `OpenRemoteKey`, `CreateKey`, `DeleteKey`, `ReadSubKeyNames`, `Stat`.
  - `KeyInfo` and `ModTime()` conversion from Windows FILETIME epoch (1601) to Unix epoch.
- **Dependencies:**
  - Direct `syscall` registry APIs (`RegOpenKeyEx`, `RegCloseKey`, `RegEnumKeyEx`, `RegQueryInfoKey`).
  - Internal wrappers from generated syscall layer (`regConnectRegistry`, `regCreateKeyEx`, `regDeleteKey`).
  - `runtime.LockOSThread` used during subkey enumeration.
- **Integration role:** Provides the high-level key lifecycle and metadata APIs consumed by value operations (`value.go`) and external callers in vendored consumers (Moby on Windows paths).
- **Risks/edge cases:**
  - Thread-affinity requirement during `RegEnumKeyEx` loop; misuse could cause subtle enumeration issues.
  - Buffer growth loops rely on `ERROR_MORE_DATA`; potential large allocations on pathological key names.
  - `DeleteKey` semantics are limited to API behavior (non-recursive depending on underlying Windows API variant).
- **Study notes:**
  - `ReadSubKeyNames(n)` mirrors `os.File.Readdirnames` contract (`io.EOF` when requesting more than available).
  - `ModTime()` explicitly avoids int64 overflow by conversion ordering.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/windows/registry/mksyscall.go`
- **Purpose:** Generation directive entrypoint for Windows syscall bindings used by this package.
- **Important symbols/configuration:**
  - Build tag `//go:build generate`.
  - `go:generate` command invoking `golang.org/x/sys/windows/mkwinsyscall` to produce `zsyscall_windows.go` from `syscall.go`.
- **Dependencies:** Tooling dependency on `mkwinsyscall`; not part of runtime on normal builds.
- **Integration role:** Maintains reproducible generated interop code, keeping handwritten declarations (`//sys`) separate from generated call stubs.
- **Risks/edge cases:**
  - Generated file drift if `go generate` is not re-run after editing `syscall.go`.
- **Study notes:**
  - Confirms `zsyscall_windows.go` is source-of-truth output, not hand-maintained.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/windows/registry/syscall.go`
- **Purpose:** Declares Windows API bindings and package-private constants used across key/value operations.
- **Important symbols/configuration:**
  - Constants: `_REG_OPTION_NON_VOLATILE`, disposition flags, `_ERROR_NO_MORE_ITEMS`.
  - `LoadRegLoadMUIString()` probes availability of `RegLoadMUIStringW`.
  - `//sys` declarations for create/delete/set/enumerate/load/remote-connect/expand APIs.
- **Dependencies:**
  - `syscall` types (`Handle`, `SecurityAttributes`, `Errno`).
  - Generated companion `zsyscall_windows.go`.
- **Integration role:** Interface contract between ergonomic Go methods and generated low-level DLL procedure calls.
- **Risks/edge cases:**
  - API availability differs by Windows version (`RegLoadMUIStringW` check is necessary to avoid panic paths in callers).
- **Study notes:**
  - This file is intentionally declarative; behavior lives mostly in callers and generated stubs.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/windows/registry/value.go`
- **Purpose:** Value-level registry API surface: typed reads/writes, value deletion, value-name enumeration, environment expansion, MUI string retrieval.
- **Important symbols/configuration:**
  - Registry type constants (`SZ`, `EXPAND_SZ`, `DWORD`, `QWORD`, `MULTI_SZ`, `BINARY`, etc.).
  - Sentinel errors: `ErrShortBuffer`, `ErrNotExist`, `ErrUnexpectedType`.
  - Core methods: `GetValue`, typed getters (`GetStringValue`, `GetIntegerValue`, etc.), setters (`SetDWordValue`, `SetStringsValue`, etc.), `ReadValueNames`.
  - `GetMUIStringValue` fallback using `%SystemRoot%\system32\` when direct resolution fails.
- **Dependencies:**
  - Direct syscall (`RegQueryValueEx`) and generated wrappers (`regSetValueEx`, `regEnumValue`, `regDeleteValue`, `regLoadMUIString`, `expandEnvironmentStrings`).
  - Unsafe pointer conversions for byte/UTF-16 reinterpretation.
- **Integration role:** Main consumer-facing data API layered on `Key` methods/stat in `key.go`.
- **Risks/edge cases:**
  - Heavy `unsafe` use; correctness depends on byte sizing and alignment assumptions.
  - `getValue` calls `&buf[0]`; current callers pass non-empty buffers, but future zero-length caller would panic.
  - Type/length validation is strict for DWORD/QWORD; malformed registry data returns errors.
  - `SetStringsValue` is O(total string size) with repeated concatenation pattern.
- **Study notes:**
  - Typed getters intentionally return actual registry type even on mismatch, aiding caller diagnostics.
  - `ReadValueNames` pre-sizes from `Stat()` then still handles dynamic growth via `ERROR_MORE_DATA`.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/windows/registry/zsyscall_windows.go`
- **Purpose:** Generated syscall bridge implementing wrappers declared in `syscall.go`.
- **Important symbols/configuration:**
  - Lazy DLL/proc loading via `windows.NewLazySystemDLL` for `advapi32.dll` and `kernel32.dll`.
  - Wrapper funcs: `regCreateKeyEx`, `regDeleteKey`, `regSetValueEx`, `regEnumValue`, `regLoadMUIString`, `regConnectRegistry`, `expandEnvironmentStrings`.
  - `errnoErr` optimization for common boxed errno values.
- **Dependencies:**
  - `golang.org/x/sys/windows` for lazy DLL loading.
  - `syscall.SyscallN` and `unsafe` for ABI argument marshalling.
- **Integration role:** Runtime FFI layer used by `key.go` and `value.go`; generated to avoid handwritten syscall boilerplate.
- **Risks/edge cases:**
  - Generated code should not be manually edited; regeneration is required for declaration changes.
  - Error mapping is minimal (`errnoErr` handles only common cases), so most errors propagate raw.
- **Study notes:**
  - Confirms package mixes direct stdlib `syscall.Reg*` calls and generated wrappers depending on API coverage.

