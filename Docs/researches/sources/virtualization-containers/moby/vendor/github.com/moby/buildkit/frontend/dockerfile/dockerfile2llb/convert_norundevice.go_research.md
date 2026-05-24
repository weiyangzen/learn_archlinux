# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/dockerfile2llb/convert_norundevice.go

Source group: `group-033580-99ae3c6e9ed3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/dockerfile2llb/convert.go`
- **Purpose:** Core Dockerfile frontend compiler: parses Dockerfile AST, resolves stages/base images/platforms/args, dispatches instructions into LLB state graph, and produces build result, lint output, outline, and serialized LLB conversion views.
- **Important symbols/config:**
  - `ConvertOpt` carries frontend config (`dockerui.Config`), build args, contexts, target platform, caps, lint callback.
  - Entry points: `Dockerfile2LLB`, `Dockerfile2Outline`, `DockerfileConvertLLB`, `DockerfileLint`, `ListTargets`.
  - Pipeline in `toDispatchState`: parse -> lint setup -> stage graph build -> target resolve -> reachability -> dispatch -> finalize image.
  - `dispatchState` tracks per-stage mutable build state (`llb.State`, image config/history, deps, paths, build args, scan flags, command counters).
  - SBOM toggles via non-env args `BUILDKIT_SBOM_SCAN_CONTEXT` / `BUILDKIT_SBOM_SCAN_STAGE`.
  - Reproducibility hook: `SOURCE_DATE_EPOCH` resolution wiring.
- **Dependencies:** BuildKit `llb`, `imagemetaresolver`, `sourceresolver`; Dockerfile parser/instructions/shell/linter; platform parsing (`containerd/platforms`), image refs, OCI/Docker image specs, `errgroup`.
- **Integration role:** Central orchestrator used by higher-level frontend subrequests (build, lint, outline, targets, convertllb). Other `convert_*` files plug instruction-specific logic into `dispatch(...)`.
- **Risks/edge cases:**
  - Heavy mutable state (`dispatchState`, `cmdIndex`, shared `paths`) can hide ordering bugs.
  - Behavior depends on capability checks (`LLBCaps`), so runtime feature drift can alter emitted LLB.
  - Stage/name resolution and deferred onbuild dependency injection can create hard-to-debug graph changes.
  - `SOURCE_DATE_EPOCH` may mutate build args (`setBuildArgValue`) and affect caching/reproducibility unexpectedly.
- **Study notes:** Trace one full path (`Dockerfile2LLB -> toDispatchState -> dispatchStages -> dispatchRun/dispatchCopy`) and separately inspect lint-only path (`DockerfileLint`) to understand error/warning handling differences.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/dockerfile2llb/convert_copy.go`
- **Purpose:** Implements `ADD`/`COPY` execution into LLB file ops, supporting local context, stage-to-stage copy, HTTP sources, Git refs, inline heredoc content, chmod/chown, `--parents`, checksum, unpack, and link/merge optimizations.
- **Important symbols/config:**
  - `copyConfig` models all copy semantics.
  - `dispatchCopy` is the main dispatcher.
  - Source-type routing: local path vs HTTP (`isHTTPSource`) vs Git (`isGitSource`).
  - Validation: checksum usage constraints, chmod parsing (octal or symbolic), Dockerignore linting hook (`validateCopySourcePath`).
  - `CapMergeOp` + `link` path uses merge strategy for efficient linked copy behavior.
- **Dependencies:** `llb` file ops, Dockerfile git parser (`dfgitutil`), digest parsing, path normalization (`util/system`), pattern matcher, capability constants.
- **Integration role:** Called by `dispatch(...)` for `AddCommand` and `CopyCommand`; contributes to stage context path tracking and image history.
- **Risks/edge cases:**
  - Mixed remote/local ADD semantics are subtle; unpack behavior differs by source type.
  - `--parents` wildcard/required path handling can be surprising.
  - Git/URL checksum mismatch errors can be user-hostile without clear source expansion context.
  - Progress-group/cmd index manipulation (`d.cmdIndex--`) is fragile for log ordering.
- **Study notes:** Compare generated `llb.CopyInfo` flags across source types; verify how `AttemptUnpack` and `AllowEmptyWildcard` affect reproducibility and cache keys.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/dockerfile2llb/convert_expose.go`
- **Purpose:** Parses and validates `EXPOSE` ports, normalizes to `<port>/<proto>`, writes to image config and history, and emits lint warnings for format/protocol casing.
- **Important symbols/config:**
  - `dispatchExpose` expands env vars in port tokens before parsing.
  - `portSpecs` encapsulates parser with optional lint/location context.
  - Parsing helpers: `splitParts`, `splitProtoPort`, `parsePortRange`, `parsePortNumber`.
  - Supports `tcp`/`udp`/`sctp`; defaults to `tcp`.
