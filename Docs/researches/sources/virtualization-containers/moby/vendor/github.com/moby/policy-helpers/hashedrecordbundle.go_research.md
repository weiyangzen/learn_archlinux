# Research: sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/hashedrecordbundle.go

Source group: `group-033756-0edea26aa7fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/.gitignore`
- **Purpose:** Excludes local build output directory `bin` from version control.
- **Important symbols/config:** Single ignore rule: `bin`.
- **Dependencies:** None.
- **Integration role:** Aligns with bake target `binary` output (`dest = "bin/"`) so generated binaries are not committed.
- **Risks:** If other generated paths appear later and are not ignored, vendor diffs may become noisy.
- **Study notes:** Track whether build pipelines emit artifacts outside `bin/`.

### `sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/.golangci.yml`
- **Purpose:** Strict lint/format policy for Go code quality and API usage constraints.
- **Important symbols/config:**
  - `linters.default: none` + explicit enable list (security, correctness, style, test quality).
  - `depguard` blocks legacy containerd package paths and deprecated `io/ioutil`.
  - `forbidigo` bans specific APIs/patterns (e.g., some `context` calls, direct `logrus`, `fmt.Errorf`, `platforms.DefaultString`).
  - `importas` enforces aliases (`cerrdefs`, `ocispecs`, `digest`) with `no-unaliased: true`.
  - `gosec` exclusions and `G306: "0644"` config.
  - Exclusions for generated code and examples.
  - Formatters: `gofmt`, `goimports`.
- **Dependencies:** `golangci-lint` v2 semantics; project conventions around logging/errors/context.
- **Integration role:** Acts as policy gate in `docker-bake.hcl` `lint` / `validate-all`.
- **Risks:** High strictness can block upgrades or backports; forbidden patterns may require nontrivial refactors.
- **Study notes:** For any lint failure, first check if it is intentional policy (`depguard`/`forbidigo`) vs incidental style.

### `sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/Dockerfile`
- **Purpose:** Multi-stage build and trust-material extraction/validation pipeline; builds `policy-helper` binary.
- **Important symbols/config:**
  - Build args: `ALPINE_VERSION`, `ROOT_SIGNING_VERSION`, `GOLANG_VERSION`, `XX_VERSION`, `DOCKER_HARDENED_IMAGES_KEYRING_VERSION`.
  - Remote `ADD` from GitHub repos to fetch sigstore root-signing data and DHI keyring.
  - Validation stages compare generated roots against repo-tracked files via `diff`.
  - Cross-platform builder uses `tonistiigi/xx` + `xx-go`.
- **Dependencies:** Docker BuildKit features (`--mount`, `#syntax ... labs`), remote Git contexts, Go toolchain, xx tool.
- **Integration role:** Backing Dockerfile for bake targets (`binary`, `tuf-root`, `validate-*`, `dhi-pubkey`).
- **Risks:** Reproducibility and supply-chain risk from remote `ADD`; network reliance; pinned commit drift vs expected roots.
- **Study notes:** Validate commit pins in bake vars and confirm `roots/` snapshots are kept in sync.

### `sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/LICENSE`
- **Purpose:** Declares Apache License 2.0 terms for this vendored component.
- **Important symbols/config:** Standard Apache-2.0 grants, patent clause, redistribution conditions, disclaimer/limitation.
- **Dependencies:** Legal compliance processes for redistribution and modification.
- **Integration role:** Governs how Moby can vendor/ship/modify policy-helpers code.
- **Risks:** Missing attribution/notice handling in downstream packaging could violate license terms.
- **Study notes:** Check whether a `NOTICE` file exists elsewhere in module when preparing redistributions.

### `sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/Makefile`
- **Purpose:** Wrapper task to refresh vendored dependencies/content via buildx bake.
- **Important symbols/config:**
  - `vendor` target builds into temp dir, wipes local `./vendor`, copies generated output back.
  - Uses `docker buildx bake --set "*.output=type=local,dest=..."`
- **Dependencies:** Docker buildx, corresponding bake `vendor` target.
- **Integration role:** Operational entrypoint for regenerating vendor tree in this module.
- **Risks:** `rm -rf ./vendor` is destructive; partial failures could leave workspace inconsistent.
- **Study notes:** Run from correct repo root; consider guarded checks before delete in future hardening.

### `sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/README.md`
- **Purpose:** Minimal project descriptor.
- **Important symbols/config:** Text: “Work in progress policy helpers for Moby & BuildKit.”
- **Dependencies:** None.
- **Integration role:** Signals unstable/WIP status of module.
- **Risks:** Sparse docs increase onboarding/debug time.
- **Study notes:** Expect behavior/details to be inferred from code and bake/docker targets.

