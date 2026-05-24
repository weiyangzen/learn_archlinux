# Research: sources/virtualization-containers/buildah/vendor/github.com/moby/sys/user/idtools_windows.go

Source group: `group-027777-a9b1b52cada5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/user/LICENSE`
- **Purpose:** Standard Apache License 2.0 text governing use, modification, redistribution, patent grant, warranty disclaimer, and liability limits for this vendored package.
- **Important symbols/configuration:** Legal terms include `License`, `Licensor`, `Contributor`, `Work`, `Derivative Works`; redistribution conditions in Section 4; patent termination trigger in Section 3.
- **Dependencies:** None in code; compliance dependency for downstream distribution/legal review.
- **Integration role:** Establishes legal basis for Buildah shipping `moby/sys/user` source in `vendor/`.
- **Risks:** Non-compliant redistribution (missing license/NOTICE handling, missing change notices) can create legal exposure.
- **Study notes:** If modifying vendored files for redistribution, verify Section 4(a)-(d) obligations and project-wide NOTICE practices.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/user/idtools.go`
- **Purpose:** Core ID-mapping and directory-creation API surface (`Mkdir*AndChown`, UID/GID host/container translation, `IdentityMapping` helpers).
- **Important symbols/configuration:** `MkdirOpt`, `WithOnlyNew`, `IdentityMapping`, `toHost`, `toContainer`, `RootPair`, `ToHost`, `ToContainer`, `Empty`.
- **Dependencies:** `os` and `fmt`; depends on `mkdirAs` (platform-specific implementation) and `IDMap` type from `user.go`.
- **Integration role:** Central helper layer for container/user-namespace identity handling and ownership setup during filesystem preparation.
- **Risks:** Mapping miss returns errors (`cannot be mapped`); `RootPair` intentionally ignores error and may hide malformed map states; behavior differs when map is `nil` (identity map) vs empty slice semantics in callers.
- **Study notes:** Follow call chain into `idtools_unix.go` for actual permission/chown behavior and into `user.go` for parsing of mapping sources.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/user/idtools_unix.go`
- **Purpose:** Unix implementation of directory creation/chown/chmod and subuid/subgid-based identity-map loading.
- **Important symbols/configuration:** `mkdirAs`, `setPermissions`, `LoadIdentityMapping`, `lookupSubRangesFile`; hardcoded `/etc/subuid` and `/etc/subgid`.
- **Dependencies:** `os`, `path/filepath`, `syscall`, `strconv`, `fmt`; uses `LookupUser` and `ParseSubIDFileFilter`.
- **Integration role:** Executes real ownership/permission changes for non-Windows builds and converts subid allocations into runtime `IDMap` ranges.
- **Risks:** TOCTOU/stat races around filesystem mutation; chown/chmod failures on restricted/NFS paths; assumes `stat.Sys().(*syscall.Stat_t)` type assertion succeeds on supported Unix targets; missing subid entries fail hard.
- **Study notes:** `onlyNew` logic avoids mutating existing dir trees; range accumulation maps container IDs contiguously from `0`.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/user/idtools_windows.go`
- **Purpose:** Windows stub for `mkdirAs`.
- **Important symbols/configuration:** `mkdirAs(path, _ os.FileMode, _, _ int, _, _ bool)` ignores ownership/mode inputs and calls `os.MkdirAll(path, 0)`.
- **Dependencies:** `os`.
- **Integration role:** Maintains cross-platform API compatibility while deferring ownership semantics elsewhere on Windows.
- **Risks:** Caller may assume Unix-like ownership/permission effects that do not occur here.
- **Study notes:** Explicitly documented as future extension point for ownership support.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/user/lookup_unix.go`
- **Purpose:** Unix account/group lookup utilities plus current-user and namespace-map readers.
- **Important symbols/configuration:** `LookupUser`, `LookupUid`, `LookupGroup`, `LookupGid`, `CurrentUser`, `CurrentGroup`, `CurrentUserSubUIDs`, `CurrentProcessUIDMap`; constants `unixPasswdPath`, `unixGroupPath`.
- **Dependencies:** `golang.org/x/sys/unix`, `os`, `io`, `strconv`; parser functions in `user.go`.
- **Integration role:** Bridges OS identity files (`/etc/passwd`, `/etc/group`, `/etc/subuid`, `/etc/subgid`, `/proc/self/*_map`) into typed structures used by id-mapping logic.
- **Risks:** Hard dependency on local files and their format; first-match semantics can mask duplicate entries; platform-gated build tags exclude Windows.
- **Study notes:** Uses parser/filter abstraction consistently; error contracts rely on `ErrNoPasswdEntries`/`ErrNoGroupEntries` from `user.go`.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/user/user.go`
- **Purpose:** Main parsing and resolution engine for passwd/group/subid/idmap data and execution-user/group derivation from `user[:group]` specs.
- **Important symbols/configuration:** Data types `User`, `Group`, `SubID`, `IDMap`, `ExecUser`; errors `ErrNoPasswdEntries`, `ErrNoGroupEntries`, `ErrRange`; parsers `Parse*`; resolvers `GetExecUser`, `GetAdditionalGroups`.
- **Dependencies:** Standard libs `bufio`, `bytes`, `io`, `os`, `strconv`, `strings`, `errors`, `fmt`.
- **Integration role:** Core shared logic consumed by lookup and idtools layers; used to interpret system account files and namespace mapping files.
- **Risks:** `parseLine/parseParts` intentionally ignore numeric conversion errors (can silently coerce bad fields to zero); unordered map iteration in `GetAdditionalGroups` yields nondeterministic output order; panic on unsupported pointer types in parser helper if misused by future edits.
- **Study notes:** `GetExecUser` treats numeric `user`/`group` as IDs, not names; validates against `minID..maxID` for 32-bit compatibility.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/user/user_fuzzer.go`
- **Purpose:** `gofuzz` entrypoint to fuzz parsers and user/group resolution paths.
- **Important symbols/configuration:** Build tag `gofuzz`; `FuzzUser`; helper `IsDivisbleBy` (typo preserved in name).
- **Dependencies:** `io`, `strings`; calls `ParsePasswdFilter`, `GetAdditionalGroups`, `GetExecUser`.
- **Integration role:** Test-only hardening surface to catch parser panics/crashes under malformed input.
- **Risks:** Fuzz harness quality issues: misspelled helper name, chunking assumes exact divisibility by 5, reuses `group` reader after one call (stateful reader interactions may reduce coverage realism).
- **Study notes:** Useful map of “high-risk parse paths” for targeted manual tests: passwd parsing, group lookup, and combined exec-user spec parsing.