- **Dependencies:** Dockerfile shell expansion, linter rules, Go `net` for IP validation.
- **Integration role:** Called during command dispatch for `ExposeCommand`; affects final image metadata only (no filesystem op).
- **Risks/edge cases:**
  - Legacy acceptance of host IP/host port in EXPOSE (flagged by TODO) may preserve questionable Docker compatibility.
  - Port ranges can explode output size if very large.
- **Study notes:** Check lint vs hard-error boundaries: invalid proto/range fails build, while host-ip/host-port format is linted.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/dockerfile2llb/convert_norundevice.go`
- **Purpose:** Build-tag fallback when `dfrundevice` is disabled; rejects RUN device usage.
- **Important symbols/config:** `dispatchRunDevices` returns explicit feature-gated error if devices are present.
- **Dependencies:** Dockerfile `instructions.GetDevices`, `llb` run options.
- **Integration role:** Selected by Go build tags; used by `dispatchRun` when frontend lacks labs device feature.
- **Risks/edge cases:** Error message ties support to frontend version; mismatch with actual enabled features could confuse users.
- **Study notes:** Compare with `convert_rundevice.go` for enabled-path behavior.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/dockerfile2llb/convert_rundevice.go`
- **Purpose:** Build-tag enabled implementation for RUN `--device` to LLB CDI device options.
- **Important symbols/config:** `dispatchRunDevices` maps each parsed device to `llb.AddCDIDevice`, marks optional devices when `Required` is false.
- **Dependencies:** `llb` CDI options and Dockerfile device parser.
- **Integration role:** Plugged into `dispatchRun`; complements capability-based device handling in `dispatchRun`.
- **Risks/edge cases:** Assumes instruction parser correctness; no additional validation here.
- **Study notes:** Device enablement is split across compile-time tags and runtime caps; both paths matter.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/dockerfile2llb/convert_runmount.go`
- **Purpose:** Detects RUN mount dependencies and converts `RUN --mount=...` specs into LLB mount options (bind/cache/tmpfs/secret/ssh).
- **Important symbols/config:**
  - `detectRunMount` pre-populates command source-stage deps.
  - `dispatchRunMounts` handles mount-type-specific options and stage/context path usage accounting.
  - Cache mount persistence via `llb.AsPersistentCacheDir(namespace/cacheID, sharing)`.
  - UID/GID/mode support for cache roots via `setCacheUIDGID`.
- **Dependencies:** Dockerfile mount parser, `llb` mount/run APIs, capability check `CapExecMountBindReadWriteNoOutput`, path normalization.
- **Integration role:** Called by `dispatchRun`; influences DAG deps, run options, and incremental context path filtering.
- **Risks/edge cases:**
  - Relative target resolution depends on current state dir; unexpected workdir can alter mount path.
  - Root mount target `/` rejected; breaks some naïve specs.
  - Index-coupled `sources[i]` assumes mount list and detected sources stay aligned.
- **Study notes:** Follow how `mount.From` defaults for cache (`scratch`) and how that affects dependency graph and reachability.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/dockerfile2llb/convert_runnetwork.go`
- **Purpose:** Maps RUN network mode flags to LLB network modes.
- **Important symbols/config:** `dispatchRunNetwork` supports `default`, `none`, `host`; unknown modes error.
- **Dependencies:** Dockerfile instruction metadata, `pb.NetMode`, `llb.Network`.
- **Integration role:** Optional run option injected by `dispatchRun`.
- **Risks/edge cases:** Strict enum handling may reject future/experimental modes unless updated.
- **Study notes:** Small but policy-critical for sandboxing/network isolation.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/dockerfile2llb/convert_runsecurity.go`
- **Purpose:** Maps RUN security flags to LLB security mode.
- **Important symbols/config:** `dispatchRunSecurity` supports `insecure` and `sandbox`; others error.
- **Dependencies:** instruction parser, `pb.SecurityMode`, `llb.Security`.
- **Integration role:** Adds exec security option in `dispatchRun`.
- **Risks/edge cases:** Unknown modes hard-fail; compatibility depends on instruction parser values.
- **Study notes:** Pair with frontend version/capability policies when analyzing security behavior.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/dockerfile2llb/convert_secrets.go`
- **Purpose:** Implements RUN secret mounts and secret env masking for progress/log readability.
- **Important symbols/config:**
  - `dispatchSecret` resolves secret ID from `source/cacheID/target`, sets default target `/run/secrets/<id>`, handles required/optional/env/uid/gid/mode.
  - Records secret usage in `outline.secrets`.
  - `withSecretEnvMask` overlays env vars used by secret mounts with `"****"` during command-name rendering.
