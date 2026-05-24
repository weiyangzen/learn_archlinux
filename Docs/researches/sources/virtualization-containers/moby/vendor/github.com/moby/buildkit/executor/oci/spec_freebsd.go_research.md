# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/oci/spec_freebsd.go

Source group: `group-033560-0caf94519d51`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/oci/hosts.go`
- **Purpose**: Creates `/etc/hosts` content for build containers, with optional extra host mappings and hostname override.
- **Key symbols/config**: `defaultHostname`, `GetHostsFile`, `makeHostsFile`, `initHostsFile`; shared `g.Do(...)` singleflight-style dedupe (package-level var from `resolvconf.go`).
- **Dependencies**: `executor.HostIP`, `identity.NewID()`, `user.IdentityMapping`, `os.Root` scoped FS ops, `pkg/errors`.
- **Integration role**: Produces a hostfile name plus cleanup callback used later by OCI spec mount generation.
- **Risks**:
  - Package-global dedupe group/state coupling across file generators can be subtle.
  - In `makeHostsFile`, if target already exists it returns empty name (`""`) rather than `name`; likely harmless for default path flow, but fragile for custom-name flow.
  - Cleanup ignores remove/close errors.
- **Study notes**: Pattern is atomic write (`.tmp` + `rename`) + optional `chown` for userns/idmap correctness.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/oci/mounts.go`
- **Purpose**: Small mount utilities for spec post-processing.
- **Key symbols/config**: `withRemovedMount`, `hasPrefix`, `dedupMounts`.
- **Dependencies**: containerd OCI `SpecOpts`, OCI runtime `specs.Mount`.
- **Integration role**: Used by Linux security/process-mode helpers and main `GenerateSpec` to sanitize/override mounts.
- **Risks**:
  - `dedupMounts` is last-write-wins by destination; earlier mount options are silently replaced.
  - Prefix logic depends on cleaned paths; edge behavior around root handled explicitly.
- **Study notes**: This file defines mount conflict semantics central to final mount list correctness.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/oci/resolvconf.go`
- **Purpose**: Generates container DNS config file (`resolv.conf` / `resolv-host.conf`) with caching/regeneration logic.
- **Key symbols/config**: `resolvconfPath` (host-mode/systemd-resolved heuristics), `DNSConfig`, `GetResolvConf`; globals `g`, `notFirstRun`, `lastNotEmpty`.
- **Dependencies**: `pb.NetMode`, BuildKit `util/resolvconf`, `flightcontrol`, `netip`, `user.IdentityMapping`.
- **Integration role**: Produces file name mounted as `/etc/resolv.conf` in Linux spec options.
- **Risks**:
  - Global mutable flags are package-level, not per-root; potential cross-worker coupling.
  - Host DNS source mtime comparison can miss edge races.
  - Invalid user-provided DNS strings fail generation (expected, strict behavior).
- **Study notes**: Explicitly handles `127.0.0.53` systemd-resolved case; transforms config for legacy networking except host mode with non-empty nameservers.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/oci/spec.go`
- **Purpose**: Core OCI spec assembly for BuildKit executors across platforms.
- **Key symbols/config**: `ProcessMode` (`ProcessSandbox`, `NoProcessSandbox`), `GenerateSpec`, `submounts`, `compactLongOverlayMount`, `bind`.
- **Dependencies**: containerd containers/mount/oci/namespaces, BuildKit executor/snapshot/network/cdi/rootless helpers, SELinux/userns/hashstructure.
- **Integration role**: Central orchestrator: cgroup config, security/process/idmap/rlimit opts, env/hostname, network setup, mount materialization, tracing mount, dedup, rootless fixups; returns cleanup closure.
- **Risks**:
  - Complex cleanup path; leaks possible if future edits miss `releaseAll`.
  - Mount selector/submount logic is intricate; path handling bugs can become escape/security issues.
  - Dedup after multiple mount injections may mask earlier mounts unexpectedly.
