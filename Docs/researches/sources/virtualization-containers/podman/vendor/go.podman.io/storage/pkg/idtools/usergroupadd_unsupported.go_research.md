# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/idtools/usergroupadd_unsupported.go

Source group: `group-035768-33b475dd6d28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/idtools/idtools.go`
- **Purpose:** Core ID-mapping and ownership utility layer for container/user-namespace flows: map UID/GID between host/container, create/chown directories, parse `/etc/subuid`/`/etc/subgid`, and encode/decode `user.containers.override_stat` xattrs.
- **Important symbols/config:**
  - `IDMap`, `IDPair`, `IDMappings` (main mapping types).
  - `RawToHost`, `RawToContainer`, `GetRootUIDGID`, `ToHost`, `ToHostOverflow`, `ToContainer`.
  - `subuidFileName`/`subgidFileName` constants (`/etc/subuid`, `/etc/subgid`).
  - `ContainersOverrideXattr` and `Stat` + format/parse helpers.
  - Overflow UID/GID cache via `/proc/sys/kernel/overflow{uid,gid}` with fallback `65534`.
- **Dependencies:** stdlib (`os`, `syscall`, `slices`, `cmp`, etc.), `github.com/sirupsen/logrus`, internal `go.podman.io/storage/pkg/system`.
- **Integration role:** Shared foundation used by platform-specific files (`mkdirAs`, subid readers) and by higher storage/container setup paths needing stable namespace ID translation and file metadata overrides.
- **Risks:**
  - `IsContiguous` sorts the input slice in place (side effect for callers).
  - `parseSubidFile` is strict (`len(parts)!=3` fails whole parse) and can break on malformed lines.
  - `ToHostOverflow` hides mapping failures by design (logs debug, substitutes overflow IDs).
  - Darwin path depends on xattr emulation behavior, not true ownership.
- **Study notes:** Trace call paths from `NewIDMappings` and `Safe{,L}Chown`; these are likely high-impact for rootless/container portability bugs.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/idtools/idtools_supported.go`
- **Purpose:** Linux+cgo+libsubid implementation for reading subordinate UID/GID ranges through `libsubid` instead of text parsing.
- **Important symbols/config:**
  - Build tag: `linux && cgo && libsubid`.
  - cgo link: `#cgo LDFLAGS: -l subid`.
  - `readSubid(username, isUser)` with fallback lookup by username then numeric uid string.
  - `onceInit` ensures one-time `subid_init`.
- **Dependencies:** cgo C bindings (`shadow/subid.h`, `stdlib`), Go `os/user`, `sync`, `unsafe`.
- **Integration role:** Overrides `readSubuid`/`readSubgid` used by `NewIDMappings` and user/group range management.
- **Risks:**
  - `C.CString("storage")` passed to `subid_init` is not freed (small one-time leak).
  - `"ALL"` unsupported here (contrasts with file-parse backend), so behavior differs by build.
  - Requires runtime libsubid availability/ABI compatibility.
