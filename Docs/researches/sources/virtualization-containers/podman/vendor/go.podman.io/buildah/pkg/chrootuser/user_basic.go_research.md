# Research: sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pkg/chrootuser/user_basic.go

Source group: `group-035583-8a5e3b7af637`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pkg/chrootuser/user.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pkg/chrootuser/user.go)
- **Purpose:** Public API for resolving container-scoped user/group identity from `userspec` and group spec strings.
- **Important symbols/config:**
  - `ErrNoSuchUser`: sentinel for missing `/etc/passwd` user.
  - `GetUser(rootdir, userspec)`: parses `[user|uid][:group|gid]`, resolves UID/GID/home.
  - `GetGroup(rootdir, groupspec)`: resolves group by name or numeric GID.
  - `GetAdditionalGroupsForUser(rootdir, userid)`: supplemental group lookup.
  - `LookupUIDInContainer(...)`: exported UID->(username,gid) wrapper.
- **Dependencies:** delegates all filesystem/account lookups to platform-specific `lookup*InContainer` helpers; uses `os/user` typed errors and `strconv/strings`.
- **Integration role:** main entrypoint used by higher-level Buildah/Podman logic that needs container `/etc/passwd` and `/etc/group` semantics instead of host lookups.
- **Risks:**
  - Numeric UID with no explicit group falls back to GID `0` if primary-group lookup fails (can silently broaden privilege assumptions).
  - Homedir failure falls back to `/`, potentially masking config issues.
  - Error wrapping prioritizes UID vs GID phase; callers may need to inspect wrapped cause carefully.
- **Study notes:** control flow is “parse fast path -> fallback textual lookup -> optional group override -> homedir lookup”; behavior intentionally permissive in some failure paths.

### [sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pkg/chrootuser/user_basic.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pkg/chrootuser/user_basic.go)
- **Purpose:** Non-Linux/FreeBSD stub implementation.
- **Important symbols/config:**
  - Build tag: `//go:build !linux && !freebsd`.
  - All lookup helpers return `"not supported"` errors.
- **Dependencies:** only `errors`.
- **Integration role:** keeps package compilable on unsupported OSes while forcing callers to handle runtime lookup failure.
- **Risks:** feature appears present at compile time but always fails at runtime on these platforms; callers must not assume user/group resolution works universally.
- **Study notes:** this file defines the portability boundary; real behavior lives in Unix-specific implementation.

### [sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pkg/chrootuser/user_unix.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pkg/chrootuser/user_unix.go)
- **Purpose:** Linux/FreeBSD implementation that reads container-local `/etc/passwd` and `/etc/group` via a chrooted helper process.
- **Important symbols/config:**
  - Build tag: `//go:build linux || freebsd`.
  - `openChrootedCommand = "chrootuser-open"` and `reexec.Register(...)` in `init()`.
  - `openChrootedFileMain()`: `chdir+chroot`, streams requested files to stdout.
  - Parsers: `parseNextPasswd`, `parseNextGroup`, `scanWithoutComments` (FreeBSD group comments support).
  - Global mutexes `lookupUser`, `lookupGroup` serialize scanner/parsing sections.
- **Dependencies:** `go.podman.io/storage/pkg/reexec`, `golang.org/x/sys/unix`, `os/exec`, `bufio`, `os/user`.
- **Integration role:** backend for all exported lookup APIs in `user.go`; isolates lookups to container rootfs without directly switching current process root.
- **Risks:**
  - `lookupAdditionalGroupsForUIDInContainer` uses `strings.Contains(grp.user, username)` against comma-separated member lists; can false-match substrings.
  - `bufio.Scanner` default token limit may fail on unusually long lines.
  - Spawns subprocesses per lookup; potential overhead under heavy repeated resolution.
  - Manual passwd/group parsing assumes classic field counts and format correctness.
- **Study notes:** design trades NSS completeness for deterministic file parsing inside rootfs; subprocess + chroot is a containment mechanism that avoids mutating parent process state.