- **Dependencies:** `llb` secret APIs, Dockerfile mount metadata, shell env abstraction.
- **Integration role:** Called from `dispatchRunMounts`; contributes to outline subrequest and safer command display.
- **Risks/edge cases:** Masking only affects displayed env context, not command literal arguments.
- **Study notes:** Distinguish runtime secret injection from lint rule that discourages ARG/ENV secret keys (`validations.go`).

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/dockerfile2llb/convert_ssh.go`
- **Purpose:** Implements RUN SSH socket mounts.
- **Important symbols/config:**
  - `dispatchSSH` rejects `source` for ssh mounts.
  - Default ID `"default"` when none given.
  - Tracks requiredness/location in `outline.ssh`.
  - Supports target socket path and uid/gid/mode socket options.
- **Dependencies:** `llb` SSH options, Dockerfile mount parser.
- **Integration role:** Invoked via `dispatchRunMounts`; contributes build-time ssh forwarding and outline metadata.
- **Risks/edge cases:** Uses `llb.SSHID(m.CacheID)` while defaulted local `id` is only for outline; potential ID/default mismatch worth verifying in wider code/tests.
- **Study notes:** Validate expected behavior when `CacheID` empty and `Target` set.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/dockerfile2llb/convertllb.go`
- **Purpose:** Converts final `llb.State` into structured `convertllb.Result` (digest-indexed ops + metadata/source).
- **Important symbols/config:** `dispatchState.ConvertLLB`, marshals state, unmarshals each op, computes digest key.
- **Dependencies:** BuildKit `pb.Op`, `digest`.
- **Integration role:** Backend for subrequest API that exposes raw LLB graph for tooling/debugging.
- **Risks/edge cases:** Unmarshal failures on malformed op bytes hard-fail request.
- **Study notes:** Useful for graph introspection without executing build.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/dockerfile2llb/defaultshell.go`
- **Purpose:** OS-specific fallback shell for shell-form commands.
- **Important symbols/config:** `defaultShell("windows") => cmd /S /C`, else `/bin/sh -c`.
- **Dependencies:** none.
- **Integration role:** Used by `withShell` for RUN/CMD/ENTRYPOINT shell forms when image config has no `SHELL`.
- **Risks/edge cases:** Minimal; behavior mirrors Docker defaults.
- **Study notes:** Important for command string equivalence/caching across OS targets.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/dockerfile2llb/epoch.go`
- **Purpose:** Resolves `SOURCE_DATE_EPOCH` build arg to a deterministic timestamp from explicit unix time, build context, named context, or special source-only stage (remote ADD from HTTP/Git).
- **Important symbols/config:**
  - Entry points: `resolveSourceDateEpochValue`, `formatSourceDateEpochValue`.
  - Source-state resolution: `resolveSourceDateEpochState` and strict stage validator `sourceDateEpochStageSource`.
  - Metadata extraction: Git commit time or HTTP Last-Modified (`sourceDateEpochFromMetadata`); archive fallback scans tar entries for max modtime.
  - Uses gateway `ResolveSourceMetadata` and, for HTTP fallback, `Solve + ReadFile`.
- **Dependencies:** Dockerfile parser/instructions/shell, BuildKit gateway client, source resolver, git object parser, archive decompression/tar.
- **Integration role:** Called early in main conversion to normalize epoch and write back concrete arg value for downstream history/filesystem timestamps.
- **Risks/edge cases:**
  - Strict stage rules (must be `FROM scratch` + exactly one remote ADD) can surprise users.
  - Non-archive HTTP payload returns nil epoch (when allowed), potentially reducing determinism.
  - Extra solve/read for HTTP fallback can add cost/latency.
