# Research: sources/virtualization-containers/buildah/cmd/buildah/unshare_unsupported.go

Source group: `group-027245-2f802fee0061`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/cmd/buildah/addcopy.go`
- **Purpose:** Implements `buildah add` and `buildah copy` CLI commands, including flag wiring and execution flow.
- **Important symbols/config:** `addCopyResults`, `createCommand`, `applyFlagVars`, `addAndCopyCmd`; command differences via `verb=="ADD"` (`extractLocalArchives`) and `--parents` only for `copy`.
- **Dependencies:** `buildah.Builder` APIs (`Add`, `Mount`, `Save`, `Delete`), `parse.SystemContextFromOptions`, `cli.DecryptConfig`, `types.OptionalBool`, storage/open helpers from `common.go`.
- **Integration role:** Central file-content ingress path into working containers; also supports source-as-container/image via `--from`, retry settings, ignorefile/context handling, content digest/history recording.
- **Risks/study notes:** Complex lifecycle with deferred unmount/delete for temporary `--from` builders; subtle precedence between `--exclude` and ignorefile-derived excludes; wildcard behavior only applied when flags explicitly changed.

## `sources/virtualization-containers/buildah/cmd/buildah/build.go`
- **Purpose:** Registers `build`/`bud` command and dispatches containerfile builds.
- **Important symbols/config:** `buildInit`, `buildCmd`; aggregates `LayerResults`, `BudResults`, `FromAndBudResults`, `UserNSResults`, `NameSpaceResults` into `buildahcli.BuildOptions`.
- **Dependencies:** `buildahcli` flag factories + `GenBuildOptions`, `imagebuildah.BuildDockerfiles`, `util.Runtime`.
- **Integration role:** Main image-build orchestration entrypoint; passes global mounts file and storage context into backend build engine.
- **Risks/study notes:** Temp artifacts from `GenBuildOptions` are removed via deferred cleanup; logfile handling is explicit and truncating.

## `sources/virtualization-containers/buildah/cmd/buildah/commit.go`
- **Purpose:** Implements `buildah commit` from working container to image reference.
- **Important symbols/config:** `commitInputOptions`, `commitListFlagSet`, `commitCmd`; timestamp exclusivity (`reference-time`, `source-date-epoch`, `timestamp`, `omit-timestamp`), compression/encryption/signing/SBOM knobs.
- **Dependencies:** `buildah.CommitOptions`, `parse.SystemContextFromOptions`, `shortnames.ResolveLocally`, `alltransports`, `compression`, `config.Default`, `parse.SBOMScanOptions`.
- **Integration role:** Bridge between mutable builder state and immutable image outputs; optionally writes IID and metadata files; optionally removes source container.
- **Risks/study notes:** Large flag surface with many mutual constraints; add-file parsing enforces regular files only; identity label behavior changes under reproducible timestamp modes.

## `sources/virtualization-containers/buildah/cmd/buildah/common.go`
- **Purpose:** Shared plumbing for storage setup, builder/image open helpers, context, CLI template, and utility functions.
- **Important symbols/config:** `getStore`, `setXDGRuntimeDir`, `openBuilder`, `openBuilders`, `openImage`, `Tail`, `UsageTemplate`, `defaultFormat`.
- **Dependencies:** `storage.DefaultStoreOptions/GetStore`, `unshare.ParseIDMappings`, `buildah.OpenBuilder/ImportBuilder`, `buildah.ImportBuilderFromImage`.
- **Integration role:** Foundational helper used by nearly every command; enforces rootless mount driver constraints and global/subcommand userns map behavior.
- **Risks/study notes:** Global `needToShutdownStore` state couples with lifecycle hooks in `main.go`; repeated `getStore` calls can reapply options and side effects.

## `sources/virtualization-containers/buildah/cmd/buildah/common_test.go`
- **Purpose:** Basic integration-style test for `getStore` path and root requirement guard.
- **Important symbols/config:** `TestMain` parses testing flags mirroring runtime flags; `TestGetStore` constructs cobra command with required flag lookups to avoid panics.
- **Dependencies:** real storage defaults, root user environment.
- **Integration role:** Protects against regressions in store flag handling and missing-flag panics.
- **Risks/study notes:** Requires root (`failTestIfNotRoot`), so portability/CI friendliness depends on privileged runners.

## `sources/virtualization-containers/buildah/cmd/buildah/config.go`
- **Purpose:** Implements `buildah config` to mutate container image config metadata.
- **Important symbols/config:** `configResults`, `updateConfig`, `updateCmd`, `updateEntrypoint`, `updateHealthcheck`, `conditionallyAddHistory`.
- **Dependencies:** builder mutators (`SetEnv`, `SetEntrypoint`, `SetPort`, etc.), `shellwords`, Docker health config type.
- **Integration role:** Primary metadata editing pipeline before `commit`; history injection aligns config operations with Dockerfile-like history lines.
- **Risks/study notes:** Entry-point/cmd interaction is intentionally order-sensitive; env expansion references builder env and logs unresolved names; OCI-vs-docker feature mismatches handled with warnings (e.g., hostname, healthcheck start interval semantics).

## `sources/virtualization-containers/buildah/cmd/buildah/containers.go`
- **Purpose:** Implements `buildah containers` listing/filtering/output formatting.
- **Important symbols/config:** `containersResults`, `outputContainers`, filter parsing/matching helpers, JSON/template/table output paths.
- **Dependencies:** builder inventory (`openBuilders`), `storage.Store.Containers`, `formats.Writer`, shared image/name matching helpers.
- **Integration role:** Operator visibility command for working containers and optional full-store container listing.
- **Risks/study notes:** `--quiet` and `--format` mutually exclusive; name resolution caches first image name per image ID; filter parser expects `id|name|ancestor` keys.

## `sources/virtualization-containers/buildah/cmd/buildah/containers_test.go`
- **Purpose:** Validates table/header rendering and truncation behavior.
- **Important symbols/config:** `captureOutput`, tests for `containerOutputUsingFormatString` and `containerOutputHeader`.
- **Dependencies:** stdout redirection via pipe.
- **Integration role:** Guards CLI output contract for human-readable modes.
- **Risks/study notes:** Output-format tests can be brittle if spacing templates change intentionally.

## `sources/virtualization-containers/buildah/cmd/buildah/dumpbolt.go`
- **Purpose:** Hidden diagnostic command to dump a BoltDB structure recursively.
- **Important symbols/config:** `dumpBoltCmd`, inline `encode` for printable escaping, recursive `dumpBucket`.
- **Dependencies:** `go.etcd.io/bbolt`.
- **Integration role:** Internal troubleshooting aid for database inspection.
- **Risks/study notes:** Output format explicitly unstable; recursion walks nested buckets and may be noisy on large DBs.

## `sources/virtualization-containers/buildah/cmd/buildah/from.go`
- **Purpose:** Implements `buildah from` to create working containers from image/scratch.
- **Important symbols/config:** `fromReply`, `fromCmd`, `onBuild`, hidden `--suffix`, pull policy/platform/isolation/namespace/idmap assembly.
- **Dependencies:** `buildah.NewBuilder`, parse helpers (`CommonBuildOptions`, `NamespaceOptions`, `IDMappingOptions`, `PlatformsFromOptions`, `PullPolicyFromOptions`).
- **Integration role:** Entrypoint for builder lifecycle creation; seeds container runtime/build options for subsequent commands.
- **Risks/study notes:** `onBuild` execution supports many directives but uses simple splitting (`strings.Split`) that can mis-handle quoted ONBUILD syntax; multi-platform input is accepted but only first platform used with warning.

## `sources/virtualization-containers/buildah/cmd/buildah/images.go`
- **Purpose:** Implements `buildah images` listing/filtering/formatting.
- **Important symbols/config:** `imageResults`, `formatImages`, `formatImagesJSON`, `formattedSize`, `matchesReference`, `truncateID`.
- **Dependencies:** `libimage.Runtime`, `formats.Writer`, `docker/go-units`.
- **Integration role:** Local image inventory command with filter support and templating/json/quiet modes.
- **Risks/study notes:** `--no-trunc` flag inverted into `truncate` bool; filtering combines libimage filters with optional name post-filtering; history formatting suppresses redundant first entry.

## `sources/virtualization-containers/buildah/cmd/buildah/images_test.go`
- **Purpose:** Unit tests for size formatting and reference matching logic.
- **Important symbols/config:** tests for `formattedSize` and `matchesReference` with/without tags.
- **Dependencies:** none beyond local helpers.
- **Integration role:** Keeps helper semantics stable for CLI filtering/output.
- **Risks/study notes:** Coverage is targeted; does not deeply test digest/reference edge cases.

## `sources/virtualization-containers/buildah/cmd/buildah/info.go`
- **Purpose:** Implements `buildah info` and optional debug payload.
- **Important symbols/config:** `infoCmd`, `debugInfo`, optional `--format` template validation via regex.
- **Dependencies:** `buildah.Info`, `formats.NewParse`, `term.IsTerminal`.
- **Integration role:** Runtime diagnostics endpoint for system/store/environment metadata.
- **Risks/study notes:** Format guard only checks for `{{...}}` presence, not semantic correctness beyond template parse.

## `sources/virtualization-containers/buildah/cmd/buildah/inspect.go`
- **Purpose:** Implements `buildah inspect` for containers/images/manifests.
- **Important symbols/config:** inspect type constants, fallback behavior: container -> image -> manifest when default type used.
- **Dependencies:** builder/image open helpers, `manifestInspect` from `manifest.go`, template/json output stack.
- **Integration role:** Unified introspection command bridging builder metadata and manifest inspection.
- **Risks/study notes:** Error behavior differs when `--type` explicitly set vs default fallback mode.

## `sources/virtualization-containers/buildah/cmd/buildah/login.go`
- **Purpose:** Implements registry login command.
- **Important symbols/config:** `loginReply`, `loginCmd`, `--get-login` handling via `GetLoginSet`.
- **Dependencies:** `auth.Login`, `auth.GetLoginFlags`, `parse.SystemContextFromOptions`.
- **Integration role:** Credential provisioning for registry operations.
- **Risks/study notes:** Explicitly clears `systemContext.AuthFilePath` before login writes to avoid format mismatch between auth backends.

## `sources/virtualization-containers/buildah/cmd/buildah/logout.go`
- **Purpose:** Implements registry logout command.
- **Important symbols/config:** `logoutCmd`, `auth.LogoutOptions` flags passthrough.
- **Dependencies:** `auth.Logout`, `parse.SystemContextFromOptions`.
- **Integration role:** Credential cleanup counterpart to `login`.
- **Risks/study notes:** Same `AuthFilePath` reset pattern as login to avoid invalid write target format.

## `sources/virtualization-containers/buildah/cmd/buildah/main.go`
- **Purpose:** CLI root wiring, global flags, lifecycle hooks, and full command registration.
- **Important symbols/config:** `globalFlags`, `rootCmd`, `mainInit`, `before`, `after`, `shutdownStore`, command groups.
- **Dependencies:** `cobra`, `buildah.InitReexec`, `config.Default`, `unshare.MaybeReexecUsingUserNamespace`, profiling via `pprof`.
- **Integration role:** Process-level orchestrator for all subcommands, logging, env injection, exit code normalization, storage shutdown.
- **Risks/study notes:** `before` skips reexec for selected commands (`help/version/mount`); env injection from containers.conf can alter subprocess behavior globally; shutdown logic reopens store and relies on global flag state.

## `sources/virtualization-containers/buildah/cmd/buildah/manifest.go`
- **Purpose:** Full manifest-list/image-index command suite (`create/add/remove/annotate/inspect/push/rm/exists`).
- **Important symbols/config:** multiple option structs; heavy use of locking (`manifests.LockerForImage`), annotation parsing, artifact support, subject handling, format/conversion logic.
- **Dependencies:** `libimage`, `common/libimage/manifests`, `alltransports`, `image/manifest` packages, `auth`, `cp.Copy*` selection.
- **Integration role:** Multi-arch and OCI artifact management layer, plus fallback manifest push path reused by `push.go`.
- **Risks/study notes:** Large, stateful workflow with many resolution fallbacks (transport parsing/local lookup); artifact flags are explicitly invalid unless `--artifact`; lock discipline is crucial to prevent index mutation races.

## `sources/virtualization-containers/buildah/cmd/buildah/mkcw.go`
- **Purpose:** Converts conventional image to confidential workload image (`mkcw`).
- **Important symbols/config:** `mkcwCmd`, `buildah.CWConvertImageOptions`, required decryptability guard (`attestation-url` or `passphrase`).
- **Dependencies:** `buildah.CWConvertImage`, parse system context, local add-file checks.
- **Integration role:** Specialized image transformation path for TEE-oriented outputs.
- **Risks/study notes:** Rejects non-regular add-file sources; hidden/advanced flags indicate expert-only workflow.

## `sources/virtualization-containers/buildah/cmd/buildah/mount.go`
- **Purpose:** Mounts working container rootfs or lists mounted containers.
- **Important symbols/config:** `mountCmd`, `jsonMount`, JSON/plain output modes, per-argument and list-all behavior.
- **Dependencies:** builder mount APIs, `openBuilders`.
- **Integration role:** Enables direct filesystem inspection/manipulation workflows.
- **Risks/study notes:** Rootless non-`vfs` mount blocked unless userns context; partial failures accumulate and return last error while still printing successful mounts.

## `sources/virtualization-containers/buildah/cmd/buildah/prune.go`
- **Purpose:** Cleans cache mounts and removes dangling/intermediate (or all unused) images.
- **Important symbols/config:** `pruneOptions`, `volumes.CleanCacheMount`, `libimage.RemoveImagesOptions`.
- **Dependencies:** `libimage.Runtime`, `parse.SystemContextFromOptions`, multierror aggregation.
- **Integration role:** Housekeeping command for build cache/image garbage.
- **Risks/study notes:** `--all` broadens deletion scope significantly; errors are aggregated after partial progress.

## `sources/virtualization-containers/buildah/cmd/buildah/pull.go`
- **Purpose:** Implements image pull with auth/TLS/decryption/policy/retry controls.
- **Important symbols/config:** `pullOptions`, policy mapping via `define.PolicyMap`, platform parsing warning semantics.
- **Dependencies:** `buildah.Pull`, `parse.SystemContextFromOptions`, `cli.DecryptConfig`.
- **Integration role:** Primary registry-to-local ingress command used outside build workflows.
- **Risks/study notes:** Supports one image arg only; multi-platform input accepted but only first platform honored.

## `sources/virtualization-containers/buildah/cmd/buildah/push.go`
- **Purpose:** Implements image push to transport destination, with manifest fallback.
- **Important symbols/config:** `pushOptions`, destination transport inference (`docker://` fallback), compression/encryption/signing/retry.
- **Dependencies:** `buildah.Push`, `alltransports`, `manifestPush` fallback, `config.Default` compression defaults.
- **Integration role:** Primary local-to-remote image egress; also dispatches manifest-list pushes when direct image push path indicates non-image source.
- **Risks/study notes:** `--rm` semantics mention manifest list removal (not generic image delete); fallback behavior depends on error type and can mask initial-path assumptions.