- **Study notes**: Uses local mounter fallback for oversized overlay options (page-size limit mitigation) and hashes mounts to reuse submount bases.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/oci/spec_darwin.go`
- **Purpose**: Darwin-specific stubs/limits for spec generation.
- **Key symbols/config**: platform implementations of `generate*Opts`, `sub`, tracing/cgroup helpers.
- **Dependencies**: continuity `fs.RootPath`, containerd oci/mount, BuildKit `pb`, `cdidevices`.
- **Integration role**: Satisfies shared interface while rejecting unsupported Linux-centric features.
- **Risks**:
  - Many features hard-fail (`IdentityMapping`, rlimits, CDI), so cross-platform callers must guard expectations.
- **Study notes**: `sub` is simple source path rewrite; no remount/procfd hardening like Linux.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/oci/spec_freebsd.go`
- **Purpose**: FreeBSD-specific spec behavior and unsupported-feature gates.
- **Key symbols/config**: rejects insecure mode and `NoProcessSandbox`; other Linux-only features return errors.
- **Dependencies**: same pattern as Darwin (`fs.RootPath`, containerd oci/mount, BuildKit `pb`/CDI).
- **Integration role**: Platform adapter to keep shared `GenerateSpec` flow compiling with explicit capability limits.
- **Risks**:
  - Intentional feature gaps can surface as runtime incompatibility if not handled by higher layers.
- **Study notes**: Mirrors Darwin structure closely; useful comparison baseline for portability boundaries.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/oci/spec_linux.go`
- **Purpose**: Linux-specific OCI option generation, security controls, proc/cgroup behavior, CDI injection, secure subpath mount logic.
- **Key symbols/config**: `generateMountOpts`, `generateSecurityOpts`, `generateProcessModeOpts`, `generateIDmapOpts`, `generateRlimitOpts`, `withDefaultProfile`, `withBoundProc`, `cgroupV2NamespaceSupported`, `sub`.
- **Dependencies**: AppArmor, seccomp, SELinux/label, unix syscalls, BuildKit entitlements/security and CDI manager.
- **Integration role**: Supplies most functional behavior for `GenerateSpec` on Linux, including hardening and privileged-mode exceptions.
- **Risks**:
  - `NoProcessSandbox` intentionally weakens isolation (host PID namespace, bound `/proc`).
  - Security mode branches are sensitive; misconfiguration can overexpose sysfs/cgroupfs.
  - `sub` path-resolution retry loop is security-critical (TOCTOU mitigation); changes need careful review.
- **Study notes**: Good file to study for BuildKit threat model tradeoffs (sandbox vs insecure vs host integration).

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/oci/spec_unix.go`
- **Purpose**: Non-Windows mount-type normalization no-op.
- **Key symbols/config**: `normalizeMountType` returns input unchanged.
- **Dependencies**: build tag `!windows`.
- **Integration role**: Keeps cross-platform callsite generic.
- **Risks**: Minimal.
- **Study notes**: Counterpart to Windows behavior where mount type must be blank.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/oci/spec_windows.go`
- **Purpose**: Windows-specific OCI behavior for process args, mounts, tracing pipe, and unsupported Linux features.
- **Key symbols/config**: `withProcessArgs` (uses command line), `withGetUserInfoMount`, `generate*Opts`, `normalizeMountType` (returns empty).
- **Dependencies**: containerd oci/mount, continuity `fs`, BuildKit `pb`/CDI, Windows path handling.
- **Integration role**: Adapts shared `GenerateSpec` flow to HCS/Windows runtime constraints.
- **Risks**:
  - Multi-call binary mount (`get-user-info.exe`) assumes executable availability/compatibility.
  - Insecure mode, idmap, rlimit, no-process-sandbox, CDI all unsupported and error out.
- **Study notes**: Distinct command model (`CommandLine` instead of `Args`) is a key cross-platform gotcha.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/oci/user.go`
- **Purpose**: Resolves container user identity (uid/gid/supplementary gids) and applies it to OCI spec.
- **Key symbols/config**: `GetUser`, `ParseUIDGID`, `WithUIDGID`, `ensureAdditionalGids`.
- **Dependencies**: `moby/sys/user` passwd/group parsing, continuity `fs.RootPath`, containerd OCI spec options.
- **Integration role**: Bridges user string metadata to runtime numeric identity in generated spec.
- **Risks**:
  - `ParseUIDGID` fast path requires both uid and gid (`uid:gid`); single numeric user falls back to passwd lookup behavior.
  - `openUserFile` failures are tolerated indirectly (nil file handles), which depends on `GetExecUser` behavior.
- **Study notes**: Contains temporary workaround comments for containerd supplementary GID behavior; likely technical debt to revisit when upstream fix is fully adopted.

