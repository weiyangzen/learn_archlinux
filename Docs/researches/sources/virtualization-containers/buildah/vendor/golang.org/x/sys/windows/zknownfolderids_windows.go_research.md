# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/sys/windows/zknownfolderids_windows.go

Source group: `group-028134-e5698b651a45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/virtualization-containers/buildah/vendor/golang.org/x/sys/windows/types_windows.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/golang.org/x/sys/windows/types_windows.go)
- **Purpose:** Core Windows ABI surface for `golang.org/x/sys/windows`: constants, flags, syscall-compatible structs, and a few conversion/helpers (`Filetime`, `Timeval`, socket/IP helpers).
- **Important symbols/config:** Very broad constant sets for file/process/thread rights, creation flags, sockets, DNS, crypto/cert APIs, registry, console, job objects, COM, known Win32/NT info classes; key structs like `StartupInfo(Ex)`, `ProcessInformation`, `Overlapped`, `Win32finddata`, `GUID`, `SocketAddress`, adapter/route tables, `OBJECT_ATTRIBUTES`, `PEB`, cert-chain structs.
- **Dependencies:** Imports `net`, `syscall`, `unsafe`; many types depend on sibling definitions (`Handle`, `HWND`, `RawSockaddrInet*`, security structs) elsewhere in the `windows` package.
- **Integration role:** Foundation layer consumed by higher-level wrappers and direct syscall glue across filesystem, process, network, cert/crypto, registry, console, and NT-native operations.
- **Risks:** ABI fragility (field order/size must match Windows exactly), heavy `unsafe` usage, pointer lifetime/ownership hazards, and semantic mismatch from “invented” POSIX-like constants (`O_*`, signals, mode bits) that exist for Go compatibility rather than true Unix behavior.
- **Study notes:** Treat this file as authoritative constant/type mapping; when debugging syscall issues, verify architecture-specific struct variants and Windows SDK docs for the exact API/structure version.

## FILE: [sources/virtualization-containers/buildah/vendor/golang.org/x/sys/windows/types_windows_386.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/golang.org/x/sys/windows/types_windows_386.go)
- **Purpose:** 32-bit x86-specific struct layouts where ABI differs from 64-bit.
- **Important symbols/config:** `WSAData`, `Servent`, `JOBOBJECT_BASIC_LIMIT_INFORMATION` with explicit tail padding field (`_ uint32`) for alignment.
- **Dependencies:** Uses constants from common file (`WSADESCRIPTION_LEN`, `WSASYS_STATUS_LEN`) and shared types in package.
- **Integration role:** Ensures syscall marshalling correctness on `GOARCH=386`.
- **Risks:** Any field-order/padding change can silently break WinSock/JobObject calls.
- **Study notes:** Compare against C headers and other arch files before refactors; these differences are intentional ABI fixes.

## FILE: [sources/virtualization-containers/buildah/vendor/golang.org/x/sys/windows/types_windows_amd64.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/golang.org/x/sys/windows/types_windows_amd64.go)
- **Purpose:** amd64-specific ABI layout variants.
- **Important symbols/config:** `WSAData` and `Servent` reorder fields vs 32-bit variants; `JOBOBJECT_BASIC_LIMIT_INFORMATION` has no extra pad field.
- **Dependencies:** Shares constants/types from common Windows type definitions.
- **Integration role:** Correct wire layout for 64-bit Windows syscall boundaries.
- **Risks:** Cross-arch copy/paste mistakes (especially `Servent.Port` placement) can corrupt parameters.
- **Study notes:** Keep this file in lockstep with `arm64` where layouts match pointer-width behavior.

## FILE: [sources/virtualization-containers/buildah/vendor/golang.org/x/sys/windows/types_windows_arm.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/golang.org/x/sys/windows/types_windows_arm.go)
- **Purpose:** 32-bit ARM Windows ABI struct definitions.
- **Important symbols/config:** Same broad pattern as `386`: `WSAData`, `Servent`, and `JOBOBJECT_BASIC_LIMIT_INFORMATION` with explicit padding.
- **Dependencies:** Reuses common constants and shared package types.
- **Integration role:** Prevents ABI mismatch on ARM32 builds.
- **Risks:** Alignment-sensitive structs can fail if edited to mirror 64-bit layouts.
- **Study notes:** Treat as 32-bit ABI class; validate with `unsafe.Sizeof` checks if changing related types.

## FILE: [sources/virtualization-containers/buildah/vendor/golang.org/x/sys/windows/types_windows_arm64.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/golang.org/x/sys/windows/types_windows_arm64.go)
- **Purpose:** arm64-specific struct layouts for Windows.
- **Important symbols/config:** `WSAData`/`Servent` ordering mirrors amd64; `JOBOBJECT_BASIC_LIMIT_INFORMATION` without explicit pad.
- **Dependencies:** Common constants/types from main Windows type file.
- **Integration role:** ABI-safe syscall marshalling for Windows on ARM64.
- **Risks:** Divergence from amd64 layout assumptions or accidental backport of 32-bit padding.
- **Study notes:** Useful reference pair with amd64 when auditing 64-bit ABI consistency.

## FILE: [sources/virtualization-containers/buildah/vendor/golang.org/x/sys/windows/zknownfolderids_windows.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/golang.org/x/sys/windows/zknownfolderids_windows.go)
- **Purpose:** Generated catalog of Windows Known Folder GUIDs exposed as Go vars.
- **Important symbols/config:** `type KNOWNFOLDERID GUID`; large `var` block of `FOLDERID_*` pointers (Desktop, Documents, ProgramFiles, OneDrive, etc.); generated notice says source is `mkknownfolderids.bash`.
- **Dependencies:** Relies on `GUID` type from common Windows types; consumed by APIs like known-folder path resolution.
- **Integration role:** Central identifier registry so callers can reference canonical folder IDs without hardcoding GUID bytes.
- **Risks:** Staleness or generation drift if script/input source changes; alias entries (e.g., SkyDrive/OneDrive) require awareness to avoid duplicate-handling bugs.
- **Study notes:** Do not hand-edit; regenerate via script when updating IDs, and audit pointer-based vars if any code mutates values (should be treated immutable).

