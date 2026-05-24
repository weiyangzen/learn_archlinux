# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/unparsedimage/wrapper.go

Source group: `group-027971-62ba76dd594f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/unparsedimage/wrapper.go`

### Purpose
Provides an adapter from public `types.UnparsedImage` to internal `private.UnparsedImage`, adding internal-only behavior (`UntrustedSignatures`) when the input does not already implement the private interface.

### Important symbols / behavior
- `type wrapped struct { types.UnparsedImage }`
  - Embeds the public interface and forwards its methods.
- `FromPublic(unparsed types.UnparsedImage) private.UnparsedImage`
  - Fast-path: returns `unparsed` directly if it already satisfies `private.UnparsedImage`.
  - Fallback: wraps with `*wrapped` to expose the private API shape.
- `(*wrapped).UntrustedSignatures(ctx)`
  - Calls `w.Signatures(ctx)` from the embedded public interface.
  - Converts each raw signature blob via `signature.SimpleSigningFromBlob`.
  - Returns `[]signature.Signature`.

### Dependencies
- `context` for request-scoped/cancelable signature retrieval.
- Internal packages:
  - `internal/private` for target interface.
  - `internal/signature` for typed signature conversion.
- Public image API:
  - `types.UnparsedImage` as input abstraction.

### Integration role
Acts as a boundary shim between public and internal image APIs in vendored Podman image code. It allows downstream internal code to uniformly consume `private.UnparsedImage` without forcing every public implementation to natively implement private methods.

### Risks / caveats
- Comment says `UntrustedSignatures` result is cached, but this wrapper method itself does not cache; caching must come from `Signatures` implementation beneath it.
- Conversion assumes simple-signing blob semantics for all returned signatures.
- Extra allocations (`res := []signature.Signature{}` + append loop) are minor but present.

### Study notes
- This file is a classic interface-upgrade adapter pattern.
- Key design choice: preserve existing richer implementations (type assertion fast-path) while minimally augmenting simpler ones.
- Useful place to inspect if debugging signature format expectations or private/public interface mismatches.

