# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/containerimage/identifier.go

Source group: `group-033633-6e09ace174a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/containerimage/identifier.go`

- **Purpose:** Defines source identifier types for container image inputs (`docker-image` and `oci-layout`) and provenance capture behavior.
- **Important symbols/configuration:**
  - `ImageIdentifier`: registry image ref + `Platform`, `ResolveMode`, `RecordType`, optional `LayerLimit`, optional `Checksum`.
  - `OCIIdentifier`: OCI layout ref + `Platform`, `SessionID`, `StoreID`, optional `LayerLimit`.
  - `NewImageIdentifier` / `NewOCIIdentifier`: parse `reference.Spec`, require non-empty object (`ref.Object`).
  - `Scheme()`: maps to `srctypes.DockerImageScheme` or `srctypes.OCIScheme`.
  - `Capture(...)`: parses pinned digest and adds `provenancetypes.ImageSource`; OCI marks `Local: true`.
- **Dependencies:** containerd reference parsing, BuildKit `source.Identifier` interface, provenance capture types, OCI platform types, digest parsing.
- **Integration role:** Entry point for normalizing/validating source refs and carrying execution options into resolver/puller path.
- **Risks:** Strict reference/digest parsing can fail early; missing object or invalid pin string aborts resolution/capture.
- **Study notes:** `Checksum` is only on registry identifiers (not OCI identifier), signaling separate trust/verification paths.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/containerimage/ocilayout.go`

- **Purpose:** Implements a `remotes.Resolver`/`Fetcher` shim over session-backed OCI layout content stores.
- **Important symbols/configuration:**
  - `maxReadSize = 4MiB`: cap for root manifest read during media-type detection.
  - `getOCILayoutResolver(...)`: constructs `ociLayoutResolver` with store/session context.
  - `Fetch(...)`: reads blobs via `sessioncontent.NewCallerStore(caller, "oci:"+StoreID)`.
  - `Resolve(...)`: requires digest reference; fetches content info, reads root blob, infers manifest media type via `imageutil.DetectManifestBlobMediaType`.
  - `withCaller(...)`: uses specific `SessionID` if provided (5s timeout); otherwise `sm.Any(...)` over session group.
- **Dependencies:** containerd content/remotes/reference APIs, BuildKit session manager/content bridge, imageutil media-type detection.
- **Integration role:** Enables OCI-layout sources to reuse generic image config/pull logic by exposing containerd-style resolver interfaces.
- **Risks:**
  - Tag-only refs rejected; digest mandatory.
  - 5s session acquisition timeout can fail under slow/loaded session transport.
  - `Resolve` reads limited blob size; malformed/oversized manifests may fail detection.
- **Study notes:** The resolver object is also its own fetcher (`Fetcher` returns `r`), simplifying call graph.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/containerimage/pull.go`

- **Purpose:** Implements image pull source instance behavior: cache key derivation and snapshot materialization from pulled manifests/layers.
- **Important symbols/configuration:**
  - `puller` struct: binds cache, leases, registry/OCI resolver mode, manifest state, progress wiring, and dedupe group (`flightcontrol.Group`).
  - `mainManifestKey(...)`: stable digest from manifest digest + platform fields + optional layer limit.
  - `CacheKey(...)`:
    - Builds resolver by `ResolverType` (registry pooled resolver vs OCI layout resolver).
    - Runs once via `p.g.Do(...)`; acquires temporary 5-minute lease.
    - Pulls manifests, optionally enforces `checksum`, applies `layerLimit`, builds per-layer `cache.DescHandler` labels (incl. estargz + target ref).
    - Produces `manifestKey` and config-derived key (`cacheKeyFromConfig`), returns either by `index`.
  - `Snapshot(...)`:
    - Reuses pulled descriptors, chains layers via `CacheAccessor.GetByBlob`.
    - Sets Windows layer type when host is non-Windows and target OS is Windows.
    - Ensures non-layer artifacts are present/leased; may re-pull if GC removed them.
    - Applies `RecordType` to final ref if unset.
  - `cacheKeyFromConfig(...)`:
    - Parses OCI image config; with known layered rootfs returns `identity.ChainID`.
    - Honors `layerLimit` by truncating `DiffIDs`.
    - Falls back to digest(config JSON) if parse fails and no layer limit.
- **Dependencies:** containerd content/images/leases/snapshots/snapshotter labels, BuildKit cache/pull/resolver/progress utilities, OCI identity/digest.
- **Integration role:** Core execution path from “resolved image source” to BuildKit cache refs and deterministic cache keys.
- **Risks:**
  - Layer limit validation errors (`limit > descriptors` or config layer count mismatch).
  - Checksum mismatch hard-fails build.
  - Temporary lease lifecycle is subtle; GC races are handled partially by nonlayer re-pull.
  - `cacheDone = index > 0` means caller behavior depends on multi-key probing contract.
- **Study notes:** Two-key strategy (`manifestKey` then config/chainID key) improves cache hit behavior across equivalent images/platform-layer subsets.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/containerimage/source.go`

- **Purpose:** Registers/implements BuildKit image source for both registry and OCI layout modes, including identifier parsing and metadata resolution.
- **Important symbols/configuration:**
  - `ResolverType` enum: `ResolverTypeRegistry`, `ResolverTypeOCILayout`.
  - `SourceOpt` / `Source`: injects snapshotter/content/applier/cache/image store/registry hosts/lease manager.
  - `Schemes()`: returns `docker-image` or `oci` scheme based on resolver type.
  - `Identifier(...)`: dispatches to `registryIdentifier` / `ociIdentifier`.
  - `Resolve(...)`: converts identifier into configured `puller` with mode/platform/store/checksum/layerLimit.
  - `ResolveImageMetadata(...)` (registry only):
    - Config digest+bytes via `imageutil.Config`, deduped by `gImageRes`.
    - Optional attestation chain resolution (`gAttestChain`) through policy helpers/referrers provider.
    - Validates attestation root digest matches resolved digest.
  - `ResolveOCILayoutMetadata(...)`: OCI-layout equivalent config resolution via `getOCILayoutResolver`.
  - `addAttestationBlobs(...)`: filters attestation layers by `in-toto.io/predicate-type`.
  - Attr parsing:
    - Registry: resolve mode, record type, layer limit, checksum.
    - OCI layout: session/store IDs, layer limit.
    - `parseImageRecordType(...)` strictly whitelists values.
- **Dependencies:** BuildKit source/solver/session/pull/resolver/tracing, containerd primitives, policy helper for signatures/attestations, OCI specs/digests.
- **Integration role:** High-level adapter between LLB/source attributes and low-level pull/cache machinery; also provides metadata/attestation APIs for frontend/source resolver.
- **Risks:**
  - Resolver type mismatch errors are explicit and hard-fail.
  - Attribute parsing is strict (invalid ints/digests/record types fail early).
  - Attestation path depends on index media type and referrers availability; partial absence returns nil chain segments.
- **Study notes:** Uses `flightcontrol.Group` for request coalescing at metadata level, complementing `puller`-local dedupe in `CacheKey`.

