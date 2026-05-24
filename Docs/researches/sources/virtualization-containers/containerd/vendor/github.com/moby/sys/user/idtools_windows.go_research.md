# Research: sources/virtualization-containers/containerd/vendor/github.com/moby/sys/user/idtools_windows.go

Source group: `group-028924-24c40be006d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/moby/sys/user/LICENSE`
- **Purpose:** Declares Apache License 2.0 terms for the vendored `moby/sys/user` package.
- **Important symbols/configuration:** Core sections are copyright/patent grants, redistribution conditions (`LICENSE` + notice retention + modified-file notices), patent-termination clause, warranty/liability disclaimers.
- **Dependencies:** None at code level; this is legal metadata consumed by distribution/compliance processes.
- **Integration role:** Governs how this vendored code can be reused, modified, and redistributed inside containerd.
- **Risks:** Compliance risk if redistributors omit required notices or attribution handling (`NOTICE` behavior, if present upstream). Patent license can terminate on patent litigation.
- **Study notes:** For packaging/release review, verify license files are preserved in source/binary distributions and any local modifications are clearly marked.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/moby/sys/user/idtools.go`
- **Purpose:** High-level UID/GID mapping utilities plus directory-creation APIs that apply ownership semantics.
- **Important symbols/configuration:**
  - `MkdirOpt`, `WithOnlyNew`, `MkdirAllAndChown`, `MkdirAndChown`
  - Mapping helpers: `toContainer`, `toHost`, `getRootUIDGID`
  - `IdentityMapping` with `RootPair`, `ToHost`, `ToContainer`, `Empty`
- **Dependencies:** `os`, `fmt`, and platform-specific `mkdirAs` implementation.
- **Integration role:** Core bridge between container IDs and host IDs; also centralizes directory-creation/chown behavior used by higher-level runtime/setup code.
- **Risks:** Mapping errors when IDs are outside configured ranges; subtle behavior in `ToHost` where root pair is treated specially; callers must handle returned errors to avoid incorrect ownership assumptions.
- **Study notes:** Verify call sites expect `WithOnlyNew` semantics and understand difference between `MkdirAllAndChown` vs `MkdirAndChown`.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/moby/sys/user/idtools_unix.go`
- **Purpose:** Unix implementation for `mkdirAs`, permissions setting, and subuid/subgid-based identity-map construction.
- **Important symbols/configuration:**
  - Build tag `!windows`
  - `mkdirAs` path creation/chown flow with `mkAll` and `onlyNew`
  - `setPermissions` avoids redundant `chown`/`chmod` (notably NFS-sensitive)
  - `LoadIdentityMapping`, `lookupSubRangesFile` using `/etc/subuid` and `/etc/subgid`
- **Dependencies:** `os`, `filepath`, `syscall`, `strconv`; internal `LookupUser`, `ParseSubIDFileFilter`, `IDMap`.
- **Integration role:** Converts host user delegation data into container namespace mappings; applies filesystem ownership during directory setup.
- **Risks:** Hard dependency on local files (`/etc/subuid`, `/etc/subgid`) and matching user entries; type assertion `stat.Sys().(*syscall.Stat_t)` assumes Unix stat shape; mapping absence is a hard error in `lookupSubRangesFile`.
- **Study notes:** Important for rootless/userns flows. Review behavior when directories already exist and when `onlyNew=true`.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/moby/sys/user/idtools_windows.go`
- **Purpose:** Windows stub for `mkdirAs`.
- **Important symbols/configuration:** `mkdirAs` ignores UID/GID/mode inputs and calls `os.MkdirAll(path, 0)`.
- **Dependencies:** `os`.
- **Integration role:** Preserves API compatibility across platforms while deferring ownership handling elsewhere on Windows.
- **Risks:** Permission/ownership arguments are intentionally no-op; cross-platform callers must not assume Unix ownership semantics on Windows.
- **Study notes:** This is deliberate minimal behavior, not feature parity.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/moby/sys/user/lookup_unix.go`
- **Purpose:** Unix account/group lookup helpers against passwd/group files and current-process identity maps.
- **Important symbols/configuration:**
  - Build tags for Unix-like OSes
  - Constants: `unixPasswdPath=/etc/passwd`, `unixGroupPath=/etc/group`
  - `LookupUser/LookupUid/LookupGroup/LookupGid`
  - `CurrentUser`, `CurrentGroup`, `CurrentUserSubUIDs`, `CurrentUserSubGIDs`
  - `CurrentProcessUIDMap`, `CurrentProcessGIDMap` via `/proc/self/*_map`
- **Dependencies:** `golang.org/x/sys/unix`, local parsers (`ParsePasswdFilter`, `ParseGroupFilter`, `ParseSubIDFileFilter`, `ParseIDMapFile`).
- **Integration role:** Supplies runtime identity discovery and lookup primitives consumed by mapping/permission logic.
- **Risks:** File-path assumptions (`/etc/*`, `/proc/self/*_map`) may fail in constrained environments; first-match-wins behavior can hide duplicate entries.
- **Study notes:** Distinguish “not found” (`ErrNoPasswdEntries`/`ErrNoGroupEntries`) from file-open/parse errors.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/moby/sys/user/user.go`
- **Purpose:** Main parsing and resolution library for passwd/group/subid/idmap data plus exec-user/group resolution.
- **Important symbols/configuration:**
  - Data types: `User`, `Group`, `SubID`, `IDMap`, `ExecUser`
  - Errors/range constraints: `ErrNoPasswdEntries`, `ErrNoGroupEntries`, `ErrRange`, `minID=0`, `maxID=2^31-1`
  - Parsers: `ParsePasswd*`, `ParseGroup*`, `ParseSubID*`, `ParseIDMap*`
  - Resolution APIs: `GetExecUser*`, `GetAdditionalGroups*`
  - Internal parsing helpers: `parseLine`, `parseParts`
- **Dependencies:** Standard I/O/parsing packages; used by Unix lookup/mapping code.
- **Integration role:** Foundational parser and identity-resolution layer used by higher-level container runtime user/group setup.
- **Risks:** Numeric conversion errors in `parseParts` are intentionally ignored, which can silently zero malformed numeric fields; group result ordering from map iteration in `GetAdditionalGroups` is non-deterministic; duplicate passwd/group matches resolve to first entry only.
- **Study notes:** Key file for behavior correctness. Test edge cases: missing readers, numeric-only specs, range violations, malformed lines, duplicate entries.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/moby/sys/user/user_fuzzer.go`
- **Purpose:** Fuzz entrypoint (build-tagged) exercising parser/resolution surfaces with segmented random input.
- **Important symbols/configuration:**
  - Build tag `gofuzz`
  - `FuzzUser` splits input into 5 equal chunks, feeds `ParsePasswdFilter`, `GetAdditionalGroups`, `GetExecUser`
  - Helper `IsDivisbleBy` (typo in name retained in source)
- **Dependencies:** `io`, `strings`, and target APIs in `user.go`.
- **Integration role:** Security/robustness tooling for parser hardening; excluded from normal builds.
- **Risks:** Limited coverage shape (requires `len%5==0`); no assertions beyond crash-freedom; may miss semantic bugs.
- **Study notes:** Good starting point for extending fuzz corpora toward malformed long lines, extreme IDs, and mixed numeric/name specs.

