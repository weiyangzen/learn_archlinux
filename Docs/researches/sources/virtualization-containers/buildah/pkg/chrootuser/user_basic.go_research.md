# Research: sources/virtualization-containers/buildah/pkg/chrootuser/user_basic.go

Source group: `group-027289-9011f6ca8e66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/pkg/chrootuser/user.go`

- **Purpose**
  - Public API layer for resolving user/group identity inside a container rootfs (`rootdir`) from `userspec` / `groupspec`.
  - Converts flexible input forms (`user`, `uid`, `user:group`, `uid:gid`, mixed) into numeric IDs plus home directory.

- **Important symbols / behavior**
  - `ErrNoSuchUser`: sentinel when UID lookup in passwd fails.
  - `GetUser(rootdir, userspec) (uid, gid, homedir, error)`:
    - Defaults empty user to `"0"`.
    - If `userspec` is numeric and no explicit group: tries primary GID lookup from passwd by UID; silently falls back to GID `0` on failure.
    - If `userspec` non-numeric: resolves username -> UID/GID.
    - If explicit group part exists: numeric parse first, else name lookup in group file.
    - Home dir lookup by UID; fallback to `"/"` if unavailable.
  - `GetGroup`: resolve group name or numeric gid.
  - `GetAdditionalGroupsForUser`: supplemental groups for UID.
  - `LookupUIDInContainer`: exported wrapper around internal UID lookup.

- **Dependencies**
  - stdlib: `os/user`, `strconv`, `strings`, `fmt`, `errors`.
  - Internal lookup functions implemented per-platform (`user_unix.go` or `user_basic.go`).

- **Integration role**
  - Entry point consumed by higher-level container runtime/build logic when preparing process credentials for chroot/container execution.

- **Risks / edge cases**
  - Silent GID fallback to `0` for numeric UID without group may mask misconfigured passwd.
  - Error precedence (`uerr` vs `gerr`) can hide one side’s failure details.
  - Comment typo (`/etc/passws`) indicates minor doc drift, not runtime bug.

- **Study notes**
  - Trace `GetUser` branches carefully; behavior differs significantly by numeric-vs-name and presence of `:group`.
  - Verify callers expect `homedir="/"` fallback and possible root-group fallback.

---

## FILE: `sources/virtualization-containers/buildah/pkg/chrootuser/user_basic.go`

- **Purpose**
  - Non-Linux/FreeBSD fallback implementation (`//go:build !linux && !freebsd`).

- **Important symbols / behavior**
  - All lookup helpers return `"not supported"` errors:
    - `lookupUserInContainer`, `lookupGroupInContainer`, `lookupGroupForUIDInContainer`,
      `lookupAdditionalGroupsForUIDInContainer`, `lookupUIDInContainer`, `lookupHomedirInContainer`.

- **Dependencies**
  - stdlib `errors` only.

- **Integration role**
  - Ensures package compiles on unsupported OSes while making runtime capability explicit.

- **Risks / edge cases**
  - Any caller using this package cross-platform must handle unsupported errors; otherwise identity resolution fails hard.

- **Study notes**
  - Build-tag split is the key compatibility mechanism; public API behavior depends on target OS.

---

## FILE: `sources/virtualization-containers/buildah/pkg/chrootuser/user_test.go`

- **Purpose**
  - Unit tests for group-file parsing helpers, especially comment skipping.

- **Important symbols / behavior**
  - `testGroupData`: sample `/etc/group` content with comment lines.
  - `TestParseStripComments`: validates `scanWithoutComments` skips comments/indented comments.
  - `TestParseNextGroup`: validates parsed entries (`lookupGroupEntry`) and EOF behavior (`nil`).

- **Dependencies**
  - stdlib: `bufio`, `strings`, `testing`.
  - external: `github.com/stretchr/testify/assert`.

- **Integration role**
  - Guards parser robustness for FreeBSD/Linux group parsing path used by runtime lookups.

- **Risks / gaps**
  - No tests for malformed lines, username matching behavior in supplemental groups, passwd parsing, or home-dir lookup.
  - No tests for platform fallback (`user_basic.go`) behavior.

- **Study notes**
  - Parsing correctness here directly affects group resolution reliability under `lookupGroupInContainer` and supplemental group discovery.

---

## FILE: `sources/virtualization-containers/buildah/pkg/chrootuser/user_unix.go`

- **Purpose**
  - Linux/FreeBSD implementation of identity lookup by reading chrooted `/etc/passwd` and `/etc/group`.

- **Important symbols / configuration**
  - Build tag: `//go:build linux || freebsd`.
  - Reexec command registration:
    - `openChrootedCommand = "chrootuser-open"`
    - `init()` registers `openChrootedFileMain` via `reexec.Register`.
  - `openChrootedFileMain`:
    - `chdir` + `chroot` into target rootdir, outputs requested file contents to stdout.
  - Parser helpers:
    - `scanWithoutComments`, `parseNextPasswd`, `parseNextGroup`.
  - Lookup helpers:
    - `lookupUserInContainer`, `lookupGroupForUIDInContainer`,
      `lookupAdditionalGroupsForUIDInContainer`,
      `lookupGroupInContainer`, `lookupUIDInContainer`, `lookupHomedirInContainer`.
  - Global mutexes:
    - `lookupUser`, `lookupGroup` serialize scanner-based lookups.

- **Dependencies**
  - stdlib: `bufio`, `flag`, `fmt`, `io`, `os`, `os/exec`, `os/user`, `strconv`, `strings`, `sync`.
  - external:
    - `go.podman.io/storage/pkg/reexec`
    - `golang.org/x/sys/unix` (for `Chdir`, `Chroot`).

- **Integration role**
  - Core low-level mechanism enabling host process to inspect container filesystem account databases safely-ish through a chrooted helper subprocess.

- **Risks / edge cases**
  - Supplemental group check uses `strings.Contains(grp.user, username)`; can false-match substrings (`"ann"` matches `"joann"`).
  - `bufio.Scanner` default token limit may truncate unusually long lines.
  - Parsing is strict on field counts; malformed entries are skipped as `nil` termination points in current logic.
  - Multiple lookups spawn subprocesses each time; potential performance overhead.
  - Chroot helper assumes privileged/compatible execution environment.

- **Study notes**
  - Reexec pattern is central: lookup does not parse host `/etc/*`, only chrooted files.
  - For correctness review, focus on membership parsing and malformed-line handling in `parseNext*` loops.


