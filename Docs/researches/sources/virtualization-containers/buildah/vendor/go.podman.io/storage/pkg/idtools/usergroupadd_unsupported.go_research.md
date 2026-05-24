# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/idtools/usergroupadd_unsupported.go

Source group: `group-028039-bb5e0635263e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/idtools/idtools.go`
- **Purpose:** Core UID/GID mapping and ownership utilities for container user namespaces, plus cross-platform-safe ownership metadata via `user.containers.override_stat` xattr.
- **Important symbols/config:** `IDMap`, `IDPair`, `IDMappings`; `RawToHost`/`RawToContainer`; `GetRootUIDGID`; `IsContiguous`; `subuidFileName=/etc/subuid`, `subgidFileName=/etc/subgid`; overflow IDs from `/proc/sys/kernel/overflow{uid,gid}`; xattr key `ContainersOverrideXattr`.
- **Dependencies:** stdlib (`os`, `syscall`, `runtime`, `sync`, `slices`, etc.), `github.com/sirupsen/logrus`, `go.podman.io/storage/pkg/system`.
- **Integration role:** Central API used by storage/extraction/chown flows to translate IDs and apply ownership consistently across host/container mappings and Darwin emulation path.
- **Risks:** `IsContiguous` sorts input slice in place (caller-visible mutation); mapping lookup is linear per access; fallback overflow mapping in `ToHostOverflow` can mask bad mapping configs; parsing xattr/types must stay backward-compatible.
- **Study notes:** Read `ToHost` vs `ToHostOverflow` behavior differences carefully; Darwin path (`SafeChown`/`SafeLchown`) stores intended ownership in xattr and applies host UID/GID instead.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/idtools/idtools_supported.go`
- **Purpose:** Linux+cgo+libsubid fast path for subordinate ID range lookup through `libsubid`.
- **Important symbols/config:** Build tag `linux && cgo && libsubid`; `readSubid(username,isUser)`; wrappers `readSubuid`/`readSubgid`; `onceInit` for `subid_init`.
- **Dependencies:** cgo to `<shadow/subid.h>` and `-l subid`; `os/user`; `unsafe`; `sync`.
- **Integration role:** Replaces file parsing with system library lookups when available, improving compatibility with NSS/libsubid-backed setups.
- **Risks:** `username=="ALL"` explicitly unsupported (affects callers expecting aggregate scan); one-time `C.CString("storage")` not freed (tiny process-lifetime leak); negative/zero return handling depends on libsubid semantics.
- **Study notes:** ABI compatibility macros (`SUBID_ABI_MAJOR`) indicate support for multiple libsubid API versions.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/idtools/idtools_unix.go`
- **Purpose:** Unix (non-Windows) filesystem/user/group helpers: mkdir+chown semantics, permission checks, and passwd/group lookup fallback to `getent`.
- **Important symbols/config:** `mkdirAs(...)`; `CanAccess`/`accessible`; `LookupUser/UID/Group/GID`; `callGetent`; cached `getentCmd` via `entOnce`.
- **Dependencies:** `go.podman.io/storage/pkg/fileutils`, `go.podman.io/storage/pkg/system`, `github.com/moby/sys/user`, stdlib `syscall`, `filepath`, `io`.
- **Integration role:** Bridges low-level host account resolution and permission checks used by ID mapping setup and storage path creation.
- **Risks:** `mkdirAs` requires absolute path when `mkAll=true`; `callGetent` returns empty-string error if `getent` missing (poor diagnostics); external command execution path introduces env/tooling dependency.
- **Study notes:** Lookup functions intentionally do local file parsing first, then NSS-aware `getent` fallback for LDAP/SSSD-like environments.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/idtools/idtools_unsupported.go`
- **Purpose:** Fallback subordinate ID readers when libsubid/cgo/Linux support is absent.
- **Important symbols/config:** Build tag `!linux || !libsubid || !cgo`; `readSubuid/readSubgid` delegate to `parseSubidFile`.
- **Dependencies:** Internal `parseSubidFile` in `idtools.go`.
- **Integration role:** Ensures portability by preserving basic `/etc/subuid` and `/etc/subgid` parsing behavior.
- **Risks:** Limited to local files; no libsubid/NSS-backed resolution.
- **Study notes:** This path is required for features like `"ALL"` range scans used by range allocation logic.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/idtools/idtools_windows.go`
- **Purpose:** Windows stubs for mkdir/access where UID/GID model does not apply.
- **Important symbols/config:** Build tag `windows`; `mkdirAs` wraps `os.MkdirAll`; `CanAccess` always returns `true`.
- **Dependencies:** stdlib `os`.
- **Integration role:** Keeps API surface consistent across platforms while no-op’ing ownership semantics.
- **Risks:** Semantic mismatch for callers expecting real ownership/access enforcement.
- **Study notes:** Ownership-sensitive logic must be guarded by platform behavior upstream.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/idtools/parser.go`
- **Purpose:** Parses string-form ID map triples into `[]IDMap`.
- **Important symbols/config:** `ParseIDMap`, helper `parseTriple`; accepted format is colon-separated triples, supports multiple triples in one string.
- **Dependencies:** stdlib `strconv`, `strings`, `math`, `math/bits`.
- **Integration role:** Input normalization for CLI/config-provided mapping specs before kernel/userns usage.
- **Risks:** Returns generic malformed-setting error (`stdErr`) even when parse cause is specific; strict triple grouping rejects malformed mixed input early.
- **Study notes:** Includes explicit 32-bit overflow guard (`bits.UintSize == 32`) before casting to `int`.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/idtools/usergroupadd_linux.go`
- **Purpose:** Linux helper to create system user/group and ensure subordinate UID/GID ranges exist.
- **Important symbols/config:** `AddNamespaceRangesUser`; `addUser`; `createSubordinateRanges`; `findNextUIDRange/findNextGIDRange`; defaults `defaultRangeLen=65536`, `defaultRangeStart=100000`; command selection `adduser` vs `useradd`.
- **Dependencies:** internal `resolveBinary`, `execCmd`, `readSubuid/readSubgid`; `go.podman.io/storage/pkg/regexp`.
- **Integration role:** Bootstraps host account prerequisites for rootless/userns container operation.
- **Risks:** Depends on host binaries (`adduser`/`useradd`/`usermod`/`id`) and their output format; overlap logic in `wouldOverlap` is simplistic interval check; race potential if concurrent processes allocate ranges simultaneously.
- **Study notes:** Uses `"ALL"` scan of existing ranges to choose next block start, then applies via `usermod -v/-w`.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/idtools/usergroupadd_unsupported.go`
- **Purpose:** Non-Linux stub for user/group namespace range creation.
- **Important symbols/config:** Build tag `!linux`; `AddNamespaceRangesUser` always errors.
- **Dependencies:** stdlib `fmt`.
- **Integration role:** Explicitly disables Linux-specific account provisioning on unsupported OSes.
- **Risks:** Callers must handle unsupported-platform failures gracefully.
- **Study notes:** Error path is intentional; no fallback emulation provided.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/idtools/utils_unix.go`
- **Purpose:** Unix command helpers: secure-ish binary resolution and command execution wrapper.
- **Important symbols/config:** `resolveBinary` (`LookPath` + `EvalSymlinks` + basename check); `execCmd` (`exec.Command(...).CombinedOutput()`).
- **Dependencies:** stdlib `os/exec`, `path/filepath`, `fmt`.
- **Integration role:** Shared utility for account lookup helpers and user/range provisioning commands.
- **Risks:** Basename equality is a weak trust check (does not verify package/vendor provenance); `CombinedOutput` merges stdout/stderr, so parsers must tolerate mixed output.
- **Study notes:** `resolveBinary` is used to pin discovered tool path once and avoid accidental alias mismatches.

