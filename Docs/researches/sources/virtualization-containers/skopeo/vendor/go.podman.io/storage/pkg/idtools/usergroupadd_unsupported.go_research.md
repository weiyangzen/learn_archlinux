# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/idtools/usergroupadd_unsupported.go

Source group: `group-037576-a5b82392882b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `idtools.go`
- **Purpose:** Core ID-mapping and ownership utility layer for container storage. It translates UID/GID between host and container namespaces, creates/chowns directories, and handles override xattrs for platforms (notably Darwin) where real UID/GID behavior differs.
- **Important symbols/config:**
  - `IDMap`, `IDPair`, `IDMappings` are the main data structures.
  - `RawToContainer`, `RawToHost`, `GetRootUIDGID`, `ToHost`, `ToHostOverflow`, `ToContainer`.
  - Subid constants: `subuidFileName=/etc/subuid`, `subgidFileName=/etc/subgid`.
  - Override xattr: `ContainersOverrideXattr="user.containers.override_stat"`.
  - Overflow IDs cached from `/proc/sys/kernel/overflow{uid,gid}` with fallback `65534`.
- **Dependencies:** stdlib (`os`, `user`, `syscall`, `runtime`, `slices`, `cmp`), `logrus`, `go.podman.io/storage/pkg/system`.
- **Integration role:** Central logic used by OS-specific files (`mkdirAs`, subid readers) and by callers that need namespace-safe filesystem ownership behavior.
- **Risks/edge cases:**
  - `parseSubidFile` is strict (`name:start:length`), malformed lines fail hard.
  - `IsContiguous` sorts input slice in place (caller-visible mutation risk).
  - `ToHostOverflow` hides mapping failures by substituting overflow IDs (good for robustness, but can mask config issues).
  - Darwin path depends on xattr encode/decode correctness (`parseOverrideXattr`).
- **Study notes:** Follow call chain `NewIDMappings -> readSubuid/readSubgid -> createIDMap`; then `SafeChown/SafeLchown` for host FS side effects.

### `idtools_supported.go`
- **Purpose:** Linux+cgo+libsubid backend for reading subordinate ID ranges via `libsubid` instead of parsing files directly.
- **Important symbols/config:**
  - Build tag: `linux && cgo && libsubid`.
  - cgo link: `#cgo LDFLAGS: -l subid`.
  - `readSubid(username, isUser)` with `subid_get_uid_ranges` / `subid_get_gid_ranges`.
  - `onceInit` ensures one-time `subid_init("storage", stderr)`.
- **Dependencies:** cgo (`shadow/subid.h`), `os/user`, `unsafe`, `sync`.
- **Integration role:** Preferred subid source when available; wired into `readSubuid`/`readSubgid` used by mapping/user-range creation logic.
- **Risks/edge cases:**
  - Explicitly rejects `"ALL"` (`username ALL not supported`), unlike file parser backend.
  - Uses C memory allocation/free boundaries; correctness depends on libsubid contract.
  - Silent fallback from name lookup to numeric UID string lookup can obscure naming issues.
- **Study notes:** Compare behavior with unsupported backend for `"ALL"` callers (`findNextUIDRange/GIDRange` path).

### `idtools_unix.go`
- **Purpose:** Non-Windows filesystem/user/group helpers: mkdir+chown behavior, access checks, user/group lookup with `getent` fallback.
- **Important symbols/config:**
  - Build tag: `!windows`.
  - `mkdirAs` supports `mkAll` + `chownExisting` semantics.
  - `CanAccess` + `accessible` check execute bit for owner/group/other.
  - Lookup APIs: `LookupUser`, `LookupUID`, `LookupGroup`, `LookupGID`.
  - `callGetent` caches resolved `getent` path (`entOnce`, `getentCmd`).
- **Dependencies:** `github.com/moby/sys/user`, `fileutils`, `system`, external command `getent`.
- **Integration role:** Implements platform behavior behind high-level wrappers in `idtools.go`; also resolves identity data in mixed NSS environments.
- **Risks/edge cases:**
  - `mkdirAs` requires absolute path for `mkAll=true`.
  - If `getent` missing, `callGetent` returns empty-message error (`fmt.Errorf("")`), poor diagnosability.
  - `callGetent` error mapping depends on exit-code extraction.
- **Study notes:** `resolveBinary`/`execCmd` live in `utils_unix.go`; these helpers are shared with user/group creation flow.