## `sources/virtualization-containers/buildah/cmd/buildah/rename.go`
- **Purpose:** Renames a working container.
- **Important symbols/config:** `renameCmd` checks same-name no-op and target-name collision.
- **Dependencies:** `openBuilder`, `store.SetNames`, `builder.Save`.
- **Integration role:** Administrative container metadata operation.
- **Risks/study notes:** Collision check uses ability to open builder by new name; name uniqueness logic depends on store name resolution.

## `sources/virtualization-containers/buildah/cmd/buildah/rm.go`
- **Purpose:** Removes one or many working containers (`--all` supported).
- **Important symbols/config:** `rmResults`, last-error accumulation with streaming stderr via `util.WriteError`.
- **Dependencies:** builder delete APIs, `openBuilders`.
- **Integration role:** Container cleanup counterpart to `from`.
- **Risks/study notes:** Mixed success/failure behavior intentionally continues through list; returns last error, not full aggregate object.

## `sources/virtualization-containers/buildah/cmd/buildah/rmi.go`
- **Purpose:** Removes local images with modes (`--all`, `--prune`, targeted args).
- **Important symbols/config:** `rmiOptions`, strict mutual-exclusion validation of arguments and switches.
- **Dependencies:** `libimage.RemoveImagesOptions`, multierror aggregation.
- **Integration role:** Image cleanup command; complements `images` and `prune`.
- **Risks/study notes:** Filter defaults differ by mode (`intermediate=false` for normal, `dangling=true` for prune).

