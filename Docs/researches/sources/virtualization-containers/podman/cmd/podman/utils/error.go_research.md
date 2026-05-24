# Research: sources/virtualization-containers/podman/cmd/podman/utils/error.go

Source group: `group-034585-67dff6b2607e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/cmd/podman/utils/alias.go`

**Purpose**
- Centralizes CLI flag backward-compatibility aliases for Podman commands using `pflag` normalization hooks.
- Lets old flag names continue working while mapping to current canonical names.

**Important symbols / configuration**
- `AliasFlags(*pflag.FlagSet, name string) pflag.NormalizedName`
- `TimeoutAliasFlags(*pflag.FlagSet, name string) pflag.NormalizedName`
- Explicit mappings include:
  - `dns-opt -> dns-option`
  - `healthcheck-* -> health-*` variants
  - `net -> network`
  - `namespace -> ns`
  - `storage -> external`
  - `notruncate -> no-trunc`
  - `override-arch/os/variant -> arch/os/variant`
  - `timeout -> time` (separate function)

**Dependencies**
- `github.com/spf13/pflag` for normalized flag-name handling.

**Integration role**
- Intended to be registered as a normalize func on command flag sets so callers can accept legacy CLI syntax transparently.
- Helps preserve UX and script compatibility across CLI renames.

**Risks**
- Hardcoded map can drift from actual flag deprecations/renames.
- Silent remapping may hide user confusion if semantics of old/new flags differ over time.
- Two alias functions (`AliasFlags`, `TimeoutAliasFlags`) split behavior; incorrect registration order/scope could cause inconsistent behavior across commands.

**Study notes**
- Verify where each normalize func is attached in command setup.
- Cross-check mappings against release notes/deprecation docs to ensure completeness.
- Confirm whether aliases apply globally or per-command (important for conflict handling).

---

## FILE: `sources/virtualization-containers/podman/cmd/podman/utils/error.go`

**Purpose**
- Provides utility error handling for CLI output behavior and exit-code normalization, especially across local vs remote execution paths.

**Important symbols / configuration**
- `type OutputErrors []error`
- `func (o OutputErrors) PrintErrors() (lastError error)`
  - Prints all but last error to `stderr`, returns last error for caller propagation.
- `ExitCodeFromBuildError(errorMsg string) (int, error)`
  - Parses text containing `exit status N` and returns parsed code.
  - Falls back to `buildahCLI.ExecErrorCodeGeneric` on parse failure.
- `HandleOSExecError(err error) error`
  - If `*exec.ExitError`: sets Podman exit code from subprocess and suppresses error return.
  - Maps not found to exit `127`, permission denied to `126`, returning error for message visibility.

**Dependencies**
- Standard library: `errors`, `fmt`, `os`, `os/exec`, `strconv`, `strings`.
- `go.podman.io/buildah/pkg/cli` for generic exec error code constant.
- `go.podman.io/podman/v6/cmd/podman/registry` for global exit code state.

**Integration role**
- Normalizes exit behavior to match shell/container conventions.
- Supports remote-client scenarios where structured exit code may be lost and only message text is available.
- Prevents noisy duplicate `exit status X` output for expected subprocess failures.

**Risks**
- `ExitCodeFromBuildError` uses fragile string splitting; format changes/localization can break parsing.
- `PrintErrors` intentionally drops printed output for final error (returned only); caller must surface it or user may miss context.
- Global exit-code mutation via `registry.SetExitCode` may create coupling/order sensitivity in larger command flows.

**Study notes**
- Trace call sites of `PrintErrors` to confirm last error is consistently returned to command layer.
- Validate remote error message formats from build backends for parser robustness.
- Check test coverage for `126/127` mapping and `exec.ExitError` suppression behavior.

---

## FILE: `sources/virtualization-containers/podman/cmd/podman/utils/utils.go`

**Purpose**
- Miscellaneous CLI helpers for filesystem checks, prune-result reporting, checkpoint-image validation, string cleanup, and JSON output formatting.

**Important symbols / configuration**
- Filesystem helpers:
  - `IsDir(path string) bool`
  - `FileExists(path string) bool` (file-only, excludes directories)
- Prune printers:
  - `PrintPodPruneResults`
  - `PrintContainerPruneResults`
  - `PrintVolumePruneResults`
  - `PrintImagePruneResults`
  - `PrintNetworkPruneResults`
- Checkpoint validation:
  - `IsCheckpointImage(ctx, namesOrIDs) (bool, error)`
  - Requires checkpoint annotation `define.CheckpointAnnotationRuntimeName`.
  - Verifies image runtime requirement matches `hostInfo.Host.OCIRuntime.Name`.
- Utility transforms/output:
  - `RemoveSlash([]string) []string` strips leading `/`.
  - `PrintGenericJSON(data any) error` with `SetEscapeHTML(false)` and fixed indent.

**Dependencies**
- Standard library: `context`, `encoding/json`, `fmt`, `os`, `strings`.
- Podman internals:
  - `registry` for image/container engines.
  - `define` for checkpoint annotation key.
  - `entities` and `reports` for prune/inspect result types.

**Integration role**
- Shared by multiple command handlers to keep output and validation logic consistent.
- Bridges CLI presentation with engine/domain result structs.
- `IsCheckpointImage` is a guardrail before operations relying on checkpoint image/runtime compatibility.

**Risks**
- In `PrintContainerPruneResults` and `PrintImagePruneResults`, IDs print even when per-item errors exist; may imply success ambiguously.
- `IsCheckpointImage` error messages use first image ID (`imgID`) even while iterating multiple images, potentially misleading diagnostics.
- `FileExists` conflates all stat errors to `false`; hides permission vs absence distinction.
- Fixed JSON indentation may be nonstandard for some tooling expectations.

**Study notes**
- Compare prune output semantics with Docker/Podman UX expectations for partial failures.
- Review callers of `IsCheckpointImage` for multi-image handling assumptions and user-facing error clarity.
- Check whether `RemoveSlash` is used for container names/paths where leading slash has semantic meaning.

