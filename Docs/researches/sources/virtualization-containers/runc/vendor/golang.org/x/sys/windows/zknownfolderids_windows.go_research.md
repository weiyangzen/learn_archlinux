# Research: sources/virtualization-containers/runc/vendor/golang.org/x/sys/windows/zknownfolderids_windows.go

Source group: `group-037169-eb2bac2b43d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [types_windows.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/vendor/golang.org/x/sys/windows/types_windows.go)
- Purpose: Core Windows ABI surface for `golang.org/x/sys/windows`; defines a very large set of Win32/NT constants, syscall structs, and helper conversion methods used across the package.
- Important symbols/configuration: `NTStatus`, POSIX-compat constants (`O_*`, `S_IF*`, signal values), file/process/thread rights, crypto/cert constants, networking constants, registry/constants, and many struct mirrors (`StartupInfo`, `Overlapped`, `ProcessInformation`, `IpAdapterAddresses`, `Mib*` tables, `OBJECT_ATTRIBUTES`, `PEB`, etc.).
- Key helpers: `Timeval.Nanoseconds`, `NsecToTimeval`, `Filetime.Nanoseconds`, `NsecToFiletime`, `copyFindData`, `SocketAddress.IP`, `MibIpForwardTable2.Rows`.
- Dependencies: imports `net`, `syscall`, `unsafe`; also depends on package-local types defined elsewhere (for example `Handle`, `HWND`, `RawSockaddrInet*`, security structs).
- Integration role: foundational type/constant layer that all higher-level wrappers in `x/sys/windows` rely on for correct syscall argument layout and flag values; vendored into `runc` so Windows-specific container/process/network features compile and behave correctly.
- Risks: ABI fragility (field order/packing must exactly match Windows), unsafe pointer/slice usage on variable-length buffers and `[1]T` table patterns, overlapping/aliased constants that can be misused, and potential drift when Windows adds or changes definitions.
- Study notes: read this as an ABI catalog, not business logic; track “invented values” vs real Win32 values; pay attention to comments explaining compatibility shims (`Win32finddata` vs `win32finddata1`) and NT-native structs.

## [types_windows_386.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/vendor/golang.org/x/sys/windows/types_windows_386.go)
- Purpose: 32-bit x86-specific struct layouts that differ from other architectures.
- Important symbols/configuration: arch-specific `WSAData`, `Servent`, and `JOBOBJECT_BASIC_LIMIT_INFORMATION`; includes explicit padding field in job object struct for alignment.
- Dependencies: uses constants from common file (`WSADESCRIPTION_LEN`, `WSASYS_STATUS_LEN`) and shared types in package.
- Integration role: selected by Go build rules on `GOARCH=386` to preserve exact Windows ABI compatibility.
- Risks: wrong field order/padding would corrupt syscall marshaling and produce subtle runtime failures.
- Study notes: compare field ordering against amd64/arm64 variants; these files exist solely for binary layout correctness.

## [types_windows_amd64.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/vendor/golang.org/x/sys/windows/types_windows_amd64.go)
- Purpose: amd64-specific variants of structs with architecture-dependent memory layout.
- Important symbols/configuration: `WSAData`, `Servent`, `JOBOBJECT_BASIC_LIMIT_INFORMATION` with amd64 ordering (no explicit trailing pad).
- Dependencies: shared constants/types from common windows package files.
- Integration role: ensures 64-bit Windows syscall ABI matches C definitions.
- Risks: any accidental reorder breaks winsock/job-object interop.
- Study notes: this differs from 386/arm mostly by pointer-size alignment effects.

## [types_windows_arm.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/vendor/golang.org/x/sys/windows/types_windows_arm.go)
- Purpose: 32-bit ARM Windows-specific ABI struct definitions.
- Important symbols/configuration: same three structs as 386 with 32-bit style ordering and explicit `_ uint32` pad in job-object struct.
- Dependencies: common constants and package types.
- Integration role: architecture gate for `GOARCH=arm` Windows builds.
- Risks: alignment/padding mistakes are high-impact for syscall correctness.
- Study notes: effectively the ARM counterpart to 386 layout strategy.

## [types_windows_arm64.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/vendor/golang.org/x/sys/windows/types_windows_arm64.go)
- Purpose: arm64-specific Windows ABI layout definitions.
- Important symbols/configuration: `WSAData`, `Servent`, `JOBOBJECT_BASIC_LIMIT_INFORMATION` ordered like amd64-style 64-bit layout.
- Dependencies: common package constants/types.
- Integration role: selected on Windows arm64 to keep struct marshaling correct.
- Risks: mismatched ordering vs native headers leads to invalid data passed to/returned from system calls.
- Study notes: pair-review with amd64 when investigating 64-bit ABI issues.

## [zknownfolderids_windows.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/vendor/golang.org/x/sys/windows/zknownfolderids_windows.go)
- Purpose: generated table of Windows known-folder GUIDs exposed as Go variables.
- Important symbols/configuration: `type KNOWNFOLDERID GUID` and large `FOLDERID_*` var set (for example Desktop, ProgramFiles, Downloads, OneDrive); includes aliases like `FOLDERID_SkyDrive` and `FOLDERID_OneDrive` sharing the same GUID.
- Dependencies: depends on shared `GUID` type from the windows package.
- Integration role: provides canonical IDs for APIs like known-folder resolution without hardcoding GUID literals at call sites.
- Risks: generated catalog can lag newer Windows folder IDs; variables are pointers (mutable by misuse) even though intended as constants.
- Study notes: file is code-generated (`mkknownfolderids.bash`); regenerate rather than hand-edit, and treat entries as authoritative constants for API calls.

