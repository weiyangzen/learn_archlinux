# Research: sources/virtualization-containers/podman/pkg/lookup/lookup.go

Source group: `group-034729-4b95a3bd6797`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/pkg/lookup/lookup.go`

**Purpose**
- Provides container-rootfs-aware lookup helpers for users/groups by reading container `/etc/passwd` and `/etc/group` safely.
- Bridges Podman/libpod call sites to `moby/sys/user` parsing and resolution APIs, with optional overrides for alternate passwd/group locations and default exec user behavior.

**Important symbols and configuration**
- Constants:
  - `etcpasswd = "/etc/passwd"`
  - `etcgroup = "/etc/group"`
- `type Overrides`:
  - `DefaultUser *user.ExecUser`
  - `ContainerEtcPasswdPath string`
  - `ContainerEtcGroupPath string`
- `GetUserGroupInfo(containerMount, containerUser, override)`:
  - Resolves passwd/group paths (securely unless overridden), then calls `user.GetExecUserPath`.
  - If no `override.DefaultUser`, passes `nil` as default user (commented-out root default indicates intentional change/history).
- `GetContainerGroups(groups, containerMount, override)`:
  - Resolves group file path and maps `[]int` gids from `GetAdditionalGroupsPath` to `[]uint32` for libpod consumers.
- `GetUser(containerMount, userIDorName)` / `GetGroup(containerMount, groupIDorName)`:
  - Accept ID or name input.
  - Return first filtered match from parsed passwd/group.
  - Special fallback for numeric input: return struct with only `Uid`/`Gid` plus `ErrNoPasswdEntries`/`ErrNoGroupEntries`.

**Dependencies**
- `github.com/cyphar/filepath-securejoin`:
  - `SecureJoin(containerMount, path)` prevents path traversal/symlink escape when reading container files.
- `github.com/moby/sys/user`:
  - Core user/group parsing and lookup (`GetExecUserPath`, `GetAdditionalGroupsPath`, `ParsePasswdFileFilter`, `ParseGroupFileFilter`, error sentinels).
- `github.com/sirupsen/logrus`:
  - Debug logging for secure-join failures.
- Stdlib:
  - `strconv` for numeric detection.
  - `os.IsNotExist` for tolerated missing passwd/group files in read paths.

**Integration role**
- Likely used by container create/run flows that must compute runtime UID/GID/supplemental groups and resolve user/group selectors relative to container filesystem contents.
- Encapsulates secure path handling and normalizes return types expected by libpod layers (`[]uint32` gids).

**Risks / edge cases**
- Override paths bypass default constants and are fed into securejoin with `containerMount`; behavior depends on how absolute vs relative override paths are intended/validated upstream.
- `GetUserGroupInfo` default user is `nil`; caller expectations must align with `moby/sys/user` semantics when user is missing.
- `GetUser`/`GetGroup` treat missing passwd/group files as non-fatal (`os.IsNotExist` ignored), which can shift failure to sentinel “no entries” behavior.
- Numeric parse uses `strconv.Atoi`; negative or out-of-range values depend on downstream validation in `moby/sys/user`.
- Only first match is returned from filtered parse; duplicate names/IDs in malformed files are not surfaced.

**Study notes**
- Compare this file’s behavior against OCI/runc user-resolution expectations, especially default-user semantics when passwd/group absent.
- Verify callers correctly handle dual return style (`partial struct` + sentinel error) for numeric-but-missing lookups.
- Audit upstream handling of `Overrides` inputs to ensure no surprising path resolution behavior.

