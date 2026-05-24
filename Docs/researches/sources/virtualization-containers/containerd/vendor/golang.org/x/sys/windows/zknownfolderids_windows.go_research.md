# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/sys/windows/zknownfolderids_windows.go

Source group: `group-029169-4b1869306f4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/windows/types_windows.go`
- **Purpose:** Core Windows ABI surface for `golang.org/x/sys/windows`: constants, syscall flags, enum values, and struct layouts that must match Win32/NT headers.
- **Important symbols/configuration:**  
  - Compatibility/invented POSIX-like values (`O_*`, `S_IF*`, `SIG*`) used to satisfy Go `os` expectations on Windows.  
  - Massive Win32/NT constant sets (file/process/thread rights, socket/DNS/IP helper, registry, console, crypto/cert, job objects, loader/process internals, UI/input).  
  - ABI-critical structs: `Overlapped`, `Filetime`, `StartupInfo`, `ProcessInformation`, `WSA*`, `IpAdapter*`, `Mib*`, `Cert*`, `PEB`, `RTL_USER_PROCESS_PARAMETERS`, etc.  
  - Utility methods: `(*Timeval).Nanoseconds`, `NsecToTimeval`, `(*Filetime).Nanoseconds`, `NsecToFiletime`, `(*SocketAddress).IP`, `(*MibIpForwardTable2).Rows`.
- **Dependencies:** Imports `net`, `syscall`, `unsafe`; depends on many package-local types defined elsewhere (`Handle`, `Signal`, `HWND`, `RawSockaddrInet*`, security structs).
- **Integration role:** Foundation for all higher-level Windows wrappers in `x/sys/windows`; containerd’s vendored copy relies on this for Windows build correctness and syscall marshalling.
- **Risks:**  
  - ABI mismatch risk if struct field order/size drifts from Windows headers.  
  - Heavy `unsafe` use means pointer lifetime/alignment bugs can become memory corruption.  
  - Constant staleness vs newer Windows SDK features.  
  - Subtle semantic mismatch between “invented” POSIX constants and true Windows behavior.
- **Study notes:** Treat as ABI contract, not business logic. Validate against official headers/docs when changing. Architecture-specific layout overrides are in sibling files and must stay synchronized.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/windows/types_windows_386.go`
- **Purpose:** 32-bit Windows (`386`) struct layouts where field order/padding differs from 64-bit.
- **Important symbols/configuration:** `WSAData`, `Servent`, `JOBOBJECT_BASIC_LIMIT_INFORMATION` with explicit trailing pad (`_ uint32`) for 8-byte boundary.
- **Dependencies:** Shares constants/types from `types_windows.go` (`WSADESCRIPTION_LEN`, `WSASYS_STATUS_LEN`, `uintptr` sizing assumptions).
- **Integration role:** Ensures syscall marshalling correctness for 32-bit binaries.
- **Risks:** Any reordering/padding change can silently break binary compatibility.
- **Study notes:** Compare directly with `amd64/arm64` variants before edits; layout differences are intentional.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/windows/types_windows_amd64.go`
- **Purpose:** 64-bit Windows (`amd64`) struct layouts for ABI-correct marshaling.
- **Important symbols/configuration:** `WSAData` and `Servent` field order differs from 32-bit; `JOBOBJECT_BASIC_LIMIT_INFORMATION` needs no extra pad field here.
- **Dependencies:** Same shared constants/types as base file.
- **Integration role:** Correct interop for WinSock/job-object syscalls on amd64.
- **Risks:** Copying 32-bit layout patterns here would break syscall ABI.
- **Study notes:** These definitions are minimal by design; differences are mostly packing/order, not semantics.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/windows/types_windows_arm.go`
- **Purpose:** 32-bit ARM Windows layout specializations.
- **Important symbols/configuration:** Same pattern as `386` (not `amd64`): `WSAData`/`Servent` ordering and padded `JOBOBJECT_BASIC_LIMIT_INFORMATION`.
- **Dependencies:** Base constants/types in `types_windows.go`.
- **Integration role:** Keeps ARM32 builds ABI-safe.
- **Risks:** ARM/386 parity is deliberate; divergence can introduce architecture-only bugs.
- **Study notes:** Keep synchronized with `386` unless upstream Windows ARM ABI guidance changes.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/windows/types_windows_arm64.go`
- **Purpose:** ARM64 Windows layout specializations.
- **Important symbols/configuration:** Matches 64-bit family pattern (`amd64`) for `WSAData`/`Servent`; no explicit pad in `JOBOBJECT_BASIC_LIMIT_INFORMATION`.
- **Dependencies:** Shared constants/types from base file.
- **Integration role:** Ensures correct ARM64 syscall data layout.
- **Risks:** Incorrectly inheriting 32-bit definitions would corrupt interop.
- **Study notes:** Validate against `amd64` first when updating shared 64-bit structs.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/windows/zknownfolderids_windows.go`
- **Purpose:** Generated table of Windows Known Folder IDs as typed GUID pointers.
- **Important symbols/configuration:**  
  - `type KNOWNFOLDERID GUID`  
  - Large `var` block of `FOLDERID_*` globals (e.g., Desktop, Documents, ProgramFiles, OneDrive).
  - Header says generated by `mkknownfolderids.bash`; manual edits are not intended.
- **Dependencies:** Relies on `GUID` type from `windows` package.
- **Integration role:** Provides canonical IDs consumed by known-folder path APIs/wrappers.
- **Risks:**  
  - Manual edits can desync from generator/source-of-truth.  
  - Windows evolves; missing newer IDs unless regenerated.  
  - Alias IDs (e.g., `SkyDrive`/`OneDrive`) are intentional but can confuse audits.
- **Study notes:** Treat as generated data artifact; regenerate instead of hand-maintaining.