## `sources/virtualization-containers/buildah/cmd/buildah/rpc.go`
- **Purpose:** Hidden command to run arbitrary command with temporary gRPC server/socket available.
- **Important symbols/config:** `rpcCmd`, `listen.Listen`, noop service registration, optional env var injection to child process.
- **Dependencies:** internal RPC packages, `grpc`, `errgroup`, `exec.Command`.
- **Integration role:** Internal/testing integration hook for RPC-aware command execution.
- **Risks/study notes:** Spawns child command with inherited stdio; socket cleanup deferred and best-effort.

## `sources/virtualization-containers/buildah/cmd/buildah/run.go`
- **Purpose:** Executes command inside working container filesystem/runtime context.
- **Important symbols/config:** `runInputOptions`, `runCmd`, namespace/isolation/capabilities/runtime flags, volume/mount resolution, valid-exit-codes.
- **Dependencies:** `builder.Run`, parse helpers, `internal/volumes`, `overlay.CleanupContent`, mount/unmount utilities.
- **Integration role:** Core execution primitive for build steps and ad-hoc command runs; can append history on success.
- **Risks/study notes:** Extensive deferred cleanup for temp dirs/overlay/image mounts/locks; invalid network/isolation combinations explicitly rejected.

## `sources/virtualization-containers/buildah/cmd/buildah/source.go`
- **Purpose:** Experimental `buildah source` command family for source-image artifacts.
- **Important symbols/config:** subcommands `create/add/pull/push` map almost directly to `internal/source` APIs; command-specific option structs.
- **Dependencies:** `go.podman.io/buildah/internal/source`.
- **Integration role:** Separate artifact workflow parallel to normal image lifecycle.
- **Risks/study notes:** Marked experimental; interface/behavior may change.

