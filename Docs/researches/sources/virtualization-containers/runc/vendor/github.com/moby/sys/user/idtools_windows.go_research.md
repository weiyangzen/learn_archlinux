# Research: sources/virtualization-containers/runc/vendor/github.com/moby/sys/user/idtools_windows.go

Source group: `group-037109-aeb6c4d4f5f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/vendor/github.com/moby/sys/user/LICENSE`
- **Purpose:** Standard Apache License 2.0 text governing this vendored `moby/sys/user` code.
- **Important terms:** Copyright/patent grants, redistribution conditions, NOTICE handling, contribution licensing defaults, warranty disclaimer, liability limitation.
- **Dependencies/config:** None in code; compliance dependency for distribution workflows.
- **Integration role:** Defines legal conditions for using/modifying/redistributing this subtree inside `runc`.
- **Risks:** Packaging/compliance risk if LICENSE/NOTICE obligations are missed in downstream redistribution.
- **Study notes:** Section 4 (redistribution), Section 3 (patent termination), and NOTICE handling are the operationally critical parts.

## `sources/virtualization-containers/runc/vendor/github.com/moby/sys/user/idtools.go`
- **Purpose:** Core UID/GID mapping utilities plus directory-creation/chown wrappers with options.
- **Important symbols/config:** `MkdirAllAndChown`, `MkdirAndChown`, `WithOnlyNew`, `IdentityMapping`, `ToHost`, `ToContainer`, `RootPair`, `Empty`.
- **Dependencies:** `os`, `fmt`; relies on platform-specific `mkdirAs` implementation and `IDMap` type.
- **Integration role:** Central abstraction for user-namespace ID remapping and filesystem ownership setup used by higher-level container/runtime code.
- **Risks:** Mapping failures return hard errors; subtle behavior in `ToHost` special-cases remapped root pair; callers must understand `WithOnlyNew` semantics to avoid unexpected chown/chmod on existing dirs.
- **Study notes:** Trace `toHost`/`toContainer` interval math carefully (`ID`, `ParentID`, `Count`), especially boundary conditions.

## `sources/virtualization-containers/runc/vendor/github.com/moby/sys/user/idtools_unix.go`
- **Purpose:** Unix implementation of directory creation + permission/ownership setting, and subuid/subgid-based identity-map loading.
- **Important symbols/config:** `mkdirAs`, `setPermissions`, `LoadIdentityMapping`, `lookupSubRangesFile`; reads `/etc/subuid`, `/etc/subgid`.
- **Dependencies:** `os`, `filepath`, `syscall`, `strconv`; calls `LookupUser`, `ParseSubIDFileFilter`.
- **Integration role:** Bridges runtime user mapping config from host files into `IdentityMapping`; performs actual chmod/chown behavior on Unix.
- **Risks:**  
  - `setPermissions` assumes `stat.Sys().(*syscall.Stat_t)` type assertion succeeds.  
  - Requires host files and entries; missing subid ranges become hard errors.  
  - Filesystem-specific chown/chmod behavior (e.g., network filesystems) can still fail.
- **Study notes:** `mkdirAs` builds a list of missing ancestors for post-create permission fixes; understand `mkAll` + `onlyNew` interplay.

## `sources/virtualization-containers/runc/vendor/github.com/moby/sys/user/idtools_windows.go`
- **Purpose:** Windows fallback for `mkdirAs`.
- **Important symbols/config:** `mkdirAs` delegates to `os.MkdirAll(path, 0)` and ignores mode/uid/gid/options.
- **Dependencies:** `os`.
- **Integration role:** Keeps API parity while deferring ownership/permission handling to other Windows-specific paths.
- **Risks:** Semantics differ from Unix (no chown/chmod here), so cross-platform behavior is intentionally non-equivalent.
- **Study notes:** Any caller assuming Unix-like ownership application must gate by platform.

## `sources/virtualization-containers/runc/vendor/github.com/moby/sys/user/lookup_unix.go`
- **Purpose:** Unix account/group lookup helpers and current-process mapping/subid readers.
- **Important symbols/config:** `LookupUser`, `LookupUid`, `LookupGroup`, `LookupGid`, `CurrentUser`, `CurrentGroup`, `CurrentUserSubUIDs`, `CurrentProcessUIDMap`; constants `unixPasswdPath`, `unixGroupPath`.
- **Dependencies:** `golang.org/x/sys/unix`, `os`, parsing functions from `user.go`.
- **Integration role:** OS-facing accessor layer over `/etc/passwd`, `/etc/group`, `/etc/subuid`, `/etc/subgid`, `/proc/self/{uid,gid}_map`.
- **Risks:**  
  - If files are absent/unreadable or entries missing, returns explicit errors.  
  - First match wins when duplicates exist.
- **Study notes:** `currentUserSubIDs` matches both username and numeric UID string, mirroring common subid file conventions.

## `sources/virtualization-containers/runc/vendor/github.com/moby/sys/user/user.go`
- **Purpose:** Main parsing and resolution logic for passwd/group/subid/idmap plus execution-user/group resolution APIs.
- **Important symbols/config:**  
  - Data types: `User`, `Group`, `SubID`, `IDMap`, `ExecUser`.  
  - Errors/range guards: `ErrNoPasswdEntries`, `ErrNoGroupEntries`, `ErrRange`, `minID/maxID`.  
  - Parsers: `ParsePasswdFilter`, `ParseGroupFilter`, `ParseSubIDFilter`, `ParseIDMapFilter`.  
  - Resolution APIs: `GetExecUser`, `GetAdditionalGroups`.
- **Dependencies:** `bufio`, `bytes`, `io`, `os`, `strconv`, `strings`, `errors`, `fmt`.
- **Integration role:** Core library surface consumed by lookup/idtools files and by callers that need container-process UID/GID/group/home derivation.
- **Risks:**  
  - `parseLine/parseParts` intentionally ignore numeric conversion errors, which can silently coerce malformed fields to zero values.  
  - Duplicate entries use “first match wins.”  
  - `GetAdditionalGroups` returns deduped groups via map iteration (non-deterministic output order).
- **Study notes:** `GetExecUser` behavior differs for numeric literals vs names; supplementary groups are only populated in implicit-group mode.

## `sources/virtualization-containers/runc/vendor/github.com/moby/sys/user/user_fuzzer.go`
- **Purpose:** `gofuzz` entrypoint exercising parser and user/group resolution paths with structured chunks.
- **Important symbols/config:** `FuzzUser`, `IsDivisbleBy` (typo in name but functional), build tag `gofuzz`.
- **Dependencies:** `strings`, `io`; calls `ParsePasswdFilter`, `GetAdditionalGroups`, `GetExecUser`.
- **Integration role:** Security/robustness testing aid to detect parser panics or edge-case failures.
- **Risks:**  
  - Chunking assumes exact divisibility by 5 and slices without additional bounds checks (guarded by length test).  
  - Reuses `group` reader state after one parse in some flows, which may reduce coverage depth rather than correctness.
- **Study notes:** Good target for extending corpus toward malformed delimiters, long lines, and numeric overflow boundary cases.

