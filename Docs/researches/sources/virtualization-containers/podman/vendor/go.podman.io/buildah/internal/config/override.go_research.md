# Research: sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/config/override.go

Source group: `group-035567-8a9f04cc6e37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/config/convert.go`

- **Purpose**: Bidirectional conversion between `github.com/fsouza/go-dockerclient.Config` and `go.podman.io/image/v5/manifest.Schema2Config`.
- **Important symbols/config**:
  - `Schema2ConfigFromGoDockerclientConfig(*dockerclient.Config) *manifest.Schema2Config`
  - `GoDockerclientConfigFromSchema2Config(*manifest.Schema2Config) *dockerclient.Config`
  - Explicit map/slice cloning for `ExposedPorts`, `Labels`, `Volumes`, `Env`, `Cmd`, `Entrypoint`, `OnBuild`.
  - `StopTimeout` handled specially (`int` ↔ `*int` with zero/nil semantics).
- **Dependencies**:
  - Go 1.21+ helpers: `maps.Copy`, `slices.Clone`.
  - External types from `go-dockerclient` and Podman image `manifest`.
- **Integration role**: Acts as a compatibility bridge so Buildah internals can parse/mutate config via Docker-oriented structs while preserving schema2 image config representation.
- **Risks**:
  - `Shell` is assigned directly in `Schema2ConfigFrom...` (no clone), unlike other slices.
  - `StopTimeout` zero value cannot be distinguished from “unset” in one direction.
  - Assumes input pointers are non-nil (no nil-guard on `config` / `s2config`).
- **Study notes**: This file is mostly data-shape normalization with light semantic translation (`StopTimeout`, healthcheck pointer conversion).

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/config/executor.go`

- **Purpose**: Minimal `imagebuilder` executor implementation that only supports config mutation workflows; refuses filesystem/process instructions.
- **Important symbols/config**:
  - `type configOnlyExecutor struct{}`
  - Rejects: `Preserve`, `Copy` (when copies exist), `Run`.
  - Accepts/no-op: `EnsureContainerPath`, `EnsureContainerPathAs`.
  - `UnrecognizedInstruction` returns contextual error with original instruction text.
- **Dependencies**:
  - `github.com/openshift/imagebuilder` (`Step`, `Run`, `Copy` types).
  - `github.com/fsouza/go-dockerclient` for `Run` signature.
- **Integration role**: Used by override parsing to process Dockerfile-like change instructions and update `RunConfig` without doing container execution or file-copy side effects.
- **Risks**:
  - Any override containing `RUN`, `ADD`, or `COPY` hard-fails.
  - “Path ensure” methods are permissive no-ops; safe for config-only flow but unsuitable if reused elsewhere.
- **Study notes**: This is an intentional policy gate, not a general executor.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/config/override.go`

- **Purpose**: Apply override inputs from two sources: Dockerfile-style `changes` strings and/or a partial schema2 config, then merge into OCI or Docker image config.
- **Important symbols/config**:
  - Selection helpers:
    - `firstStringElseSecondString`
    - `firstSliceElseSecondSlice`
    - `firstSlicePairElseSecondSlicePair`
  - Env merge logic: `mergeEnv(a, b)` with key override by later entries and host-env expansion when `KEY` lacks `=`.
  - Parser/executor pipeline: `parseOverrideChanges(...)` parses synthetic Dockerfile, runs steps via `imagebuilder.NewBuilder` + `configOnlyExecutor`, then converts back through `convert.go`.
  - Public merge APIs:
    - `OverrideOCI(*v1.ImageConfig, []string, *manifest.Schema2Config) error`
    - `OverrideDocker(*docker.Config, []string, *manifest.Schema2Config) error`
- **Dependencies**:
  - `github.com/openshift/imagebuilder` for instruction parsing/execution.
  - `go.podman.io/buildah/docker` and OCI `v1.ImageConfig`.
  - Conversion helpers in same package (`GoDockerclientConfigFromSchema2Config`, `Schema2ConfigFromGoDockerclientConfig`).
- **Integration role**: Central override engine used to reconcile CLI/build-time mutations into final image config objects across OCI and Docker schema variants.
- **Risks**:
  - `mergeEnv` depends on current process environment for bare keys (`KEY`), creating host-dependent output.
  - Some fields are overwritten even when override values are zero/empty (e.g., booleans, `StopSignal`), which may clear existing values.
  - `dconfig.OnBuild = overrideConfig.OnBuild` is direct assignment (no clone), unlike other list handling.
  - Change parsing supports only instructions accepted by `configOnlyExecutor`; unsupported instructions error out.
- **Study notes**:
  - Merge semantics differ by field: some “replace if non-empty,” some “union,” some unconditional assignment.
  - Understanding this file requires tracking both parsed instruction effects (via `RunConfig`) and explicit post-merge rules in each override function.

