# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/windows/zknownfolderids_windows.go

Source group: `group-037656-a4273767d735`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/windows/types_windows.go`

- **Purpose:** Core Windows ABI surface for `golang.org/x/sys/windows`: constants, struct layouts, enum values, GUIDs, and a few conversion helpers used by syscall wrappers.
- **Important symbols/configuration:**
  - POSIX-compat shim constants (`O_*`, `S_IF*`, signal values) used by higher-level Go packages on Windows.
  - Huge Win32/NT constant sets: file/process/thread rights, registry, crypto/cert, sockets, console, job objects, reparse points, shutdown, DLL loading, known API flags.
  - ABI structs mirroring C layouts (examples: `StartupInfo`, `Overlapped`, `WSAMsg`, `IpAdapterAddresses`, `PEB`, `OBJECT_ATTRIBUTES`, `Mib*` tables, `WinTrust*` structs).
  - Helper methods/functions with behavioral logic: `Timeval.Nanoseconds`, `NsecToTimeval`, `Filetime.Nanoseconds`, `NsecToFiletime`, `SocketAddress.IP`, `MibIpForwardTable2.Rows`, `copyFindData`.
  - Unsafe bridge type: `type Pointer *struct{}` for “opaque pointer to arbitrary Windows type”.
- **Dependencies:**
  - Imports `net`, `syscall`, `unsafe`.
  - Relies on sibling definitions in the same package (`Handle`, `HWND`, `SECURITY_DESCRIPTOR`, `RawSockaddr*`, etc.).
  - Mirrors Windows headers/API contracts; used by syscall stubs generated elsewhere in this vendored module.
- **Integration role:** Foundational type/constant layer enabling all higher-level Windows operations in vendored `x/sys/windows` (files, process control, networking, crypto/certs, registry, console, NT native APIs). Skopeo itself is Linux-centric, but vendoring keeps cross-platform module completeness.
- **Risks:**
  - ABI fragility: field order/size/alignment must exactly match Windows C structs.
  - Heavy `unsafe` use (`unsafe.Pointer`, `unsafe.Slice`) can cause memory corruption if misused by callers.
  - “Invented” compatibility constants can diverge from caller assumptions if used as real OS flags.
  - Dup/alias constants (legacy + new names) can confuse usage and maintenance.
- **Study notes:**
  - Treat this as a reference map, not business logic.
  - For investigation, group by domain (FS, process, socket, crypto, netioapi, NT internals).
  - When debugging syscall issues, verify struct packing and architecture-specific overrides first.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/windows/types_windows_386.go`

- **Purpose:** 32-bit (`GOARCH=386`) ABI-correct overrides for structs whose field order differs by architecture.
- **Important symbols/configuration:**
  - `WSAData` layout places `Description/SystemStatus` before `MaxSockets/MaxUdpDg`.
  - `Servent` layout puts `Port` before `Proto`.
  - `JOBOBJECT_BASIC_LIMIT_INFORMATION` includes trailing `_ uint32` padding for 8-byte alignment.
- **Dependencies:** Uses constants from common file (`WSADESCRIPTION_LEN`, `WSASYS_STATUS_LEN`).
- **Integration role:** Ensures Winsock/job-object syscalls marshal/unmarshal correctly on 32-bit Windows builds.
- **Risks:** Wrong layout here causes subtle memory corruption or bad syscall data interpretation.
- **Study notes:** Compare against Windows SDK C definitions for x86, not amd64.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/windows/types_windows_amd64.go`

- **Purpose:** 64-bit (`GOARCH=amd64`) struct layouts for ABI-sensitive Win32 types.
- **Important symbols/configuration:**
  - `WSAData` field order differs from 386/arm variants (`MaxSockets/MaxUdpDg` appear earlier).
  - `Servent` has `Proto` before `Port`.
  - `JOBOBJECT_BASIC_LIMIT_INFORMATION` has no explicit pad field.
- **Dependencies:** Shares constants with main type file.
- **Integration role:** Prevents cross-arch layout drift in Winsock and job-object interactions on amd64 Windows.
- **Risks:** Copying x86 layouts into amd64 code would break pointer-aligned fields.
- **Study notes:** Architecture split exists specifically to preserve C ABI binary compatibility.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/windows/types_windows_arm.go`

- **Purpose:** 32-bit ARM Windows layout definitions for ABI-sensitive types.
- **Important symbols/configuration:**
  - `WSAData` and `Servent` ordering matches 32-bit style (like 386).
  - `JOBOBJECT_BASIC_LIMIT_INFORMATION` includes `_ uint32` alignment pad.
- **Dependencies:** Uses shared constants from `types_windows.go`.
- **Integration role:** Correct syscall marshaling for `GOARCH=arm` Windows targets.
- **Risks:** ARM-specific packing differences can be easy to overlook in testing (fewer environments).
- **Study notes:** Treat as sibling of 386 for layout expectations; verify with ARM Windows headers when updating.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/windows/types_windows_arm64.go`

- **Purpose:** ARM64 Windows ABI layout definitions.
- **Important symbols/configuration:**
  - `WSAData`/`Servent` ordering aligns with 64-bit style (similar to amd64).
  - `JOBOBJECT_BASIC_LIMIT_INFORMATION` without explicit padding.
- **Dependencies:** Shared constants/types from common Windows package files.
- **Integration role:** Ensures correctness for modern Windows-on-ARM syscall interactions.
- **Risks:** If merged with 32-bit definitions, field offsets would be wrong for pointer-width-sensitive members.
- **Study notes:** Pair-review with amd64 version when auditing 64-bit behavior across architectures.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/windows/zknownfolderids_windows.go`

- **Purpose:** Generated table of Windows Known Folder GUID constants (`KNOWNFOLDERID`) for shell folder APIs.
- **Important symbols/configuration:**
  - `type KNOWNFOLDERID GUID`.
  - Large `var` block of pointers like `FOLDERID_Documents`, `FOLDERID_Downloads`, `FOLDERID_ProgramFiles`, `FOLDERID_OneDrive`, etc.
  - Marked generated: `// Code generated by 'mkknownfolderids.bash'; DO NOT EDIT.`
- **Dependencies:** Depends on `GUID` type from `types_windows.go`; consumed by APIs such as known-folder path resolution.
- **Integration role:** Canonical identifier registry so callers pass correct folder IDs instead of hardcoding GUID literals.
- **Risks:**
  - Manual edits will be lost/regress generation consistency.
  - Staleness risk if Microsoft adds/changes folder IDs and generator input is not refreshed.
  - Duplicate semantic aliases (for example legacy `SkyDrive` and `OneDrive` IDs) can confuse consumers.
- **Study notes:**
  - Treat as data artifact, not logic.
  - For updates, modify generator/source list, then regenerate and review diff for GUID correctness.

