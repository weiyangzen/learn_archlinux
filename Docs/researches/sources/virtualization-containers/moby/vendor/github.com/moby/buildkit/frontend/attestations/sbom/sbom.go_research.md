# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/attestations/sbom/sbom.go

Source group: `group-033576-6dc90cd10fa4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/attestations/sbom/sbom.go`

### Purpose
Implements SBOM attestation plumbing for BuildKit frontends:
- Builds a `Scanner` closure from a scanner image reference (`CreateSBOMScanner`).
- Executes scanner container against core/extras source mounts.
- Returns a BuildKit `result.Attestation[*llb.State]` marked as in-toto SPDX.
- Provides `HasSBOM` helper to detect SPDX attestations in a result.

### Important symbols / configuration
- Constants:
  - `CoreSBOMName = "sbom"`
  - `ExtraSBOMPrefix = "sbom-"`
  - `srcDir = "/run/src/"`, `outDir = "/run/out/"`
- Type:
  - `Scanner`: function signature that scans one `llb.State` plus optional `extras`.
- `CreateSBOMScanner(...)`:
  - Resolves scanner image config via `sourceresolver.NewImageMetaResolver(...).ResolveImageConfig`.
  - Extracts scanner command from image `Entrypoint + Cmd`; errors if empty.
  - Injects env:
    - `BUILDKIT_SCAN_DESTINATION=/run/out/`
    - `BUILDKIT_SCAN_SOURCE=/run/src/core/sbom`
    - Optional `BUILDKIT_SCAN_SOURCE_EXTRAS=/run/src/extras/`
    - User params as `BUILDKIT_SCAN_<K>=<V>`
  - Mounts:
    - `/tmp` tmpfs scratch
    - core source mount readonly
    - extras mounts readonly under `extras/sbom-<name>`
    - output mount at `/run/out/`
  - Attestation metadata:
    - `Kind: Bundle`
    - `AttestationReason: SBOM`
    - `AttestationSBOMCore: "sbom"`
    - In-toto predicate type: `SPDX`
- `HasSBOM[T]`:
  - Scans `res.Attestations` and returns true if any `PredicateType == SPDX`.

### Dependencies
- BuildKit internals: `llb`, `sourceresolver`, `gateway/pb`, `solver/result`.
- OCI image config parsing: `opencontainers/image-spec`.
- In-toto predicate constants: `in-toto-golang`.
- Utility/error packages: `encoding/json`, `strings`, `path`, `pkg/errors`.

### Integration role
- Sits between frontend build graph state and attestation output.
- Uses scanner image as an execution unit, standardizing input/output paths and env contract.
- Produces attestation artifact state consumed by BuildKit’s result/attestation pipeline.

### Risks / edge cases
- Scanner image without effective command (`Entrypoint+Cmd`) hard-fails.
- `params` keys are concatenated directly into env var names (`BUILDKIT_SCAN_<K>`); malformed keys may create invalid/unexpected envs.
- `extras` map iteration order is non-deterministic; mount ordering may vary (usually harmless unless scanner assumes order).
- Assumes scanner understands BuildKit env/path contract and writes output to `/run/out/`; otherwise attestation may be empty/invalid.

### Study notes
- This file defines the runtime contract for SBOM scanner images (paths + env names).
- Predicate is fixed to SPDX at creation time; `HasSBOM` detection is purely predicate-based.
- Good follow-up files for deeper flow: attestation consumption/serialization in BuildKit `solver/result` and frontend gateway attestation handling.

