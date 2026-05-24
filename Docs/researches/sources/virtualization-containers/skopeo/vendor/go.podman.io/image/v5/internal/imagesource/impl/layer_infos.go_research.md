# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/imagesource/impl/layer_infos.go

Source group: `group-037488-341550c51db2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `compat.go`
**Purpose**
- Backward-compatibility shim: adapts newer `private.ImageSourceInternalOnly` signature API to the older `types.ImageSource`-style `GetSignatures` behavior.

**Important symbols / configuration**
- `type Compat struct { src private.ImageSourceInternalOnly }`: embeds a source implementing internal-only interface.
- `AddCompat(src) Compat`: constructor used as an embeddable mixin initializer.
- `(*Compat).GetSignatures(ctx, instanceDigest)`: calls `GetSignaturesWithFormat`, then filters to `signature.SimpleSigning` and returns raw untrusted bytes.

**Dependencies**
- `context.Context`
- `github.com/opencontainers/go-digest` for optional manifest-instance selector
- `go.podman.io/image/v5/internal/private`
- `go.podman.io/image/v5/internal/signature`

**Integration role**
- Lets newer source implementations satisfy obsolete caller expectations without duplicating compatibility logic.
- Intended composition pattern: embed `impl.Compat` in concrete source types and initialize via `impl.AddCompat(src)`.

**Risks / behavior constraints**
- Non-`SimpleSigning` signatures are silently dropped; callers depending on full multi-format signature fidelity will lose data.
- Explicit compatibility tradeoff documented in comments: preserve old behavior and avoid breaking old clients.

**Study notes**
- This file encodes an API migration strategy: keep a richer internal contract while preserving narrow legacy outputs.
- `instanceDigest` threading shows manifest-list-aware behavior is consistently propagated even in compatibility layers.

---

## `layer_infos.go`
**Purpose**
- Provides a no-op implementation for `LayerInfosForCopy`, signaling that manifest-provided layer info should be used as-is.

**Important symbols / configuration**
- `type DoesNotAffectLayerInfosForCopy struct{}`
- `(DoesNotAffectLayerInfosForCopy).LayerInfosForCopy(...) ([]types.BlobInfo, error)` returns `(nil, nil)`.

**Dependencies**
- `context.Context`
- `github.com/opencontainers/go-digest`
- `go.podman.io/image/v5/types` (`types.BlobInfo`)

**Integration role**
- Reusable stub/mixin for sources that do not need to rewrite layer blob metadata during copy operations.
- Supports uniform interface conformance with minimal boilerplate.

**Risks / behavior constraints**
- Returning `nil` means “no overrides”; if a source actually requires layer remapping and uses this stub, copy semantics may break.
- Comments highlight that duplicate layers can be semantically relevant; any real override implementation must preserve ordering/duplicates.

**Study notes**
- Clear sentinel contract: `nil` return is meaningful (not error, not empty override list).
- Useful reference for understanding default copy-path assumptions in this package.

---

## `properties.go`
**Purpose**
- Encapsulates immutable-per-instance `ImageSource` capability flags and exposes method-based accessors expected by internal interfaces.

**Important symbols / configuration**
- `type Properties struct { HasThreadSafeGetBlob bool }`
- `type PropertyMethodsInitialize struct { vals Properties }`
- `PropertyMethods(vals)` constructor.
- `(PropertyMethodsInitialize).HasThreadSafeGetBlob() bool` method proxy.

**Dependencies**
- No imports; pure local type/method wiring.

**Integration role**
- Method-provider mixin for interface satisfaction, separating raw data (`Properties`) from method namespace (`PropertyMethodsInitialize`).
- Avoids Go field/method naming conflict (explicitly documented).

**Risks / behavior constraints**
- Incorrect `HasThreadSafeGetBlob` value can cause concurrency bugs or missed parallelism opportunities in higher layers.
- Property is treated as lifetime-constant; mutating assumptions later would violate contract expectations.

**Study notes**
- Demonstrates idiomatic Go composition to satisfy interfaces without inheritance.
- The split struct design is a language-driven workaround that also keeps config and behavior cleanly separated.

---

## `signatures.go`
**Purpose**
- No-op signature provider for sources that have no signatures to return.

**Important symbols / configuration**
- `type NoSignatures struct{}`
- `(NoSignatures).GetSignaturesWithFormat(...) ([]signature.Signature, error)` returns `(nil, nil)`.

**Dependencies**
- `context.Context`
- `github.com/opencontainers/go-digest`
- `go.podman.io/image/v5/internal/signature`

**Integration role**
- Stub implementation enabling interface conformance for unsigned sources.
- Pairs naturally with compatibility layer in `compat.go` (legacy path will also see no signatures).

**Risks / behavior constraints**
- Conflates “no signatures” with successful empty result; suitable only where absence is expected, not where retrieval failure should be surfaced.
- If used accidentally by signed-source implementations, signature verification workflows may be bypassed downstream.

**Study notes**
- Another compositional default in this package: small, explicit stubs reduce per-source boilerplate while centralizing contract semantics.

