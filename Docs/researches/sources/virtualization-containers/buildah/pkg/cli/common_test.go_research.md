# Research: sources/virtualization-containers/buildah/pkg/cli/common_test.go

Source group: `group-027290-bcad444a92a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/pkg/cli/build.go`
- **Purpose:** Converts Cobra CLI state plus parsed flag structs into a fully-populated `define.BuildOptions` for Buildah builds, and returns ancillary outputs (`containerfiles`, cleanup paths).
- **Important symbols/config:**
  - `BuildOptions` (CLI-side aggregate) embeds `LayerResults`, `BudResults`, `UserNSResults`, `FromAndBudResults`, `NameSpaceResults`.
  - `GenBuildOptions(...)` is the main translation/validation pipeline.
  - Constants `MaxPullPushRetries` and `PullPushRetryDelay` define retry defaults (declared here; effective use may be elsewhere).
  - Helpers: `readBuildArgFile`, `readBuildArg`, `getContainerfiles`.
- **Key behavior:**
  - Validates incompatible flags (`--network=none` with DNS flags, `--logsplit` without `--logfile`, `--stage-labels` without `--save-stages`, `rm/force-rm` constraints).
  - Resolves authfile handling, pull policy, build args/files, additional build contexts, context directory (including URL temp extraction), containerfile discovery.
  - Derives runtime/system/build settings: isolation, namespaces, ID maps, compression format/level, cache config, SBOM scan options, timestamps, env expansion (`LookupEnvVarReferences`).
  - Redirects output/log streams based on `Logwriter` and quiet/output modes.
- **Dependencies:** Heavy use of `pkg/parse`, `pkg/util`, `define`, `common/pkg/config`, `common/pkg/auth`, image/reference/compression/types packages, `cobra`, `logrus`, OCI runtime-spec.
- **Integration role:** Central boundary between CLI flag layer and build engine options; enforces CLI semantics before build executor receives config.
- **Risks/edge cases:**
  - Error text for `--cache-from` parse failure formats `iopts.CacheTo` (likely incorrect variable in message).
  - `sbom-image-output` appears twice in the SBOM-flag change condition (redundant, harmless but noisy).
  - Path/URL context handling and symlink evaluation are critical; failures propagate early.
  - `readBuildArg` deletes missing env-derived args, which may surprise users expecting passthrough.
- **Study notes:** This file is the best map of real `buildah build` flag interactions and precedence (CLI flags vs defaults vs `containers.conf` vs environment).

### `sources/virtualization-containers/buildah/pkg/cli/common.go`
- **Purpose:** Defines reusable CLI flag result structs, flag registration/completion builders, default-resolution helpers, and shared translation helpers (env reference expansion, encrypt/decrypt config, manifest format mapping).
- **Important symbols/config:**
  - Result structs: `LayerResults`, `UserNSResults`, `NameSpaceResults`, `BudResults`, `FromAndBudResults`.
  - Flag builders: `GetUserNSFlags`, `GetNameSpaceFlags`, `GetLayerFlags`, `GetBudFlags`, `GetFromAndBudFlags`.
  - Completion maps: corresponding `Get*Completions`.
  - Defaults: `UseLayers`, `DefaultFormat`, `DefaultIsolation`, `DefaultHistory`.
  - Compatibility/utilities: `AliasFlags`, `VerifyFlagsArgsOrder`, `LookupEnvVarReferences`, `DecryptConfig`, `EncryptConfig`, `GetFormat`.
- **Dependencies:** `pflag`, runtime-spec namespace constants, Buildah `define/parse/internal`, Podman common `config/completion`, storage `unshare`, ocicrypt helper/config.
- **Integration role:** Shared CLI schema and behavior used by command wiring; decouples command definitions from downstream execution logic.
- **Risks/edge cases:**
  - Back-compat aliasing (`net`→`network`, etc.) can hide user migration issues if not documented.
  - Many hidden/deprecated flags remain accepted; maintenance complexity risk.
  - `LookupEnvVarReferences` intentionally allows duplicates and broad wildcard expansion (`*`), which can inflate env sets.
  - Comment typo (`FromAndBugResults`) vs actual `FromAndBudResults` may confuse readers.
- **Study notes:** Start here to understand all supported build/from flags, defaults from `containers.conf`, and env var override points (`BUILDAH_*`, `SOURCE_DATE_EPOCH`).

### `sources/virtualization-containers/buildah/pkg/cli/common_test.go`
- **Purpose:** Validates flag-completion consistency and smoke-tests core helper behavior in `common.go`.
- **Important symbols/config:**
  - `testFlagCompletion(...)` enforces: non-bool visible flags must have completions; bool flags must not.
  - Tests cover completion maps for userns, namespace, build, and from+build flag sets.
  - Utility tests: `LookupEnvVarReferences`, `DecryptConfig`, `EncryptConfig`, `GetFormat`.
- **Dependencies:** `testing`, `pflag`, `testify/assert`, Buildah `define`, Podman `completion`.
- **Integration role:** Guards CLI UX quality (shell completion correctness) and prevents regressions in shared parsing helpers.
- **Risks/edge cases:**
  - Completion tests are structural; they do not validate semantic correctness of each completion function.
  - Env lookup tests codify duplicate-preserving behavior; callers must tolerate repeated entries.
- **Study notes:** Useful quick spec for expected wildcard/env expansion semantics and completion policy conventions.

### `sources/virtualization-containers/buildah/pkg/cli/exec_codes.go`
- **Purpose:** Centralizes canonical exec-session exit codes used by CLI/runtime integration.
- **Important symbols/config:**
  - `ExecErrorCodeGeneric = 125`
  - `ExecErrorCodeCannotInvoke = 126`
  - `ExecErrorCodeNotFound = 127`
- **Dependencies:** None (pure constants).
- **Integration role:** Ensures consistent exit-code contract for exec failures across command paths.
- **Risks/edge cases:** Misuse/mismatch with runtime-specific exit semantics would affect scripting and automation expectations.
- **Study notes:** These values align with common container CLI conventions; treat as stable API surface for callers.

