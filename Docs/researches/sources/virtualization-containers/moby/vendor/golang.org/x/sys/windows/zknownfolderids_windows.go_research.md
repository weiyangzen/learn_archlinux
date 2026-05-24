# Research: sources/virtualization-containers/moby/vendor/golang.org/x/sys/windows/zknownfolderids_windows.go

Source group: `group-034326-4dc7694ca279`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/windows/types_windows.go`

- **Purpose:** Core Windows ABI surface for `golang.org/x/sys/windows`: numeric constants, syscall-compatible structs, and a few helper methods used by higher-level wrappers.
- **Important symbols/configuration:**  
  - POSIX-compat shims (`O_*`, `S_IF*`, `SIG*`) to satisfy `os`-package expectations on Windows.  
  - Massive Win32/NT constant maps (file/process/thread rights, socket options, registry, crypto, console, job objects, known API flags).  
  - ABI structs for filesystem, process/thread, networking, crypto/cert chains, COM, console input, native NT internals (`PEB`, `RTL_USER_PROCESS_PARAMETERS`, `OBJECT_ATTRIBUTES`, etc.).  
  - Small behavior helpers: `Timeval.Nanoseconds`, `NsecToTimeval`, `Filetime.Nanoseconds`, `NsecToFiletime`, `SocketAddress.IP`, `MibIpForwardTable2.Rows`, `copyFindData`.
- **Dependencies:** imports `net`, `syscall`, `unsafe`; also depends on types/constants defined elsewhere in package (`Handle`, `Signal`, `HWND`, `RawSockaddrInet*`, security types).
- **Integration role:** foundational type/constant layer consumed by generated syscall bindings and hand-written wrappers across file I/O, networking, process management, cert APIs, console control, and NT-native calls.
- **Risks:**  
  - ABI fragility: field order/padding must exactly match Windows headers; silent corruption if wrong.  
  - Architecture sensitivity: some structs vary by GOARCH and are split into arch files.  
  - Many “reserved/not implemented” placeholders and deprecated aliases; easy to misuse.  
  - Heavy `unsafe` pointer use increases memory-safety and lifetime hazards.
- **Study notes:** treat this as an ABI reference, not business logic; when debugging syscall issues, verify exact struct layout and flags against corresponding Windows header/API docs.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/windows/types_windows_386.go`

- **Purpose:** 32-bit Windows-specific ABI layouts that differ from 64-bit.
- **Important symbols/configuration:** `WSAData`, `Servent`, `JOBOBJECT_BASIC_LIMIT_INFORMATION` with 386 ordering/padding (includes trailing pad field).
- **Dependencies:** uses constants from main file (`WSADESCRIPTION_LEN`, `WSASYS_STATUS_LEN`) and shared package types.
- **Integration role:** selected by build tags for `GOARCH=386`, ensuring Winsock/job-object syscalls marshal correctly.
- **Risks:** cross-arch assumptions; using amd64 layout on 386 breaks pointer/field offsets.
- **Study notes:** compare against amd64/arm variants when diagnosing architecture-only failures.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/windows/types_windows_amd64.go`

- **Purpose:** amd64-specific struct layout overrides.
- **Important symbols/configuration:** amd64 ordering for `WSAData` and `Servent`; `JOBOBJECT_BASIC_LIMIT_INFORMATION` without explicit padding field.
- **Dependencies:** shares constants and surrounding API surface from `types_windows.go`.
- **Integration role:** guarantees correct ABI for 64-bit Windows syscall boundaries.
- **Risks:** subtle layout divergence from 386/arm can cause hard-to-spot data corruption if wrong type is assumed.
- **Study notes:** this file is mostly about binary layout correctness, not behavior.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/windows/types_windows_arm.go`

- **Purpose:** ARM (32-bit) Windows ABI-specific struct definitions.
- **Important symbols/configuration:** `WSAData`, `Servent`, `JOBOBJECT_BASIC_LIMIT_INFORMATION` with explicit alignment padding similar to 386.
- **Dependencies:** same shared constants/types as other arch files.
- **Integration role:** architecture gate for correct marshaling on Windows ARM32 builds.
- **Risks:** low test surface in many projects can leave ARM-only ABI bugs unnoticed.
- **Study notes:** treat as layout companion to 386; check pad/alignment if syscall results look shifted.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/windows/types_windows_arm64.go`

- **Purpose:** ARM64-specific ABI layout overrides.
- **Important symbols/configuration:** `WSAData`/`Servent` ordering matches 64-bit style; `JOBOBJECT_BASIC_LIMIT_INFORMATION` without extra pad field.
- **Dependencies:** constants and shared package types from base file.
- **Integration role:** ensures Windows ARM64 syscall interoperability.
- **Risks:** differences from ARM32/386 can break mixed-arch assumptions in shared code/tests.
- **Study notes:** practically parallel to amd64 file; verify when enabling ARM64 CI.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/windows/zknownfolderids_windows.go`

- **Purpose:** generated registry of Windows Known Folder GUIDs exposed as Go variables.
- **Important symbols/configuration:**  
  - `type KNOWNFOLDERID GUID`  
  - Large `var` block of pointers like `FOLDERID_Desktop`, `FOLDERID_ProgramFiles`, `FOLDERID_Downloads`, `FOLDERID_OneDrive`, etc.  
  - Header marks file as generated by `mkknownfolderids.bash` (“DO NOT EDIT”).
- **Dependencies:** relies on `GUID` type from Windows types package and consumers that call known-folder APIs (`SHGetKnownFolderPath`-style wrappers).
- **Integration role:** centralized constants for shell/path resolution without hardcoding GUID literals across code.
- **Risks:** manual edits can be lost/regressed; stale generated list can miss newer folder IDs; aliases (e.g., SkyDrive/OneDrive) can confuse callers.
- **Study notes:** treat as data table; if updates are needed, regenerate from script/source rather than hand-editing.