- **Study notes:** This is reproducibility-critical logic; verify how resolved epoch propagates into `commitToHistory` and file creation timestamps (`dispatchWorkdir` mkdir path).

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/dockerfile2llb/image.go`
- **Purpose:** Image metadata utilities: deep-ish clone helpers and empty image template creation.
- **Important symbols/config:**
  - `clone`, `cloneX` avoid shared mutable slices/maps in config/history.
  - `emptyImage(platform)` seeds architecture/OS/rootfs, default workdir, and PATH (non-Windows).
- **Dependencies:** Docker/OCI image spec types, system default path helper.
- **Integration role:** Used heavily when inheriting base stages and initializing `scratch`-based states.
- **Risks/edge cases:** Clone coverage must stay in sync with schema fields; missing deep copies can cause shared-state bugs.
- **Study notes:** Check future spec field additions for clone completeness.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/dockerfile2llb/outline.go`
- **Purpose:** Captures and emits build outline metadata (args/secrets/ssh with locations/descriptions) for subrequest consumers.
- **Important symbols/config:**
  - `outlineCapture` stores discovered `allArgs`, `usedArgs`, `secrets`, `ssh`.
  - Recursive aggregation methods on `dispatchState`: `args`, `secrets`, `ssh` traverse base/deps with dedupe maps.
  - `markAllUsed` expands arg dependency closure.
  - `Outline(dt)` sorts by source location and builds `outline.Outline`.
- **Dependencies:** Dockerfile parser range types, subrequest outline type, solver pb location structs.
- **Integration role:** Populated during dispatch (`dispatchArg`, `dispatchSecret`, `dispatchSSH`), exposed via `Dockerfile2Outline`.
- **Risks/edge cases:** Dedupe by key only can hide same-name entries from distinct contexts.
- **Study notes:** Good map of “inputs required to build target” independent of LLB execution details.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/dockerfile2llb/platform.go`
- **Purpose:** Computes effective build/target platform settings and injects default platform-related build args.
- **Important symbols/config:**
  - `platformOpt` (`targetPlatform`, `buildPlatforms`, `implicitTarget`).
  - `buildPlatformOpt` applies defaults: if none specified, use host default; if target set and builds absent, derive builds from target.
  - `defaultArgs` sets `BUILD*`, `TARGET*`, `TARGETSTAGE` with optional overrides from user build args.
- **Dependencies:** containerd `platforms`, OCI platform type, `llb.EnvList`.
- **Integration role:** Used at conversion start; shapes base image resolution, command labels, and env expansion behavior.
- **Risks/edge cases:** User overrides of synthetic vars can create non-intuitive platform behavior.
- **Study notes:** Track `implicitTarget` usage in final image normalization and auto-detection paths.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/dockerfile2llb/validations.go`
- **Purpose:** Central validation/lint helpers for Dockerfile conversion (stage names, instruction casing, variable usage, dependency cycles, secret-like ARG/ENV names, platform checks, COPY ignored files).
- **Important symbols/config:**
  - Graph correctness: `validateCircularDependency`.
  - Naming/style: `validateStageNames`, `validateCommandCasing`, `validateUsedOnce`.
  - Arg/platform checks: `reportUnusedFromArgs`, `reportRedundantTargetPlatform`, `reportConstPlatformDisallowed`, `validateBaseImagesWithDefaultArgs`, `validateBaseImagePlatform`.
  - Secret-key heuristic: regexes from `getSecretsRegex`, enforced by `validateNoSecretKey`.
  - Dockerignore-related lint: `validateCopySourcePath`.
- **Dependencies:** linter rules, parser locations, suggestion engine, reference/platform parsers, pattern matcher.
- **Integration role:** Invoked throughout `convert.go` and instruction dispatch paths; primarily warning generation but some hard validation errors.
- **Risks/edge cases:**
  - Heuristic secret regex may produce false positives/negatives.
  - Casing majority rule may be noisy in mixed-style Dockerfiles.
  - Circular dependency errors rely on DFS order; reported command chain may not always be minimal.
- **Study notes:** Distinguish true build failures vs lint-only findings; many checks intentionally warn to preserve Docker compatibility.

