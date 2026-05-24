# Research: sources/virtualization-containers/podman/vendor/github.com/moby/sys/user/idtools_windows.go

Source group: `group-035365-7aeba3468003`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/moby/sys/user/LICENSE`
- **Purpose:** Standard Apache License 2.0 text governing this vendored `moby/sys/user` code.
- **Important terms/config:** Copyright + patent grant, redistribution conditions (`LICENSE` + notices + modified-file marking), patent-termination clause on patent litigation, warranty/liability disclaimer.
- **Dependencies:** None (legal artifact).
- **Integration role:** Defines reuse/redistribution obligations for Podman’s vendored dependency.
- **Risks:** Compliance misses (missing notice propagation, missing change notices, patent clause misunderstandings).
- **Study notes:** Track whether vendored tree includes required NOTICE/attribution handling during redistribution.

## `sources/virtualization-containers/podman/vendor/github.com/moby/sys/user/idtools.go`
- **Purpose:** Cross-platform ID-mapping and mkdir/chown API surface.
- **Important symbols/config:** `MkdirOpt`, `WithOnlyNew`, `MkdirAllAndChown`, `MkdirAndChown`, `IdentityMapping` (`RootPair`, `ToHost`, `ToContainer`, `Empty`), `toHost`/`toContainer`.
- **Dependencies:** `os`, `fmt`; `IDMap` type and platform-specific `mkdirAs`.
- **Integration role:** Core translation layer between container IDs and host IDs; directory creation helpers used where ownership must match mapped IDs.
- **Risks:** `RootPair()` drops errors by design; empty-but-non-nil maps behave differently from `nil` maps (unmapped IDs error); mapping failure paths are runtime errors.
- **Study notes:** Validate map edge cases (holes/overlaps/empty slices) and caller assumptions around ignored root-pair errors.

## `sources/virtualization-containers/podman/vendor/github.com/moby/sys/user/idtools_unix.go`
- **Purpose:** Unix implementation for mkdir/chown behavior and subuid/subgid-based identity-map loading.
- **Important symbols/config:** `mkdirAs`, `setPermissions`, `LoadIdentityMapping`, `lookupSubRangesFile`; hardcoded `/etc/subuid`, `/etc/subgid`.
- **Dependencies:** `filepath`, `syscall`, `os`, `strconv`, `fmt`; internal `LookupUser` and `ParseSubIDFileFilter`.
- **Integration role:** Enables rootless/userns mapping and ownership-correct filesystem setup on Unix.
- **Risks:** No NSS/getent fallback (file-only lookup); `stat.Sys().(*syscall.Stat_t)` type assertion assumption; missing subid ranges hard-fail; error string says “subuid” even when reading subgid.
- **Study notes:** Check behavior on systems without subid files or with nonstandard account backends.

## `sources/virtualization-containers/podman/vendor/github.com/moby/sys/user/idtools_windows.go`
- **Purpose:** Windows stub for `mkdirAs`.
- **Important symbols/config:** `mkdirAs(path, _ os.FileMode, _, _ int, _, _ bool)` ignores identity/mode controls, calls `os.MkdirAll`.
- **Dependencies:** `os`.
- **Integration role:** API compatibility on Windows without Unix ownership semantics in this path.
- **Risks:** Semantic divergence vs Unix (no chmod/chown behavior).
- **Study notes:** Callers needing strict ownership behavior must handle Windows separately.

## `sources/virtualization-containers/podman/vendor/github.com/moby/sys/user/lookup_unix.go`
- **Purpose:** Unix account/group lookup helpers and current-process identity/subid/map readers.
- **Important symbols/config:** `LookupUser/LookupUid`, `LookupGroup/LookupGid`, `CurrentUser/CurrentGroup`, `CurrentUserSubUIDs/GIDs`, `CurrentProcessUIDMap/GIDMap`; constants `/etc/passwd`, `/etc/group`.
- **Dependencies:** `golang.org/x/sys/unix`; parser helpers from `user.go`.
- **Integration role:** OS-specific adapter feeding higher-level mapping and user-resolution logic.
- **Risks:** File-only lookup (no NSS abstraction); first-match-wins behavior on duplicates; Linux-specific `/proc/self/*_map` helpers can fail on non-Linux despite broad Unix build tags.
- **Study notes:** Validate caller error handling for missing files and platform differences.

## `sources/virtualization-containers/podman/vendor/github.com/moby/sys/user/user.go`
- **Purpose:** Core parsers (`passwd`, `group`, `subid`, `id_map`) and user/group resolution utilities for execution context.
- **Important symbols/config:** Types `User`, `Group`, `SubID`, `IDMap`, `ExecUser`; errors `ErrNoPasswdEntries`, `ErrNoGroupEntries`, `ErrRange`; `GetExecUser`, `GetAdditionalGroups`, parsing/filter functions.
- **Dependencies:** `bufio`, `bytes`, `io`, `os`, `strconv`, `strings`, `fmt`, `errors`.
- **Integration role:** Central data/model layer consumed by Unix lookup and idtools mapping logic.
- **Risks:** `parseParts` ignores numeric conversion errors (silent zero values); `parseParts` panics on unsupported pointer types; scanner-based parsers may hit token limits on unusually long lines; `GetAdditionalGroups` result order is nondeterministic (map iteration).
- **Study notes:** High-value review targets are silent parse-failure behavior and user/group resolution edge cases (`numeric-but-missing`, duplicate entries, nil readers).

## `sources/virtualization-containers/podman/vendor/github.com/moby/sys/user/user_fuzzer.go`
- **Purpose:** `gofuzz` entrypoint exercising key parsing/resolution paths with randomized input.
- **Important symbols/config:** Build tag `gofuzz`; `FuzzUser`, `IsDivisbleBy` (typo in name).
- **Dependencies:** `io`, `strings`; calls `ParsePasswdFilter`, `GetAdditionalGroups`, `GetExecUser`.
- **Integration role:** Test-only robustness probe for parser crash resistance.
- **Risks:** Reuses `group` reader after consumption (second use likely EOF), reducing fuzz coverage for `GetExecUser` group-path behavior.
- **Study notes:** If extending fuzzing, recreate fresh readers per call and add targeted corpus for malformed separators and oversized lines.