### `idtools_unsupported.go`
- **Purpose:** Fallback subid reader for platforms/builds without linux+cgo+libsubid.
- **Important symbols/config:**
  - Build tag: `!linux || !libsubid || !cgo`.
  - `readSubuid/readSubgid` delegate to `parseSubidFile`.
- **Dependencies:** `idtools.go` parser and `/etc/subuid` `/etc/subgid` constants.
- **Integration role:** Keeps mapping creation functional without libsubid.
- **Risks/edge cases:** Behavior differs from libsubid backend (notably supports `"ALL"` scans); parser strictness can cause failures on unexpected file formats.
- **Study notes:** Important for portability and for tests running without cgo/libsubid.

### `idtools_windows.go`
- **Purpose:** Windows stubs where UID/GID semantics are not meaningful.
- **Important symbols/config:**
  - Build tag: `windows`.
  - `mkdirAs` ignores ownership params and does `os.MkdirAll`.
  - `CanAccess` always returns `true`.
- **Dependencies:** stdlib `os`.
- **Integration role:** Satisfies cross-platform API shape while no-oping Unix ownership logic.
- **Risks/edge cases:** Callers expecting real permission checks/ownership enforcement may get permissive behavior.
- **Study notes:** Review consumers for assumptions about `CanAccess` strictness.

### `parser.go`
- **Purpose:** Parses CLI/config ID map specs into `[]IDMap`.
- **Important symbols/config:**
  - `ParseIDMap(mapSpec []string, mapSetting string)`.
  - Triple format `container:host:size`, supports multiple triples in one colon-delimited string.
  - 32-bit overflow guard using `bits.UintSize` and `math.MaxInt32`.
- **Dependencies:** stdlib `strconv`, `strings`, `math`, `math/bits`.
- **Integration role:** Input boundary from user/config strings into internal mapping structs.
- **Risks/edge cases:**
  - Returns a generic malformed-setting error (`stdErr`) on parse failures, losing specific field details.
  - Empty entries are silently skipped.
- **Study notes:** Validate expectations around multi-triple syntax (`len(idSpec)%3==0`), especially from CLI flags.

### `usergroupadd_linux.go`
- **Purpose:** Linux-only creation of a system user/group plus subordinate UID/GID ranges for namespace mapping.
- **Important symbols/config:**
  - `AddNamespaceRangesUser(name)` orchestration entrypoint.
  - Chooses `adduser` or `useradd` once (`once`, `userCommand`).
  - Uses `id` output regex (`idOutRegexp`) to extract uid/gid.
  - Range defaults: `defaultRangeLen=65536`, `defaultRangeStart=100000`.
  - `createSubordinateRanges` uses `usermod -v` (subuid), `usermod -w` (subgid).
- **Dependencies:** `resolveBinary`, `execCmd`, subid readers, delayed regexp package.
- **Integration role:** Bootstraps service/system identities required by container storage/userns workflows.
- **Risks/edge cases:**
  - External command dependency chain (`adduser/useradd/usermod/id`) and distro variance.
  - Overlap detection (`wouldOverlap`) is simple and may miss nuanced allocation policies.
  - If libsubid backend is active, `"ALL"` support mismatch can affect range scanning functions.
- **Study notes:** Critical operational path; test on target distro with real `/etc/subuid`/`/etc/subgid` states.

### `usergroupadd_unsupported.go`
- **Purpose:** Non-Linux stub for user/group namespace-range creation.
- **Important symbols/config:**
  - Build tag: `!linux`.
  - `AddNamespaceRangesUser` always returns unsupported error.
- **Dependencies:** stdlib `fmt`.
- **Integration role:** Explicitly blocks unsupported flow on non-Linux.
- **Risks/edge cases:** Callers must handle this error path gracefully in cross-platform code.
- **Study notes:** Confirm upstream callers gate this by OS/capability.

### `utils_unix.go`
- **Purpose:** Unix helper utilities for binary resolution and command execution.
- **Important symbols/config:**
  - Build tag: `!windows`.
  - `resolveBinary`: `LookPath` + `EvalSymlinks`, then basename equality check.
  - `execCmd`: thin wrapper over `exec.Command(...).CombinedOutput()`.
- **Dependencies:** stdlib `os/exec`, `filepath`.
- **Integration role:** Shared plumbing for `getent` lookups and user/group management commands.
- **Risks/edge cases:**
  - Strict basename check can reject valid wrapped/symlinked tooling setups.
  - `CombinedOutput` merges stderr/stdout; parsing logic in callers must tolerate mixed output.
- **Study notes:** Small but security-relevant gate; review assumptions about symlink resolution in constrained/container hosts.

