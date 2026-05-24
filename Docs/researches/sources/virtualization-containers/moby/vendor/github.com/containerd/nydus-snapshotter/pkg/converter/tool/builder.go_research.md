# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/nydus-snapshotter/pkg/converter/tool/builder.go

Source group: `group-033238-f1ef58421eb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/nydus-snapshotter/pkg/converter/tool/builder.go`

### Purpose
Wrapper layer around `nydus-image` CLI invocations for three conversion flows:
- `Pack`/`packRef`: build RAFS artifacts from directory or OCI/tar ref inputs.
- `Merge`: merge multiple RAFS bootstraps and parse emitted blob IDs.
- `Unpack`: export a RAFS bootstrap (plus blob/backend) back to tar output.

### Important symbols and configuration
- `PackOption`, `MergeOption`, `UnpackOption`: runtime config structs for command construction.
- `buildPackArgs`: central argument builder for `create`, with defaults:
  - `FsVersion` default `"6"`.
  - prefetch policy forced to `"fs"`.
  - prefetch patterns default `"/"` (fed via `stdin`).
- Feature-gated flags:
  - `FeatureTar2Rafs` switches to `--type tar-rafs --blob-inline-meta` (+ `blob-toc` for fs v6).
  - `FeatureBatchSize` enables `--batch-size`.
  - `Encrypt` enables `--encrypt`.
- Timeout behavior:
  - Optional `context.WithTimeout`.
  - `isSignalKilled` heuristic maps command failure text to possible timeout.
- `Merge` output contract:
  - reads `--output-json` file into `outputJSON{Blobs []string}`.
  - converts hex blob IDs to `digest.Digest` (`sha256`).

### Dependencies
- Stdlib: `context`, `os/exec`, `encoding/json`, `os`, `time`, `strings`, `fmt`.
- External:
  - `github.com/opencontainers/go-digest` for canonical digest objects.
  - `github.com/pkg/errors` for wrapped errors.
  - `github.com/sirupsen/logrus` for logging.
- Runtime external dependency: `option.BuilderPath` executable (`nydus-image`-compatible CLI).

### Integration role
Acts as the process-execution bridge between converter logic and actual image-building binary. Upstream components can pass high-level options without hand-crafting CLI args, while still getting structured outputs (`[]digest.Digest` for merge).

### Risks / edge cases
- `Unpack` backend parsing does unchecked nested assertions: `config["backend"].(map[string]interface{})` can panic if schema differs.
- `isSignalKilled` relies on error string matching; brittle across platforms/locales.
- `Merge` assumes output JSON blob IDs are valid SHA256 hex; invalid values may fail later or create bad digest objects.
- Defaults (e.g., prefetch `"/"`, fs v6) are implicit and may surprise callers expecting explicit control.
- `logger.Writer()` stream usage could introduce noisy interleaved logs under concurrency.

### Study notes
- Compare this wrapper’s arg conventions with current `nydus-image` CLI docs to detect drift.
- Trace callers of `PackOption.Features` to see how detection (in `feature.go`) influences actual build path.
- Add defensive validation around backend config shape if hardening work is planned.

---

## `sources/virtualization-containers/moby/vendor/github.com/containerd/nydus-snapshotter/pkg/converter/tool/feature.go`

### Purpose
Feature-detection/cache module for `nydus-image create` capabilities. It probes CLI help text once, filters requested features by support, and returns a stable detected set.

### Important symbols and configuration
- Types:
  - `type Feature string`
  - `type Features map[Feature]struct{}`
- Feature constants:
  - `FeatureTar2Rafs` (`--type tar-rafs`)
  - `FeatureBatchSize` (`--batch-size`)
  - `FeatureEncrypt` (`--encrypt`)
- Env kill switch:
  - `NYDUS_DISABLE_TAR2RAFS` disables tar2rafs even if detectable.
- Utility methods:
  - `Add`, `Remove`, `Contains`, `Equals`.
- Detection path:
  - `GetHelp(builder)` runs `builder create -h`.
  - `detectFeature` checks full token and (for two-part features) both pieces separately.
  - `DetectFeatures` uses `sync.Once` + global `requiredFeatures/detectedFeatures`.

### Dependencies
- Stdlib: `context`, `os/exec`, `strings`, `sync`, `os`, `fmt`.
- External: `logrus` for warnings.
- Runtime dependency: accessible `builder` binary with `create -h` output.

### Integration role
Provides capability negotiation so command builders can safely append optional flags only when supported by the local `nydus-image` version, preventing hard CLI failures from unknown options.

### Risks / edge cases
- Global singleton behavior (`sync.Once`) means first call fixes state process-wide.
- Subsequent calls with a different `required` set return error (`features changed`), which can be problematic in mixed workflows/tests.
- `GetHelp` swallows execution errors and returns `nil`; detection then silently treats all features as unsupported.
- String containment matching is heuristic; may mis-detect if help text format changes.

### Study notes
- Review callers to ensure `DetectFeatures` is invoked with a stable required set.
- For testability and multi-builder scenarios, consider replacing global once-cache with per-builder/per-required-key cache.
- Evaluate whether detection failure should be explicit error instead of “all unsupported + warnings.”

