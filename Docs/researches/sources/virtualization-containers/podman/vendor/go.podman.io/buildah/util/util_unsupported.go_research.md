# Research: sources/virtualization-containers/podman/vendor/go.podman.io/buildah/util/util_unsupported.go

Source group: `group-035594-86e4d03207ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [types.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/go.podman.io/buildah/util/types.go)
- Purpose: Compatibility shim exposing default constants/vars from `buildah/define` via `util`.
- Important symbols/configuration:
  - `DefaultRuntime` mirrors `define.DefaultRuntime`.
  - `DefaultCapabilities` and `DefaultNetworkSysctl` are explicitly deprecated; comments direct callers to `containers/common/pkg/config`.
- Dependencies: only `go.podman.io/buildah/define`.
- Integration role: keeps older callers compiling while the real source of truth moved to config/common packages.
- Risks:
  - Continued use of deprecated vars can lock behavior to old defaults and bypass runtime config.
- Study notes:
  - Treat this file as API-backward-compat surface, not active logic.

## [util.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/go.podman.io/buildah/util/util.go)
- Purpose: Central utility layer for image-name resolution, local image lookup/tagging, runtime discovery, ID map conversions, env merging, mount ordering, error/log helpers, and policy context setup.
- Important symbols/configuration:
  - `DefaultTransport = "docker://"` fallback transport for non-local image references.
  - `RegistryDefaultPathPrefix` for single-component image names (`docker.io`/`index.docker.io` -> `library`).
  - Name-resolution pipeline: `resolveName` -> `ExpandNames` / `ResolveNameToReferences` / `VerifyTagName`.
  - Runtime lookup path: `Runtime()` checks `BUILDAH_RUNTIME`, then `config.Default().Engine.OCIRuntime`.
  - ID mapping helpers: `GetContainerIDs`, `GetHostIDs`, `GetHostRootIDs`.
  - Deprecated-arg APIs: `FindImage` and `AddImageNames` ignore the second string parameter.
- Dependencies:
  - Podman/Buildah stack (`libimage`, `storage`, `define`, `config`, image transports/reference/shortnames/signature).
  - OCI/runtime types (`specs-go`), digest parsing, docker errcode, logging (`logrus`), stdlib filesystem/syscall/path utilities.
- Integration role:
  - Bridges user-facing image strings and local/remote image references.
  - Encapsulates policy/runtime/config interactions to keep higher-level code simpler.
  - Provides cross-cutting helpers reused across build/pull/tag/run flows.
- Risks:
  - `TruncateString` truncates by bytes, not runes (possible UTF-8 split).
  - `resolveName` accepts truncated IDs with minimum length 3; ambiguity risk if IDs share prefixes.
  - `MergeEnv` assumes `KEY=VALUE` formatting; malformed entries with missing `=` still merge by whole token as key.
  - `FindLocalRuntime` depends on config runtime path ordering and filesystem state; failures may silently return empty path.
- Study notes:
  - Follow call chains around `resolveName` first; it drives most image-reference behavior.
  - Compare `Runtime()` vs `FindLocalRuntime()` semantics (logical runtime name vs concrete executable path).
  - Verify where deprecated signatures are still consumed before refactoring callers.

## [util_unix.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/go.podman.io/buildah/util/util_unix.go)
- Purpose: Unix-family implementation of ownership helpers.
- Important symbols/configuration:
  - Build tag: `linux || darwin || freebsd || netbsd`.
  - `UID(st os.FileInfo)` and `GID(st os.FileInfo)` cast `st.Sys()` to `*syscall.Stat_t`.
- Dependencies: `os`, `syscall`.
- Integration role: provides real numeric owner/group IDs where POSIX stat metadata exists.
- Risks:
  - Type assertion assumes `st.Sys()` is `*syscall.Stat_t`; non-standard `FileInfo` implementations could panic.
- Study notes:
  - This is selected by build tags; behavior differs from non-Unix fallback files.

## [util_unsupported.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/go.podman.io/buildah/util/util_unsupported.go)
- Purpose: Non-Linux fallback for cgroup-v2 mode check.
- Important symbols/configuration:
  - Build tag: `!linux`.
  - `IsCgroup2UnifiedMode()` always returns `(false, nil)`.
- Dependencies: none.
- Integration role: keeps API available on non-Linux targets without cgroup probing.
- Risks:
  - Callers may treat `false,nil` as definitive “not unified” rather than “unsupported on this platform.”
- Study notes:
  - Look for Linux-specific counterpart to understand full behavior on production Linux paths.

## [util_windows.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/go.podman.io/buildah/util/util_windows.go)
- Purpose: Non-Unix fallback ownership helpers.
- Important symbols/configuration:
  - Build tag: `!linux && !darwin` plus `_windows.go` filename constraint.
  - `UID(...)` and `GID(...)` always return `0`.
- Dependencies: `os`.
- Integration role: provides compile-time stubs where POSIX UID/GID extraction is not used/available.
- Risks:
  - Returning `0` can be misread as “root/system owner” if callers do not treat as placeholder semantics.
- Study notes:
  - Check callsites for assumptions that UID/GID are meaningful across platforms.

