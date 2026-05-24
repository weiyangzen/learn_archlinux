# Research: sources/virtualization-containers/buildah/seccomp_unsupported.go

Source group: `group-027238-fe38b3ab9541`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/new.go`
- **Purpose:** Creates a new working build container (`newBuilder`) from optional base image, initializes runtime/network/idmap state, mounts if requested, sets base-image annotations, and persists builder state.
- **Important symbols/config:** `BaseImageFakeName`, `getImageName`, `imageNamePrefix`, `newContainerIDMappingOptions`, `findUnusedContainer`, `newBuilder`.
- **Dependencies:** `libimage` pull/runtime APIs, `containers/common` pull policy config, image manifest/digest handling, storage container/image APIs, shortname logic, namespace defaults.
- **Integration role:** Entry point for `NewBuilder` lifecycle; bridges pull/resolve base image metadata into internal `Builder` fields used later by `Run`, `Commit`, etc.
- **Risks:** Container name collision retry uses random suffix loop; pull + manifest-list instance selection is complex; possible subtle mapping bug risk in `HostGIDMapping` assignment in builder struct (`len(uidmap)` used for both UID/GID host mapping flags).
- **Study notes:** Follow data path: `BuilderOptions` -> pull -> storage container create -> `initConfig` -> annotation policy -> `Save()`.

## FILE: `sources/virtualization-containers/buildah/new_test.go`
- **Purpose:** Validates image-name selection behavior and the “scratch” no-base-image alias.
- **Important symbols/config:** `TestGetImageName`, `TestNoBaseImageSpecifierIsScratch`, `BaseImageFakeName`.
- **Dependencies:** `storage.Image`, `imagebuilder.NoBaseImageSpecifier`, `testify/assert`.
- **Integration role:** Guards user-facing name resolution edge cases from regressions.
- **Risks:** Coverage is narrow (does not test `imageNamePrefix`, pull/init flow, or ID mapping behavior).
- **Study notes:** Good quick reference for intended fallback behavior when resolved image names differ from requested names.

## FILE: `sources/virtualization-containers/buildah/pull.go`
- **Purpose:** Thin wrapper around `libimage` pull, translating Buildah `PullOptions` into libimage options and returning pulled image ID.
- **Important symbols/config:** `PullOptions`, `Pull`, `DestinationLookupReferenceFunc` vs `BlobDirectory` fallback.
- **Dependencies:** `libimage.RuntimeFromStore`, `config.ParsePullPolicy`, storage store, OCI decrypt config.
- **Integration role:** Shared pull utility for CLI/API paths that need storage-backed pull semantics.
- **Risks:** Function ignores incoming context parameter and uses `context.Background()` for runtime pull, reducing cancellation/timeout control.
- **Study notes:** Compare with `new.go` pull setup; option mapping patterns are similar.

## FILE: `sources/virtualization-containers/buildah/push.go`
- **Purpose:** Wraps push operation with compression/signing/encryption/cache options and returns canonical reference + manifest digest.
- **Important symbols/config:** `cacheLookupReferenceFunc`, `PushOptions`, `Push`, `ForceCompressionFormat`.
- **Dependencies:** `libimage` push, blobcache wrapper, manifest digest calculation, docker reference canonicalization.
- **Integration role:** Central push path used by commit/export flows to remote transports.
- **Risks:** Compression behavior spans legacy `Compression` and newer `CompressionFormat`; misconfiguration can produce unexpected blob reuse or output format.
- **Study notes:** Digest is computed from returned manifest bytes, then optionally bound to destination docker reference.

## FILE: `sources/virtualization-containers/buildah/release.sh`
- **Purpose:** Automates release branch creation, version bump, changelog generation, tagging, and post-release dev bump.
- **Important symbols/config:** `write_go_version`, `write_makefile_epoch`, `write_changelog`, `release_commit`, `dev_version_commit`, `epoch_commit`.
- **Dependencies:** `git`, `sed`, `date`, expected files (`define/types.go`, `Makefile`, `CHANGELOG.md`, `changelog.txt`).
- **Integration role:** Maintainer workflow script, not runtime code.
- **Risks:** Assumes GNU tooling semantics (`sed -i`), clean repo state, and specific branch/tag conventions.
- **Study notes:** Sequence is linear and side-effect-heavy; safest to run in disposable branch/CI guardrails.

## FILE: `sources/virtualization-containers/buildah/run.go`
- **Purpose:** Declares core run-time types/constants used by platform-specific `Run` implementations.
- **Important symbols/config:** `TerminalPolicy`, `RunOptions`, `runMountArtifacts`, `runMountInfo`, `IDMaps`, `netResult`, isolation aliases/constants.
- **Dependencies:** OCI specs, Buildah define/internal packages, SSH agent, network host entries, lockfile.
- **Integration role:** Shared API contract between caller options and `run_linux.go` / `run_freebsd.go` / common helpers.
- **Risks:** Option surface is large; behavior depends on many downstream helpers and platform build tags.
- **Study notes:** Treat this file as schema/reference before reading run execution code.

## FILE: `sources/virtualization-containers/buildah/run_common.go`
- **Purpose:** Cross-platform (linux/freebsd) execution plumbing: file generation (`hosts`, `resolv.conf`, `hostname`), namespace defaults, OCI runtime subprocess orchestration, stdio relay, mount/run-mount setup, secret/ssh mounts, cleanup, exit-code handling.
- **Important symbols/config:** `runUsingRuntime`, `runUsingRuntimeSubproc`, `setupMounts`, `runSetupRunMounts`, `getSecretMount`, `getSSHMount`, `createMountTargets`, `DefaultNamespaceOptions`, `mapContainerNameToHostname`, `checkExitCodeError`.
- **Dependencies:** runtime-tools generator, libnetwork, SELinux labeling, subscriptions, overlay/mount helpers, volumes parser, reexec, unix poll/signal/syscalls.
- **Integration role:** Core engine used by OS-specific `Run` methods; encapsulates most runtime lifecycle complexity.
- **Risks:** High concurrency/FD complexity (poll loops, goroutines, signal forwarding); secret exposure via env values if mishandled; many deferred cleanups with partial-failure paths.
- **Study notes:** Read in slices: config-file setup -> runtime subprocess protocol -> mount assembly -> secret/ssh mount parsing -> cleanup contracts.

## FILE: `sources/virtualization-containers/buildah/run_common_test.go`
- **Purpose:** Tests hostname sanitization and valid-exit-code error filtering logic.
- **Important symbols/config:** `TestMapContainerNameToHostname`, `TestCheckExitCodeError`.
- **Dependencies:** `exec.Command("false")`, `testify`.
- **Integration role:** Regression checks for two shared helper behaviors used by run paths.
- **Risks:** Does not exercise runtime orchestration, mounts, or namespace logic.
- **Study notes:** Useful for understanding exact hostname truncation/sanitization expectations and exit-code policy semantics.

## FILE: `sources/virtualization-containers/buildah/run_freebsd.go`
- **Purpose:** FreeBSD-specific `Run` path using jails/nullfs semantics; adapts namespace/network/mount setup to FreeBSD constraints.
- **Important symbols/config:** `Run`, `runConfigureNetwork`, FreeBSD `procctl` child-reaper setup, FreeBSD `setupNamespaces`, FreeBSD `runSetupVolumeMounts`.
- **Dependencies:** jail package, freebsd runtime spec generation, FreeBSD net stack abstractions, overlay/nullfs utilities.
- **Integration role:** Platform implementation parallel to Linux with reduced feature parity (e.g., cache mounts unsupported).
- **Risks:** Feature divergence from Linux (`setupCapabilities` no-op, cache mount unsupported); jail/vnet path complexity.
- **Study notes:** Compare against Linux file to spot unsupported or behaviorally different options.

## FILE: `sources/virtualization-containers/buildah/run_linux.go`
- **Purpose:** Linux-specific `Run` implementation including OCI/chroot/rootless modes, device setup (including CDI), namespace/network config, OCI hooks, security profile wiring, and mount lifecycle.
- **Important symbols/config:** `Run`, `cdiSetupDevicesInSpec`, `setupNamespaces`, `runConfigureNetwork`, `setupSpecialMountSpecChanges`, `runSetupVolumeMounts`, `setupCapabilities`, `setupOCIHooks`.
- **Dependencies:** CDI libs, seccomp/apparmor/SELinux helpers, network backends (including pasta), hooks manager, overlay/volumes/mount tools, unshare/rootless utilities.
- **Integration role:** Primary execution path on Linux for `buildah run` and build `RUN` steps.
- **Risks:** Very high branching by isolation/rootless/network modes; subtle mount option interactions (`z/Z/U/O`), rootless device behavior, hook side effects.
- **Study notes:** Best reading path is chronological through `Run`; many helpers mutate spec in-place.

## FILE: `sources/virtualization-containers/buildah/run_test.go`
- **Purpose:** Tests `addRlimits` parsing/error behavior and successful RLIMIT injection.
- **Important symbols/config:** `TestAddRlimits`.
- **Dependencies:** runtime-tools `generate`, string error matching.
- **Integration role:** Guards a core parser helper used by common options setup.
- **Risks:** Limited to RLIMIT parsing; does not validate Linux defaults (`NOFILE`/`NPROC`) from Linux-specific version.
- **Study notes:** Confirms accepted `name=soft:hard` format and expected error messaging patterns.

## FILE: `sources/virtualization-containers/buildah/run_unix.go`
- **Purpose:** Darwin build-tag stubs for unsupported runtime functions.
- **Important symbols/config:** `Run`, `setChildProcess`, `DefaultNamespaceOptions`, `getNetworkInterface`.
- **Dependencies:** minimal (`define`, specs, storage/net types).
- **Integration role:** Compile-time compatibility on macOS while explicitly disabling functionality.
- **Risks:** Silent `nil,nil` return in Darwin `getNetworkInterface` may propagate differently than explicit errors.
- **Study notes:** Indicates Buildah runtime execution is not implemented on Darwin in this code path.

## FILE: `sources/virtualization-containers/buildah/run_unsupported.go`
- **Purpose:** Fallback stubs for non-linux/non-darwin/non-freebsd targets.
- **Important symbols/config:** Unsupported errors for `Run`, `DefaultNamespaceOptions`, `getNetworkInterface`.
- **Dependencies:** minimal.
- **Integration role:** Ensures explicit compile/runtime failure on unsupported platforms.
- **Risks:** None beyond expected unsupported behavior.
- **Study notes:** Complements build-tag matrix with clear fail-fast paths.

## FILE: `sources/virtualization-containers/buildah/scan.go`
- **Purpose:** Executes SBOM scans during commit workflow using scanner containers, mount substitution, per-command output handling, and merge logic.
- **Important symbols/config:** `sbomScan`, `stringSliceReplaceAll`, placeholder tokens `{ROOTFS}`, `{CONTEXT}`, `{OUTPUT}`, merge via `internal/sbom`.
- **Dependencies:** shellwords parsing, Buildah `NewBuilder` + `Run`, filesystem temp dirs, `sbom.Merge`.
- **Integration role:** Optional security/compliance enrichment path feeding local output files and/or image-embedded artifacts.
- **Risks:** Commands may rely on shell availability; command parsing heuristic is imperfect; secret/path handling depends on mount and command correctness.
- **Study notes:** Scanner containers are cached per image to reduce overhead; outputs are normalized into temporary scan files then merged.

## FILE: `sources/virtualization-containers/buildah/seccomp.go`
- **Purpose:** Linux+seccomp implementation for loading default/custom seccomp profiles or disabling seccomp.
- **Important symbols/config:** `setupSeccomp`, profile path values (`""`, `"unconfined"`, custom file).
- **Dependencies:** `go.podman.io/common/pkg/seccomp`, OCI spec.
- **Integration role:** Security configuration hook invoked during run spec finalization.
- **Risks:** Custom profile read/parse failures are fatal; behavior compile-tag dependent.
- **Study notes:** Default profile is generated against current spec, not static JSON only.

## FILE: `sources/virtualization-containers/buildah/seccomp_unsupported.go`
- **Purpose:** No-op seccomp handler when seccomp or linux support is absent.
- **Important symbols/config:** `setupSeccomp`.
- **Dependencies:** OCI spec only.
- **Integration role:** Clears any default runtime-tools seccomp field to avoid invalid config on unsupported builds.
- **Risks:** Security profile silently absent by build configuration.
- **Study notes:** Build-tag behavior is critical when comparing runtime hardening across binaries.

## FILE: `sources/virtualization-containers/buildah/selinux.go`
- **Purpose:** Linux SELinux helpers for spec labels and stdio pipe labeling.
- **Important symbols/config:** `setupSelinux`, `runLabelStdioPipes`, `selinuxGetEnabled`.
- **Dependencies:** `opencontainers/selinux` and runtime-tools generator.
- **Integration role:** Applied in Linux `Run` path and stdio pipe setup for proper labeling in confined contexts.
- **Risks:** Label computation/set failures can fail run; behavior depends on SELinux enablement and labels being provided.
- **Study notes:** Pipe labeling uses `/proc/self/fd/*` paths and tolerates missing entries.

## FILE: `sources/virtualization-containers/buildah/selinux_unsupported.go`
- **Purpose:** Non-linux SELinux no-op implementations.
- **Important symbols/config:** stubbed `setupSelinux`, `runLabelStdioPipes`.
- **Dependencies:** minimal.
- **Integration role:** Keeps cross-platform compile compatibility.
- **Risks:** None beyond absent SELinux enforcement.
- **Study notes:** Mirrors seccomp stub pattern.

## FILE: `sources/virtualization-containers/buildah/troubleshooting.md`
- **Purpose:** User-facing troubleshooting guide for common Buildah errors.
- **Important symbols/config:** Covers registries config, TLS verify behavior, `buildah run` shell redirection, `~` expansion in push, rootless-on-NFS, rootless overlay/mknod issues.
- **Dependencies:** External docs links and CLI usage conventions.
- **Integration role:** Operational documentation supporting users/debugging rather than code execution.
- **Risks:** Examples can age; external links and behavior assumptions may drift with newer releases.
- **Study notes:** Good quick map of historically high-friction runtime/storage/networking misconfigurations.

## FILE: `sources/virtualization-containers/buildah/unmount.go`
- **Purpose:** Unmounts build container filesystem and persists updated builder state.
- **Important symbols/config:** `Builder.Unmount`.
- **Dependencies:** storage `Unmount`, builder `Save`.
- **Integration role:** Cleanup/state sync primitive used across run/commit workflows.
- **Risks:** Save failure after successful unmount leaves state discrepancy in memory vs persisted metadata.
- **Study notes:** Resets `b.MountPoint` before saving, so persistence is required for consistency.

## FILE: `sources/virtualization-containers/buildah/util.go`
- **Purpose:** Shared utility helpers: reexec init, deep-copy history, ID map conversions, registry policy checks, buildah-container detection, safe directory copy via tar stream.
- **Important symbols/config:** `InitReexec`, `copyHistory`, `convertStorageIDMaps`, `convertRuntimeIDMaps`, `isRegistryBlocked`, `isReferenceBlocked`, `IsContainer`, `extractWithTar`.
- **Dependencies:** storage metadata directories, registries config resolver, image reference domain parsing, copier get/put streaming.
- **Integration role:** Low-level glue used by builder creation, policy checks, mount/volume population, and process bootstrap.
- **Risks:** Registry policy behavior depends on external config parse; `extractWithTar` concurrent pipe copy requires both ends to drain correctly.
- **Study notes:** `extractWithTar` is central to volume initialization paths in run helpers.

