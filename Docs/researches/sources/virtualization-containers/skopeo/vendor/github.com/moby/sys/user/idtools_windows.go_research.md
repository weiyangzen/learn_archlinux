# Research: sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/user/idtools_windows.go

Source group: `group-037364-f5112bb08741`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/user/LICENSE`
- **Purpose**: Declares Apache License 2.0 terms for vendored `moby/sys/user` code.
- **Important terms/config**: Redistribution conditions (include license, preserve notices, mark modified files), patent grant with termination on patent litigation, warranty/liability disclaimers.
- **Dependencies**: None at runtime; this is compliance metadata.
- **Integration role**: Governs how this vendored package can be used, modified, and redistributed inside this repository/distribution artifacts.
- **Risks**: Compliance risk if NOTICE/attribution requirements are missed during repackaging or downstream distribution.
- **Study notes**: Key operational clauses are sections 3 (patent), 4 (redistribution), 7/8 (warranty/liability).

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/user/idtools.go`
- **Purpose**: Core UID/GID mapping and directory-creation APIs with ownership handling hooks.
- **Important symbols/config**: `MkdirOpt`, `WithOnlyNew`, `MkdirAllAndChown`, `MkdirAndChown`, `IdentityMapping`, `ToHost`, `ToContainer`, `RootPair`, `Empty`, plus internal `toHost`/`toContainer`.
- **Dependencies**: `os` and `fmt`; depends on platform-specific `mkdirAs` implementation and `IDMap` type from `user.go`.
- **Integration role**: Shared abstraction for namespace remapping and filesystem prep before container/image operations.
- **Risks**: Mapping failures when IDs are outside defined ranges; `RootPair` suppresses errors by design; `nil` map means identity mapping (easy to misuse if caller expected strict remap).
- **Study notes**: `ToHost` special-cases remapped root to avoid redundant conversion; option pattern controls whether existing dirs are mutated.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/user/idtools_unix.go`
- **Purpose**: Unix implementation for mkdir/chown/chmod behavior and subuid/subgid-based identity map loading.
- **Important symbols/config**: `mkdirAs`, `setPermissions`, `LoadIdentityMapping`, `lookupSubRangesFile`; reads `/etc/subuid` and `/etc/subgid`.
- **Dependencies**: `os`, `path/filepath`, `syscall`, `strconv`, and package helpers (`LookupUser`, `ParseSubIDFileFilter`).
- **Integration role**: Real ownership/permission enforcement path on non-Windows systems; converts subid ranges into contiguous container ID maps.
- **Risks**: Privilege/NFS behavior around `chown`; race windows between `stat` and create/chown; hard dependency on subid files for remap setup.
- **Study notes**: `setPermissions` intentionally avoids no-op `chown` to reduce platform-specific errors; map construction increments container IDs cumulatively across ranges.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/user/idtools_windows.go`
- **Purpose**: Windows fallback for `mkdirAs`.
- **Important symbols/config**: `mkdirAs` wrapper calls `os.MkdirAll(path, 0)` and ignores uid/gid/mode semantics.
- **Dependencies**: `os`.
- **Integration role**: Keeps API surface consistent cross-platform while delegating ownership handling elsewhere on Windows.
- **Risks**: Callers may assume Unix-like ownership/mode effects that do not happen here.
- **Study notes**: Minimal stub by design; behavior divergence is explicit in comments.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/user/lookup_unix.go`
- **Purpose**: Unix account/group lookup helpers and current-process mapping accessors.
- **Important symbols/config**: `LookupUser`, `LookupUid`, `LookupGroup`, `LookupGid`, `CurrentUser`, `CurrentGroup`, `CurrentUserSubUIDs`, `CurrentUserSubGIDs`, `CurrentProcessUIDMap`, `CurrentProcessGIDMap`; constants `unixPasswdPath`, `unixGroupPath`.
- **Dependencies**: `golang.org/x/sys/unix`, `os`, `io`, `strconv`; parser helpers from `user.go`.
- **Integration role**: Provides OS-facing identity discovery and map introspection for remapping and execution-user resolution.
- **Risks**: Behavior tied to local files (`/etc/passwd`, `/etc/group`) and Linux procfs paths for map functions; environments without expected files will error.
- **Study notes**: Build tags target Unix-like OSes; lookup strategy returns first match only.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/user/user.go`
- **Purpose**: Main parsing and resolution library for passwd/group/subid/idmap plus exec-user/group selection logic.
- **Important symbols/config**: Data types `User`, `Group`, `SubID`, `IDMap`, `ExecUser`; errors `ErrNoPasswdEntries`, `ErrNoGroupEntries`, `ErrRange`; parsers `Parse*`; resolvers `GetExecUser`, `GetAdditionalGroups`.
- **Dependencies**: Standard libs `bufio`, `bytes`, `io`, `os`, `strconv`, `strings`, `errors`, `fmt`.
- **Integration role**: Central engine used by lookup/idtools layers to interpret identity files and compute runtime UID/GID/SGID selections.
- **Risks**: `parseParts` intentionally ignores numeric conversion errors (can coerce bad input to zero-like values); duplicate matches use first-hit semantics; `GetAdditionalGroups` returns map iteration order (non-deterministic order).
- **Study notes**: `ParseGroupFilter` uses `ReadLine` loop to handle long lines and comments; `GetExecUser` supports both symbolic and numeric specs and validates ranges.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/user/user_fuzzer.go`
- **Purpose**: go-fuzz entrypoint for parser/execution-user/group code paths.
- **Important symbols/config**: Build tag `gofuzz`; `FuzzUser`, helper `IsDivisbleBy` (typo preserved in identifier).
- **Dependencies**: `strings`, `io`, and package functions `ParsePasswdFilter`, `GetAdditionalGroups`, `GetExecUser`.
- **Integration role**: Test-only robustness harness to exercise parsing with arbitrary byte inputs.
- **Risks**: Not production code, but typoed helper name and simplistic chunking indicate low-maintenance auxiliary quality.
- **Study notes**: Requires input length divisible by 5, slices into five equal chunks, and feeds different APIs to maximize parser path coverage quickly.

