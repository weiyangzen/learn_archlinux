# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/image/docker_schema2.go

Source group: `group-035670-3921894b97f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/image/docker_schema2.go`

**Purpose**
- Publicly re-exports canonical “empty layer” artifacts for Docker schema2 usage from internal package state, avoiding duplicate definitions.

**Important symbols / configuration**
- `var GzippedEmptyLayer = image.GzippedEmptyLayer`
- `const GzippedEmptyLayerDigest = image.GzippedEmptyLayerDigest`
- Comment notes the blob includes a non-zero embedded gzip timestamp intentionally for registry storage compatibility with Docker/distribution behavior.

**Dependencies**
- `go.podman.io/image/v5/internal/image`

**Integration role**
- Acts as a stable public API surface in `image` package while actual values live in `internal/image`.
- Likely used by manifest/config-building paths that need deterministic “empty tar layer” bytes and digest.

**Risks**
- If internal value/digest ever diverge, consumers depending on fixed historical blob identity may break interoperability.
- Timestamp choice is deliberate; “normalizing” it elsewhere could create digest mismatch.

**Study notes**
- This file is mostly an API alias shim: no logic, but high compatibility importance due to digest identity.


### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/image/sourced.go`

**Purpose**
- Exposes constructors that convert low-level sources/unparsed images into parsed `types.Image`/`types.ImageCloser` abstractions.

**Important symbols / configuration**
- `FromSource(ctx, sys, src) (types.ImageCloser, error)`
- `FromUnparsedImage(ctx, sys, unparsed) (types.Image, error)`
- Behavioral contract in comments:
  - Manifest-list aware: `Manifest()` may return list, while other methods resolve a concrete instance.
  - Ownership/lifecycle: `FromSource` takes ownership and closes source via returned closer.
  - Signature-verification caveat: verify via `UnparsedImage` flow before materializing an `Image`.

**Dependencies**
- `context`
- `go.podman.io/image/v5/internal/image`
- `go.podman.io/image/v5/types`

**Integration role**
- Thin public delegator to internal implementations; central entry points for callers moving from transport/source layer to unified image-format API.

**Risks**
- Misuse of lifecycle (using image after source closure) can cause runtime errors.
- Calling `FromSource` directly when signature verification is required can bypass intended verification workflow.

**Study notes**
- Read comments carefully: most critical behavior is in API contract, not code body (delegation-only wrappers).


### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/image/unparsed.go`

**Purpose**
- Defines public `UnparsedImage` type alias and constructors/wrappers for manifest retrieval with digest/reference semantics.

**Important symbols / configuration**
- `type UnparsedImage = image.UnparsedImage`
- `UnparsedInstance(src, instanceDigest)`:
  - Produces unparsed image bound to source + optional instance digest.
  - Ensures manifest digest validation against explicit digest or digest implied by original reference.
- `unparsedWithRef` struct:
  - Embeds `private.UnparsedImage`
  - Overrides `Reference()` to return replacement ref.
- `UnparsedInstanceWithReference(wrappedInstance, replacementRef)`:
  - Rebinds exposed reference for policy/signature workflows while keeping original digest-validation basis.

**Dependencies**
- `github.com/opencontainers/go-digest`
- `go.podman.io/image/v5/internal/image`
- `go.podman.io/image/v5/internal/private`
- `go.podman.io/image/v5/internal/unparsedimage`
- `go.podman.io/image/v5/types`

**Integration role**
- Bridge between public `types.UnparsedImage` and internal/private representations.
- Enables advanced workflows where image bytes come from one context but trust/policy lookup should use another reference identity.

**Risks**
- Reference substitution can be misunderstood: replacement ref affects reported reference, but digest-validation anchor remains original wrapped instance context.
- Using unparsed instances after underlying source closure is invalid.
- Type aliasing to internal type tightens coupling to internal API stability.

**Study notes**
- Key conceptual split: “reference identity for policy/signature context” vs “reference/digest used for manifest validation.” Understanding this prevents security/policy mistakes.