### `sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/docker-bake.hcl`
- **Purpose:** Central build/test/lint orchestration for roots generation, validation, linting, vendoring, and binary outputs.
- **Important symbols/config:**
  - Pin variables for `ROOT_SIGNING_VERSION` and `DOCKER_HARDENED_IMAGES_KEYRING_VERSION`.
  - `validate-all` group includes lint, vendor/dockerfile/generated-file checks.
  - `validate-dockerfile` matrix uses `call = "check"`.
  - `binary` and `binary-all` targets; `_all_platforms` includes Linux/Windows/macOS/FreeBSD arches.
  - Targets for `tuf-root`, `dhi-pubkey`, and validation of each.
- **Dependencies:** Buildx bake, Dockerfiles under `hack/dockerfiles/*`, root material directories under `roots/`.
- **Integration role:** CI-like task graph; Makefile depends on this for vendor refresh.
- **Risks:** Pinned commit updates must be coordinated with `roots/` snapshots; multi-platform builds can fail on toolchain drift.
- **Study notes:** `validate-generated-files` currently only checks TUF root; DHI validation exists but is not in that group.

### `sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/errors.go`
- **Purpose:** Defines a domain-specific verification error for missing signature chain components.
- **Important symbols/config:**
  - `type NoSigChainError` with `Target digest.Digest` and `HasAttestation bool`.
  - `Error()` switches message depending on attestation presence.
- **Dependencies:** `opencontainers/go-digest`, `fmt`.
- **Integration role:** Used by image verification flow to distinguish “no signature” vs “no provenance attestation”.
- **Risks:** Boolean-driven message may be too coarse for richer diagnostics.
- **Study notes:** Caller behavior can pattern-match this type for UX or retry policy decisions.

### `sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/hashedrecordbundle.go`
- **Purpose:** Adapts cosign “old bundle”/hashedrekord-style signature manifests to `sigstore-go` verification interfaces.
- **Important symbols/config:**
  - Annotation keys: certificate/signature/bundle constants.
  - `hashedRecordSignedEntity` implements:
    - `verify.SignedEntity`
    - `verify.SignatureContent`
    - `verify.VerificationContent`
  - `newHashedRecordSignedEntity` parses manifest layer annotations, signature, digest, and optionally PEM cert (non-DHI).
  - `TlogEntries()` builds Rekor `tlog.Entry` from parsed bundle.
  - `parseRekorBundle()` supports both newer nested `content.verificationMaterial.tlogEntries` and older cosign bundle shape.
  - `CompareKey`/`ValidAtTime` branch on `isDHI` to use pubkey mode vs cert mode.
- **Dependencies:** `sigstore-go` verify/root/tlog/bundle APIs, Rekor protobuf types, OCI manifest types, `pkg/errors`.
- **Integration role:** Compatibility layer used when signature media type is cosign simple-signing instead of sigstore bundle.
- **Risks:**
  - Accepts partially parsed fields (e.g., int conversions may silently default if parse fails).
  - `HasInclusionPromise/Proof` always true, even when data may be absent/weak.
  - Tight coupling to annotation presence/shape in legacy manifests.
- **Study notes:** Key file for backward compatibility; test coverage around mixed JSON field types and missing annotations is critical.

### `sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/verifier.go`
- **Purpose:** Core verification engine for artifacts and image signature chains using sigstore roots/policies.
- **Important symbols/config:**
  - `Config`: `UpdateInterval`, `RequireOnline`, `StateDir`.
  - `Verifier`: caches `roots.TrustProvider` with `singleflight`.
  - `VerifyArtifact`: verifies provided bundle against digest and (optionally) SLSA predicate requirement.
  - `VerifyImage`: resolves attestation/signature manifests, validates subject consistency, supports:
    - sigstore bundle media type
    - cosign simple-signing + hashedrekord path
  - DHI path rewrites trust root (`dhi.TrustedRoot`) and identity policy (`WithoutIdentitiesUnsafe`), with conditional transparency requirements.
  - Helpers: `loadTrustProvider`, `anyCerificateIdentity` (note typo in function name), `loadBundle`, `rawDigest`, `isSLSAPredicateType`, conversion helpers.
- **Dependencies:** internal packages (`image`, `roots`, `roots/dhi`, `types`), sigstore-go verify/root/bundle/certificate, in-toto SLSA predicate constants, OCI types.
- **Integration role:** Primary API surface for policy helper verification results (`types.SignatureInfo`) consumed by higher-level Moby/BuildKit policy enforcement.
- **Risks:**
  - Broad certificate matcher (`.*` SAN + issuer) effectively accepts any cert identity unless constrained elsewhere.
  - Trust provider init failure is deferred/soft at construction (`tp` may remain nil until use).
  - DHI mode relaxes identity checks (`WithoutIdentitiesUnsafe`), increasing reliance on root/material correctness.
  - Function name typo (`anyCerificateIdentity`) is minor but can hinder discoverability/maintenance.
- **Study notes:** Focus future review on policy strictness (identity matching, timestamp requirements per mode) and failure semantics of trust root refresh/cache behavior.

