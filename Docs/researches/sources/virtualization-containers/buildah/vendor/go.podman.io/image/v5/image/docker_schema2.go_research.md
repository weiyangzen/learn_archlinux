# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/image/docker_schema2.go

Source group: `group-027949-9b452ec3f4d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/image/docker_schema2.go`

**Purpose**
- Publicly re-exports canonical “empty layer” data for Docker schema2 usage from internal package state.

**Important symbols / configuration**
- `var GzippedEmptyLayer = image.GzippedEmptyLayer`
- `const GzippedEmptyLayerDigest = image.GzippedEmptyLayerDigest`
- Comment documents provenance and intentional reuse of non-zero gzip timestamp for registry dedup/storage behavior.

**Dependencies**
- `go.podman.io/image/v5/internal/image`

**Integration role**
- Acts as stable API surface in `image` package while keeping actual values in `internal/image`.
- Used by callers that need deterministic empty-layer payload/digest constants when composing manifests/config.

**Risks**
- If internal value changes, downstream digest assumptions could break compatibility.
- `var` (not `const`) for payload allows accidental mutation by package consumers if exported as mutable byte slice.

**Study notes**
- Verify type of `image.GzippedEmptyLayer` (likely `[]byte`) and whether callers copy defensively before modification.
- Cross-check where digest constant is used in manifest assembly paths.

---

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/image/sourced.go`

**Purpose**
- Provides public constructors that convert lower-level source/unparsed objects into parsed image interfaces, delegating behavior to internal implementation.

**Important symbols / configuration**
- `FromSource(ctx, sys, src) (types.ImageCloser, error)`
- `FromUnparsedImage(ctx, sys, unparsed) (types.Image, error)`
- Signature-verification guidance: verify via `UnparsedImage` path before creating full `Image`.
- Ownership contract: `FromSource` takes ownership of `src` and closes it when image closes.

**Dependencies**
- `context`
- `go.podman.io/image/v5/internal/image`
- `go.podman.io/image/v5/types`

**Integration role**
- Thin public façade preserving API stability; centralizes lifecycle and manifest-list selection semantics for consumers.
- Bridges callers from transport/storage layer (`types.ImageSource`) into format-aware image abstraction.

**Risks**
- Misuse of ownership semantics can cause double-close or use-after-close on `ImageSource`.
- Skipping signature verification (despite note) is a security risk in higher-level callers.
- Doc typo in comment (“only need to the Image.”) may confuse ownership statement slightly.

**Study notes**
- Trace internal `image.FromSource` and `image.FromUnparsedImage` to understand manifest-list instance selection and platform resolution rules.
- Check call sites for correct close discipline and explicit verification workflow.

---

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/image/unparsed.go`

**Purpose**
- Exposes unparsed image helpers and a wrapper that can replace reported reference metadata without changing underlying manifest-validation context.

**Important symbols / configuration**
- `type UnparsedImage = image.UnparsedImage` (type alias, not new type)
- `UnparsedInstance(src, instanceDigest)` constructor with digest validation guarantees in `Manifest()`.
- `type unparsedWithRef struct { private.UnparsedImage; ref types.ImageReference }`
- `func (uwr *unparsedWithRef) Reference() types.ImageReference`
- `UnparsedInstanceWithReference(wrappedInstance, replacementRef)` for policy/signature workflows where reference identity must be overridden externally.

**Dependencies**
- `github.com/opencontainers/go-digest`
- `go.podman.io/image/v5/internal/image`
- `go.podman.io/image/v5/internal/private`
- `go.podman.io/image/v5/internal/unparsedimage`
- `go.podman.io/image/v5/types`

**Integration role**
- Enables safe composition of image bytes + alternate reference identity (e.g., local image checked against remote policy reference).
- Converts public interface back to private/internal representation via `unparsedimage.FromPublic` for wrapper embedding.

**Risks**
- Reference substitution can be misused if callers assume it also changes digest-validation provenance; comments explicitly warn it does not.
- Wrapper relies on internal/private package contracts; internal API drift could break behavior in vendored upgrades.

**Study notes**
- Confirm exactly which methods are forwarded through embedded `private.UnparsedImage` and whether any metadata besides `Reference()` remains unchanged.
- Audit policy/signature code paths to ensure they intentionally use `replacementRef` only for policy identity, not integrity source selection.