- **Study notes:** Compare behavior with `idtools_unsupported.go` when debugging environment-specific subid resolution differences.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/idtools/idtools_unix.go`
- **Purpose:** Non-Windows filesystem/user/group helpers: directory creation+chown semantics, access checks, and passwd/group lookup with `getent` fallback.
- **Important symbols/config:**
  - `mkdirAs(path, mode, ownerUID, ownerGID, mkAll, chownExisting)`.
  - `CanAccess` and `accessible` (execute-bit based).
  - `LookupUser/UID/Group/GID` with local parse first, then `callGetent`.
  - `entOnce`/`getentCmd` cache resolved `getent` path.
- **Dependencies:** `github.com/moby/sys/user`, internal `fileutils`, internal `system`, stdlib `os`, `filepath`, `syscall`.
- **Integration role:** Supplies platform backend used by top-level APIs in `idtools.go` (`Mkdir*`, identity lookups) for Unix-like hosts.
- **Risks:**
  - `mkdirAs` requires absolute path when `mkAll=true`.
  - If `getent` is missing, returns `fmt.Errorf("")` (empty error message).
  - Access check is simple mode-bit logic; ignores ACLs/capabilities.
- **Study notes:** Good file for behavior differences between rootless hosts with NSS/LDAP vs local `/etc/passwd` only.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/idtools/idtools_unsupported.go`
- **Purpose:** Fallback subid readers when not `linux+cgo+libsubid`.
- **Important symbols/config:** Build tag `!linux || !libsubid || !cgo`; `readSubuid/readSubgid` delegate to `parseSubidFile`.
- **Dependencies:** Core parser in `idtools.go`.
- **Integration role:** Keeps subid support functional via `/etc/subuid`/`/etc/subgid` parsing in restricted builds.
- **Risks:** Behavior divergence from libsubid path (notably supports `"ALL"` and strict file-format parsing).
- **Study notes:** Essential for portability debugging across distro/build configurations.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/idtools/idtools_windows.go`
- **Purpose:** Windows stubs for UID/GID-centric functions.
- **Important symbols/config:** Build tag `windows`; `mkdirAs` just `os.MkdirAll`; `CanAccess` always `true`.
- **Dependencies:** stdlib `os`.
- **Integration role:** Satisfies package API on Windows where Unix ownership model is unavailable.
- **Risks:** Semantics are intentionally lossy vs Unix; code expecting strict UID/GID access checks may behave differently.
- **Study notes:** Treat Windows behavior as compatibility shim, not equivalent security/ownership enforcement.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/idtools/parser.go`
- **Purpose:** Parse CLI/config ID map specs into `[]IDMap`.
- **Important symbols/config:**
  - `ParseIDMap(mapSpec []string, mapSetting string)`.
  - Triple parser `parseTriple(container:host:size)`.
  - 32-bit safety guard via `bits.UintSize` and `math.MaxInt32`.
- **Dependencies:** stdlib `strconv`, `strings`, `math`, `math/bits`, `fmt`.
- **Integration role:** Input normalization layer for user-provided mapping settings before runtime mapping logic.
- **Risks:** Returns generic `stdErr` on parse failure, hiding exact failing token; malformed spec causes full failure.
- **Study notes:** Mapping format allows multiple triples packed in one colon-separated string (`len(idSpec)%3==0` logic).

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/idtools/usergroupadd_linux.go`
- **Purpose:** Linux-only creation of system user/group and subordinate ID ranges for namespace mapping.
- **Important symbols/config:**
  - `AddNamespaceRangesUser`.
  - Command selection once: `adduser` preferred, else `useradd`.
  - Subrange defaults: `defaultRangeLen=65536`, `defaultRangeStart=100000`.
  - Range assignment via `usermod -v` (subuid) / `usermod -w` (subgid).
- **Dependencies:** stdlib, internal `regexp` wrapper, `execCmd`, `resolveBinary`, subid readers.
- **Integration role:** Provisioning utility for environments lacking preconfigured subuid/subgid entries.
- **Risks:**
  - Depends on distro tools and command flags compatibility.
  - `wouldOverlap` boundary math should be reviewed for off-by-one semantics.
  - Concurrent external edits to `/etc/subuid`/`/etc/subgid` could race with “find next range” logic.
- **Study notes:** High operational impact area; test on multiple distributions if modifying.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/idtools/usergroupadd_unsupported.go`
- **Purpose:** Non-Linux stub for namespace-range user creation.
- **Important symbols/config:** Build tag `!linux`; `AddNamespaceRangesUser` returns unsupported error.
- **Dependencies:** stdlib `fmt`.
- **Integration role:** Explicitly blocks unsupported provisioning paths on non-Linux.
- **Risks:** Callers must handle failure cleanly or feature gates need to prevent invocation.
- **Study notes:** Useful sentinel for platform capability checks.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/idtools/utils_unix.go`
- **Purpose:** Unix command helpers for binary resolution and subprocess execution.
- **Important symbols/config:**
  - `resolveBinary` validates symlink-resolved basename matches expected command.
  - `execCmd` wraps `exec.Command(...).CombinedOutput()`.
- **Dependencies:** stdlib `os/exec`, `filepath`, `fmt`.
- **Integration role:** Shared utility underpinning user/group management and `getent` fallback paths.
- **Risks:** Basename validation may reject wrapper setups intentionally exposing alternative binary names.
- **Study notes:** Central chokepoint for command execution; good hook for future hardening (timeouts/context).

