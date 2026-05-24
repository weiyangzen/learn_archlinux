# Research: sources/virtualization-containers/podman/vendor/golang.org/x/sys/windows/zknownfolderids_windows.go

Source group: `group-035873-9212989f43b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/windows/types_windows.go`

- **Purpose:** Core Windows ABI surface for `golang.org/x/sys/windows`: constants, syscall-compatible structs, and helper conversions used by higher-level wrappers.
- **Important symbols/configuration:** Massive constant sets for file/process/thread access, WinCrypt/Cert APIs, sockets/DNS, console, registry, COM, NT native APIs, job objects, reparse points, known flags (`O_*`, `FILE_*`, `PROCESS_*`, `TCP_*`, etc.). Key helper types/functions include `Filetime.Nanoseconds`, `NsecToFiletime`, `Timeval` helpers, `SocketAddress.IP()`, table row slicers like `MibIpForwardTable2.Rows()`.
- **Dependencies:** Uses `net` (for `net.IP`), `syscall` (`RawSockaddr*`, adapter constants), and `unsafe` for ABI layout and pointer reinterpretation.
- **Integration role:** Foundational type/constant layer that all Windows-specific syscall wrappers in this vendored module rely on; enables Podman’s vendored tree to compile and behave correctly on Windows targets.
- **Risks:** ABI fragility (field order/size must exactly match Windows headers); unsafe pointer usage can break with wrong lengths/types; duplicated/alias constants can confuse callers; incorrect struct packing causes subtle memory corruption.
- **Study notes:** Treat this file as a header mirror, not business logic. Focus review on helper methods and structs crossing syscall boundaries; validate architecture-specific structs in companion files before changing shared definitions.

---

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/windows/types_windows_386.go`

- **Purpose:** 32-bit (`386`) Windows ABI-specialized struct layouts.
- **Important symbols/configuration:** `WSAData`, `Servent`, and `JOBOBJECT_BASIC_LIMIT_INFORMATION` with 32-bit field ordering/padding (`_ uint32` pad for 8-byte alignment).
- **Dependencies:** Depends on shared constants from `types_windows.go` (`WSADESCRIPTION_LEN`, `WSASYS_STATUS_LEN`).
- **Integration role:** Ensures syscall marshalling matches Win32 32-bit memory layout when building for `GOARCH=386`.
- **Risks:** Any field reorder/removal breaks wire layout to Winsock/Job APIs; pad field is correctness-critical.
- **Study notes:** Compare with amd64/arm64 variants when debugging cross-arch behavior; do not “normalize” struct order across architectures.

---

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/windows/types_windows_amd64.go`

- **Purpose:** 64-bit (`amd64`) Windows ABI-specialized layouts.
- **Important symbols/configuration:** `WSAData` and `Servent` field order differs from 32-bit variants; `JOBOBJECT_BASIC_LIMIT_INFORMATION` has no explicit pad field here.
- **Dependencies:** Shared constants/types from base windows package.
- **Integration role:** Provides correct 64-bit syscall struct layout for winsock and job-object APIs.
- **Risks:** Copying 32-bit layout here would silently corrupt syscall arguments/results.
- **Study notes:** Field order is intentionally ABI-driven, not stylistic; keep exact parity with Windows amd64 expectations.

---

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/windows/types_windows_arm.go`

- **Purpose:** 32-bit ARM Windows ABI-specialized layouts.
- **Important symbols/configuration:** Mirrors 32-bit pattern (`WSAData`, `Servent`) and includes explicit trailing pad in `JOBOBJECT_BASIC_LIMIT_INFORMATION`.
- **Dependencies:** Shared constants from base file.
- **Integration role:** Enables correct syscall interop on Windows ARM32 builds.
- **Risks:** Same as `386`: alignment/padding mistakes break ABI compatibility.
- **Study notes:** ARM32 behavior should be reviewed alongside `386`, not `arm64`.

---

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/windows/types_windows_arm64.go`

- **Purpose:** 64-bit ARM Windows ABI-specialized layouts.
- **Important symbols/configuration:** Matches 64-bit style similar to amd64 (`WSAData`, `Servent` ordering; no explicit job-object pad).
- **Dependencies:** Shared constants/types in `types_windows.go`.
- **Integration role:** Correct struct marshalling for Windows ARM64 syscall paths.
- **Risks:** Accidental reuse of ARM32 definitions would break pointer/offset expectations.
- **Study notes:** Keep arm64 aligned with 64-bit ABI rules; validate against amd64 patterns when uncertain.

---

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/windows/zknownfolderids_windows.go`

- **Purpose:** Generated catalog of Windows `KNOWNFOLDERID` GUIDs for shell-known folders.
- **Important symbols/configuration:** `type KNOWNFOLDERID GUID` and large set of exported vars like `FOLDERID_Documents`, `FOLDERID_ProgramFiles`, `FOLDERID_OneDrive`, etc.; file is marked generated (`mkknownfolderids.bash`).
- **Dependencies:** Uses `GUID` type from the windows package.
- **Integration role:** Supports APIs that resolve known folders (e.g., shell path lookup) without hardcoding GUID literals elsewhere.
- **Risks:** Manual edits will be lost/regress consistency; stale generated data can miss newer folder IDs.
- **Study notes:** Regenerate via the script when updating, and treat this as data-only mapping rather than logic.

