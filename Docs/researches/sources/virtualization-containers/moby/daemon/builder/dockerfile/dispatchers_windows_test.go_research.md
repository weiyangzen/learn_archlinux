# Research: sources/virtualization-containers/moby/daemon/builder/dockerfile/dispatchers_windows_test.go

Source group: `group-032391-fed41a4a0887`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/buildargs.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/buildargs.go)
- Purpose: central state machine for Dockerfile `ARG` handling (declared args, meta args, CLI overrides, and “referenced” tracking).
- Important symbols/config: `BuildArgs` maps; `builtinAllowedBuildArgs` (proxy vars treated as transparent); precedence in `getBuildArg()` is CLI override > Dockerfile default > meta default.
- Dependencies: stdlib `maps/sort/fmt/io`; helper coupling to `convertKVStringsToMap()` in `builder.go`.
- Integration role: used during meta-arg processing and `RUN` env injection/cache key generation; emits unused build-arg warnings.
- Risks/study notes: pointer-based `*string` + `nil` sentinel is subtle; built-ins are case-sensitive keys; `FilterAllowed()` output order is map-order (non-deterministic).

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/buildargs_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/buildargs_test.go)
- Purpose: validates `BuildArgs` semantics for defaulting, override precedence, builtin proxy behavior, and unused warnings.
- Important symbols/config: `strPtr()` helper; coverage for `GetAllAllowed`, `GetAllMeta`, `WarnOnUnusedBuildArgs`, `IsReferencedOrNotBuiltin`.
- Dependencies: `gotest.tools/v3/assert` and cmp helpers.
- Integration role: protects cache/history-relevant behavior around build-arg filtering.
- Risks/study notes: no explicit assertions on ordering of `FilterAllowed()` output; tests intentionally assert containment vs full ordered list in warning paths.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/builder.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/builder.go)
- Purpose: top-level classic Dockerfile build orchestration (`BuildManager`, `Builder`, parse/dispatch loop, commit-change path).
- Important symbols/config: `BuildManager.Build`, `newBuilder`, `dispatchDockerfileWithCancellation`, `BuildFromConfig`, `validCommitCommands`, stage targeting and CLI `--label` injection.
- Dependencies: BuildKit parser/instructions/shell packages, daemon backend interfaces, platform parsing, metrics counters.
- Integration role: entrypoint from daemon build API; coordinates remote context detection, stage execution, cancellation, final result emission.
- Risks/study notes: command count includes meta args and stage source lines for progress formatting; target-stage slicing can hide downstream stages by design; `BuildFromConfig` is legacy/“TODO remove?” path.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/builder_unix.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/builder_unix.go)
- Purpose: Unix default shell selection.
- Important symbols/config: `defaultShellForOS()` returns `["/bin/sh","-c"]`.
- Dependencies: none beyond build tags.
- Integration role: consumed by `getShell()` for shell-form `RUN/CMD/ENTRYPOINT`.
- Risks/study notes: minimal logic; behavior is intentionally fixed per non-Windows build.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/builder_windows.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/builder_windows.go)
- Purpose: Windows-specific default shell + platform-aware absolute path helper.
- Important symbols/config: `defaultShellForOS()` (`linux` special-case for LCOW); `isAbs()` extends `filepath.IsAbs` to treat `\foo` as absolute.
- Dependencies: `os`, `filepath`, `strings`.
- Integration role: feeds path/workdir/copy normalization logic shared in Windows paths.
- Risks/study notes: `isAbs()` semantics are Docker-specific and differ from Go stdlib expectations.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/containerbackend.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/containerbackend.go)
- Purpose: runtime wrapper for intermediate build containers (create/run/wait/remove).
- Important symbols/config: `containerManager`, `Run()` cancellation flow, `statusCodeError`, `RemoveAll()`.
- Dependencies: daemon exec backend, containerd errdefs/log, backend remove config.
- Integration role: used by `RUN`, `WORKDIR`, and cleanup hooks in evaluator/commit flow.
- Risks/study notes: concurrent attach/start/cancel paths are delicate; cancellation forcibly removes container; `statusCodeError.Error()` can return empty string if no underlying error.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/copy.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/copy.go)
- Purpose: resolves and executes `ADD`/`COPY` source discovery, hashing, wildcard expansion, URL download support, and file copy primitives.
- Important symbols/config: `copyInfo`, `copyInstruction`, `copier`, `calcCopyInfo`, `copyWithWildcards`, `downloadSource`, `performCopyForInfo`.
- Dependencies: remote context APIs, archive/chown helpers, symlink scope checks, HTTP metadata parsing.
- Integration role: dispatcher constructs instruction; internals perform cache-keying and export using these hashes and copy descriptors.
- Risks/study notes: wildcard traversal cost scales with context size; URL downloads create temp dirs requiring cleanup; directory hash behavior depends on walking/hash availability and sort order.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/copy_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/copy_test.go)
- Purpose: unit tests for helper correctness around destination type checks and remote filename derivation.
- Important symbols/config: `TestIsExistingDirectory`, `TestGetFilenameForDownload`.
- Dependencies: `gotest.tools` assert/cmp, synthetic `http.Response`.
- Integration role: guards UX-visible behavior for ADD URL naming and path existence decisions.
- Risks/study notes: broad filename matrix includes UTF-8 names and content-disposition edge cases.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/copy_unix.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/copy_unix.go)
- Purpose: Unix implementations for permission fixing, destination normalization, wildcard detection, and source path validation stub.
- Important symbols/config: `fixPermissions()`, `normalizeDest()`, `containsWildcards()`, `validateCopySourcePath()` (no-op).
- Dependencies: `os/path/filepath`, `Lchown`.
- Integration role: invoked by copy internals when applying `--chown` and resolving relative destinations.
- Risks/study notes: walks source tree to chown mirrored destination; careful root-skip logic avoids mutating pre-existing destination root.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/copy_windows.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/copy_windows.go)
- Purpose: Windows-specific permission handling, destination normalization constraints, wildcard rules, and source deny-list validation.
- Important symbols/config: `pathDenyList` (`c:\`, `c:\windows`), reexec-based `windows-fix-permissions`, `normalizeDest()` system-drive rules.
- Dependencies: `go-winio`, `windows` syscalls, `reexec`, daemon `system` package.
- Integration role: enforces Windows builder safety/compat for `COPY/ADD --chown` and path targeting.
- Risks/study notes: policy forbids copy-from protected Windows roots; SID/DACL logic is privilege-sensitive and platform-fragile.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/dispatchers.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/dispatchers.go)
- Purpose: instruction handlers for Dockerfile commands (`ENV`, `RUN`, `COPY`, `FROM`, etc.) plus port parsing utilities.
- Important symbols/config: `initializeStage`, `dispatchRun`, `prependEnvOnCmd`, `dispatchAdd/Copy`, `parsePortSpec(s)`, `noBaseImageSpecifier`.
- Dependencies: BuildKit instruction types/parser/shell, daemon image/network/jsonstream helpers.
- Integration role: core execution layer called by evaluator switch; mutates `dispatchState` then commits/probes cache.
- Risks/study notes: classic builder intentionally rejects BuildKit-only flags (`--chmod`, RUN flags); Windows-specific command escaping and scratch handling are frequent compatibility hotspots.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/dispatchers_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/dispatchers_test.go)
- Purpose: broad behavior tests for most dispatchers plus extensive port parsing coverage.
- Important symbols/config: `newBuilderWithMockBackend`, tests for `FROM` arg expansion, run/caching behavior, unsupported options, and networking parsers.
- Dependencies: mock backend, BuildKit parser/instructions, `gotest.tools`.
- Integration role: regression safety net for command semantics and cache-probe command shaping.
- Risks/study notes: many tests copied/modified from upstream nat parsing suite; helps preserve parity with historical Docker connection behavior.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/dispatchers_unix.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/dispatchers_unix.go)
- Purpose: Unix implementations for workdir normalization and command-line resolution.
- Important symbols/config: `normalizeWorkdir()`, `resolveCmdLine()` (shell prepend for shell-form instructions).
- Dependencies: `filepath`, `os`, BuildKit instruction types.
- Integration role: used by `WORKDIR`, `RUN`, `CMD`, `ENTRYPOINT` dispatcher paths.
- Risks/study notes: returns `argsEscaped=false` always on Unix; relative workdir joins against current and root-prefixes.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/dispatchers_unix_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/dispatchers_unix_test.go)
- Purpose: validates Unix `normalizeWorkdir` behavior and error handling.
- Important symbols/config: table-driven cases for empty/relative/absolute paths.
- Dependencies: stdlib `testing/runtime`.
- Integration role: ensures stable Linux/Unix path semantics for Dockerfile `WORKDIR`.
- Risks/study notes: narrow unit scope; does not cover Windows dual-platform branch logic.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/dispatchers_windows.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/dispatchers_windows.go)
- Purpose: Windows-specific workdir normalization and command-line shaping (`ArgsEscaped` semantics).
- Important symbols/config: `normalizeWorkdir` (delegates to windows/unix variants), drive-letter validation pattern, WCOW shell-form string reconstruction in `resolveCmdLine`.
- Dependencies: `lazyregexp`, stdlib path packages, BuildKit instructions.
- Integration role: critical for correct Windows container runtime invocation and path consistency.
- Risks/study notes: shell-form command reconstruction intentionally bypasses prior parsing; subtle but necessary for cmd.exe behavior, prone to regressions.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/dispatchers_windows_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/dispatchers_windows_test.go)
- Purpose: tests cross-platform `normalizeWorkdir` behavior from Windows build context.
- Important symbols/config: validates Windows drive/path edge cases and Linux-mode branch.
- Dependencies: stdlib `testing`.
- Integration role: protects Windows path canonicalization and error messaging.
- Risks/study notes: strict string-matching on errors can be brittle but keeps UX stable.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/evaluator.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/evaluator.go)
- Purpose: dispatch router and mutable per-stage state model.
- Important symbols/config: `dispatch()` type switch, `dispatchState`, `stagesBuildResults`, `newDispatchRequest`, cleanup-on-remove/force-remove behavior.
- Dependencies: BuildKit instruction interfaces, shell env expansion, daemon image helpers.
- Integration role: central glue between parsed instructions and per-command dispatcher implementations.
- Risks/study notes: command expansion pipeline combines run env + filtered build args; wrong filter behavior can alter builds and cache hits.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/evaluator_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/evaluator_test.go)
- Purpose: integration-ish tests around dispatching `ADD/COPY` edge cases using real tar build contexts.
- Important symbols/config: `TestDispatch` cases for multi-source-to-file errors, wildcard no-match, COPY URL rejection.
- Dependencies: archive/compression and remotecontext constructors, root/reexec setup.
- Integration role: validates user-facing errors from copy pipeline under realistic context packaging.
- Risks/study notes: some tests require root/non-Windows constraints; skips are explicit.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/imagecontext.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/imagecontext.go)
- Purpose: image/layer mount cache manager for builder stages.
- Important symbols/config: `imageSources` (`byImageID`, `mounts`), `Get`, `Add`, `Unmount`, scratch image platform population.
- Dependencies: backend image fetch with pull-policy options, platform defaults, daemon image types.
- Integration role: shared source provider for `FROM`, `COPY --from`, and export/unmount lifecycle.
- Risks/study notes: scratch handling mutates OS semantics on Windows host (`linux` fallback) and is easy to misread.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/imagecontext_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/imagecontext_test.go)
- Purpose: tests image source mount accounting and scratch platform population behavior.
- Important symbols/config: `getMockImageSource`, `TestAddFromScratch...`, `TestImageSourceGetAddsToMounts`.
- Dependencies: mocked builder interfaces, `platforms.DefaultSpec`.
- Integration role: ensures lifecycle bookkeeping (mount list, platform defaults) for build reliability.
- Risks/study notes: includes Windows-specific expected OS adjustment when host is Windows.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/imageprobe.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/imageprobe.go)
- Purpose: cache probe abstraction with resettable cache and no-cache implementation.
- Important symbols/config: `ImageProber` interface, `imageProber.cacheBusted` short-circuit after first miss, `nopProber`.
- Dependencies: builder image-cache interfaces, container config, platform type.
- Integration role: called before create/commit-sensitive operations to reuse cached layers.
- Risks/study notes: “cache miss busts future probes” is intentional for linear build flow, but affects expectations in complex scenarios.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/internals.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/internals.go)
- Purpose: core execution internals for commit/create/cache/probe/copy/export and run-config mutation helpers.
- Important symbols/config: `commit`, `commitContainer`, `performCopy`, `exportImage`, `copyRunConfig`, `with*` modifiers, `hostConfigFromOptions`.
- Dependencies: archive/chrootarchive, backend commit/create APIs, platform helpers, image model constructors.
- Integration role: low-level engine used by dispatchers to realize each step and materialize new images.
- Risks/study notes: compatibility-preserving comment command formats (`withCmdComment` vs `withCmdCommentString`) are easy to break; deep-copy logic must stay complete as `container.Config` evolves.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/internals_linux.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/internals_linux.go)
- Purpose: Linux/Unix `--chown` parsing and UID/GID lookup/mapping.
- Important symbols/config: `parseChownFlag`, `lookupUser`, `lookupGroup`; supports numeric IDs and `/etc/passwd`/`/etc/group` lookup.
- Dependencies: symlink scope checks, `moby/sys/user`, identity mapping translation.
- Integration role: used by copy pipeline when `--chown` is set.
- Risks/study notes: failures are user-facing and common (missing user/group); namespace remapping correctness is critical for rootless/userns setups.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/internals_linux_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/internals_linux_test.go)
- Purpose: validates `--chown` mapping logic for numeric/name forms, with and without userns remap.
- Important symbols/config: table-driven positive/negative cases; synthetic passwd/group fixtures.
- Dependencies: `moby/sys/user` mappings, test temp files.
- Integration role: catches regressions in identity translation and error paths.
- Risks/study notes: very good coverage of map and lookup behavior; platform-sensitive assumptions remain Linux-focused.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/internals_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/internals_test.go)
- Purpose: mixed tests for Dockerfile detection errors, run-config copy semantics, and image export path.
- Important symbols/config: `TestEmptyDockerfile`, symlink/out-of-context checks, `TestCopyRunConfig`, `TestDeepCopyRunConfig`, `TestExportImage`.
- Dependencies: archive/remotecontext, mock layers/images/backends, `gotest.tools`.
- Integration role: protects parser-context safety guarantees and immutable-copy expectations.
- Risks/study notes: deep-copy assertions are important because many codepaths mutate configs per-step.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/internals_windows.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/internals_windows.go)
- Purpose: Windows-side `--chown` identity resolution via SID lookup (host or in-container helper execution).
- Important symbols/config: well-known container SID constants, `getAccountIdentity`, `lookupNTAccount`, `containerutility.exe` bind-mount invocation.
- Dependencies: Windows APIs, platform parsing, container create/run flows, jsonstream error wrapping.
- Integration role: supplies `identity{SID:...}` for copy permission fixes on Windows.
- Risks/study notes: depends on executable availability/mounting and runtime permissions; fallback paths are complex and operationally sensitive.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/internals_windows_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/internals_windows_test.go)
- Purpose: tests Windows `normalizeDest` path policy and output canonicalization.
- Important symbols/config: drive restrictions, relative joins with `WORKDIR`, trailing slash preservation.
- Dependencies: stdlib `testing`, cmp assertions.
- Integration role: protects destination normalization that underpins `COPY/ADD` target correctness.
- Risks/study notes: many edge-case strings; strong guard against regressions in path-translation behavior.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/metrics.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/metrics.go)
- Purpose: initializes builder metrics counters and labeled failure reasons.
- Important symbols/config: `buildsTriggered`, `buildsFailed`, reason constants like `metricsBuildCanceled`, `metricsUnknownInstructionError`.
- Dependencies: `github.com/docker/go-metrics`.
- Integration role: used across builder/dispatch flows to record build lifecycle and failure categories.
- Risks/study notes: reason label set must stay synchronized with call sites; missing/renamed labels can skew observability.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/mockbackend_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/mockbackend_test.go)
- Purpose: test double implementing builder backend interfaces for unit tests.
- Important symbols/config: injectable funcs (`containerCreateFunc`, `commitFunc`, `getImageFunc`, `makeImageCacheFunc`), mock image/layer/cache structs.
- Dependencies: daemon builder/backend/container/image interfaces.
- Integration role: foundation for nearly all unit tests in this package.
- Risks/study notes: intentionally simplified behavior (many methods return nil/empty); tests relying on side effects must stub explicit hooks.

### [sources/virtualization-containers/moby/daemon/builder/dockerfile/utils_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/builder/dockerfile/utils_test.go)
- Purpose: small shared test helpers for temp file/symlink creation.
- Important symbols/config: `createTestTempFile`, `createTestSymlink`.
- Dependencies: stdlib `os/filepath/testing`.
- Integration role: reduces boilerplate across copy/internals/evaluator tests.
- Risks/study notes: fatal-on-error behavior is fine for tests; helpers assume filesystem supports symlinks where used.