## `sources/virtualization-containers/buildah/cmd/buildah/tag.go`
- **Purpose:** Adds one or more tags to local image/manifest-list.
- **Important symbols/config:** `tagCmd` uses `LookupImageOptions{ManifestList:true}` then `image.Tag`.
- **Dependencies:** `libimage.Runtime`.
- **Integration role:** Lightweight metadata aliasing command used after build/pull/commit.
- **Risks/study notes:** No per-tag partial error handling; first failure aborts remaining tags.

## `sources/virtualization-containers/buildah/cmd/buildah/umount.go`
- **Purpose:** Unmounts one/all working containers.
- **Important symbols/config:** `umountCmd`, mode via `--all` flag presence, last-error continuation model.
- **Dependencies:** builder `Unmount`, `openBuilders`.
- **Integration role:** Counterpart to `mount` and implicit cleanup workflows.
- **Risks/study notes:** Skips containers with empty mountpoint; like `mount`, may succeed partially and return final error.

## `sources/virtualization-containers/buildah/cmd/buildah/unshare.go`
- **Purpose:** Linux-only `unshare` command to run in modified user namespace with optional pre-mounted containers.
- **Important symbols/config:** `unshareCmd`, `unshareMount`, `unshareMounts` flag (`ENV=container` syntax), `debugCapabilities`.
- **Dependencies:** `storage/pkg/unshare`, capability library, `exec.Command`.
- **Integration role:** Enables rootless workflows requiring userns (notably mount operations with non-`vfs` drivers).
- **Risks/study notes:** Command may `os.Exit` directly in multiple branches; mount env injection is powerful and should be treated as trusted-input path.

## `sources/virtualization-containers/buildah/cmd/buildah/unshare_unsupported.go`
- **Purpose:** Non-Linux stub that hides/no-ops `unshare`.
- **Important symbols/config:** minimal hidden command returning nil; no capability debug.
- **Dependencies:** Cobra only.
- **Integration role:** Build portability shim for unsupported platforms.
- **Risks/study notes:** Silent no-op behavior may surprise users expecting feature parity.

## `sources/virtualization-containers/buildah/cmd/buildah/version.go`
- **Purpose:** Implements `buildah version` in text or JSON.
- **Important symbols/config:** build-time vars `GitCommit`, `buildInfo`; `versionInfo` payload fields.
- **Dependencies:** runtime + spec/version packages.
- **Integration role:** Release/debug metadata endpoint.
- **Risks/study notes:** `buildInfo` parse failure returns error; default zero unix time yields epoch-based “Built” output when unset.

