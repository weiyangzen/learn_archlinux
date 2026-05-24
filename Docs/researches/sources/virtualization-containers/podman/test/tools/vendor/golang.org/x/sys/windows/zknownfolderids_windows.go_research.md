# Research: sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/windows/zknownfolderids_windows.go

Source group: `group-035050-d7b2e206cee0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/windows/types_windows.go`

- **Purpose**: Core Windows ABI surface for `golang.org/x/sys/windows`: constants, struct layouts, and a few helper methods used by syscall wrappers across file I/O, process/thread, registry, crypto/certs, sockets/networking, console, COM, NT native APIs, and UI.
- **Important symbols/configuration**:
  - Compatibility/invented Unix-like values for Go runtime expectations (`O_*`, `SIG*`, `S_IF*`).
  - Large Win32/NT constant sets: file flags, access masks, process/thread rights, FSCTL, registry flags, known API enums, console/input/keyboard constants, job object limits, shutdown/MUI/LoadLibrary flags.
  - Key ABI structs: `Filetime`, `Overlapped`, `StartupInfo`, `ProcessInformation`, `WSAMsg`, `DNSRecord`, `IpAdapterAddresses`, `MibIfRow2`, `MibIpForwardRow2`, `OBJECT_ATTRIBUTES`, `PEB`, `SYSTEM_PROCESS_INFORMATION`, cert chain structs, COM auth structs.
  - Helper methods/functions: `(*Timeval).Nanoseconds`, `NsecToTimeval`, `(*Filetime).Nanoseconds`, `NsecToFiletime`, `copyFindData`, `(*SocketAddress).IP`, `(*MibIpForwardTable2).Rows`.
- **Dependencies**:
  - Imports `net`, `syscall`, `unsafe`.
  - Relies on other package-local Windows type definitions (`Handle`, `HWND`, `RawSockaddrInet*`, security/QoS types).
  - Mirrors Microsoft headers and wire/layout contracts; many fields are pointer-sized and arch-sensitive.
- **Integration role**:
  - Foundational type/constant layer for all higher-level wrappers in this vendored `x/sys/windows` copy.
  - Ensures Go structs match native Windows memory layouts for direct syscall interop.
- **Risks**:
  - ABI fragility: wrong field order/size breaks syscalls silently or catastrophically.
  - Unsafe pointer handling (`Pointer`, raw socket/data buffers, `unsafe.Slice`) can cause memory corruption if lengths/lifetimes are wrong.
  - Some values are “invented” compatibility shims; misuse outside intended Go abstractions can be misleading.
  - Extremely broad constant namespace raises collision/misuse risk when adding new bindings.
- **Study notes**:
  - Treat this file as canonical Windows ABI mapping, not business logic.
  - When debugging syscall issues, first verify struct packing/field order against arch-specific files and upstream `x/sys`.
  - Pay special attention to helper conversions (`Filetime`/`Timeval`) and pointer-backed slices (`Rows`, `SocketAddress.IP`).

---

## `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/windows/types_windows_386.go`

- **Purpose**: 32-bit x86-specific struct layouts where field ordering differs from 64-bit ABI.
- **Important symbols/configuration**:
  - `WSAData` field order matches 32-bit Winsock layout (`Description/SystemStatus` before `MaxSockets/MaxUdpDg`).
  - `Servent` places `Port` before `Proto` for 32-bit.
  - `JOBOBJECT_BASIC_LIMIT_INFORMATION` includes trailing `_ uint32` pad to maintain 8-byte alignment expectations.
- **Dependencies**:
  - Uses constants from shared file (`WSADESCRIPTION_LEN`, `WSASYS_STATUS_LEN`).
- **Integration role**:
  - Selected by Go build tags for `windows/386`; prevents cross-arch struct mismatch in syscall marshaling.
- **Risks**:
  - Removing/reordering padding or fields breaks binary compatibility with Win32 APIs.
- **Study notes**:
  - Compare against amd64/arm64 variant before changing shared syscall call sites that cast these structs.

---

## `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/windows/types_windows_amd64.go`

- **Purpose**: amd64-specific ABI variants for a few layout-sensitive structs.
- **Important symbols/configuration**:
  - `WSAData` and `Servent` field order differs from 32-bit variants (pointer fields earlier, no explicit pad field).
  - `JOBOBJECT_BASIC_LIMIT_INFORMATION` has no manual trailing pad on this arch.
- **Dependencies**:
  - Shared constants from main types file.
- **Integration role**:
  - Active on `windows/amd64`; ensures syscall data structures match 64-bit Windows headers.
- **Risks**:
  - Copying 32-bit layout assumptions into 64-bit code causes wrong offsets in native calls.
- **Study notes**:
  - Architecture split exists specifically for ABI exactness; keep changes synchronized semantically, not byte-identical.

---

## `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/windows/types_windows_arm.go`

- **Purpose**: ARM (32-bit) Windows struct layout specializations.
- **Important symbols/configuration**:
  - Same effective pattern as `386`: `WSAData`/`Servent` 32-bit ordering and padded `JOBOBJECT_BASIC_LIMIT_INFORMATION`.
- **Dependencies**:
  - Shared constants from `types_windows.go`.
- **Integration role**:
  - Build-selected on `windows/arm` to keep ABI-correct syscall boundaries.
- **Risks**:
  - Field/order drift versus 32-bit Windows headers leads to hard-to-debug syscall failures.
- **Study notes**:
  - Treat as 32-bit ABI sibling of `386`; audit both together when modifying related definitions.

---

## `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/windows/types_windows_arm64.go`

- **Purpose**: ARM64-specific struct layouts for Windows.
- **Important symbols/configuration**:
  - Mirrors amd64 ordering for `WSAData` and `Servent`.
  - `JOBOBJECT_BASIC_LIMIT_INFORMATION` has no explicit alignment pad.
- **Dependencies**:
  - Shared constants from main types file.
- **Integration role**:
  - Enables correct syscall interop on `windows/arm64`.
- **Risks**:
  - Assuming amd64 and arm64 are always interchangeable beyond these structs could still be unsafe elsewhere; keep architecture-specific files authoritative.
- **Study notes**:
  - Validate any ABI changes against both 64-bit variants (`amd64` and `arm64`).

---

## `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/windows/zknownfolderids_windows.go`

- **Purpose**: Generated catalog of Windows Known Folder IDs (GUIDs) exposed as Go variables.
- **Important symbols/configuration**:
  - `type KNOWNFOLDERID GUID`.
  - Large `var` block of `FOLDERID_*` pointers (e.g., Desktop, Documents, OneDrive, ProgramFiles, AppData variants).
  - File is generated (`mkknownfolderids.bash`); manual edits are explicitly disallowed.
- **Dependencies**:
  - Depends on `GUID` type from `types_windows.go`.
  - Intended for use with known-folder APIs (e.g., folder path resolution wrappers in this package).
- **Integration role**:
  - Central source of stable identifier constants for shell/known-folder interop across the package.
- **Risks**:
  - Staleness if upstream Windows folder list evolves and generator output isn’t refreshed.
  - Manual edits would be overwritten and may desynchronize from generator/source metadata.
- **Study notes**:
  - If adding/updating folder IDs, update generator inputs and regenerate; do not patch this file directly.
  - Alias behavior is visible (`FOLDERID_SkyDrive` and `FOLDERID_OneDrive` share GUID).

