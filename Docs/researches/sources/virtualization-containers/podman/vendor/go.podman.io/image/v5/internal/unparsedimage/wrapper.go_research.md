# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/unparsedimage/wrapper.go

Source group: `group-035692-512417f4baea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/unparsedimage/wrapper.go`

### Purpose
Adapter layer that upgrades a `types.UnparsedImage` (public API) into `private.UnparsedImage` (internal API) when needed, without forcing all implementations to natively satisfy the private interface.

### Important symbols / configuration
- `type wrapped struct { types.UnparsedImage }`
  - Thin wrapper using embedding to reuse existing `types.UnparsedImage` behavior.
- `FromPublic(unparsed types.UnparsedImage) private.UnparsedImage`
  - Fast path: if `unparsed` already implements `private.UnparsedImage`, return it directly.
  - Fallback: return `*wrapped` adapter.
- `(*wrapped).UntrustedSignatures(ctx)`
  - Calls `w.Signatures(ctx)` (blob signatures from public interface),
  - Converts each blob with `signature.SimpleSigningFromBlob(sig)` into `[]signature.Signature`.

### Dependencies
- `context` for request scoping/cancellation.
- Internal packages:
  - `internal/private` for target interface type.
  - `internal/signature` for signature object conversion.
- Public package:
  - `types` for source `UnparsedImage` interface.

### Integration role
Bridges internal callers that expect richer/private image handling with external/public implementations. This keeps internal code using a uniform `private.UnparsedImage` contract while remaining compatible with upstream/public implementations.

### Risks / caveats
- `UntrustedSignatures` allocates a new result slice and appends per call; minor overhead in frequent paths.
- Method comment mentions cached behavior, but this wrapper itself does not cache; caching must come from underlying `Signatures` implementation. Potential for misleading expectations.
- Conversion assumes simple-signing blob interpretation; malformed/unsupported blob semantics are deferred to downstream verification logic.

### Study notes
- This is a classic interface adaptation pattern (type assertion + wrapper fallback).
- Key boundary: public raw signature blobs (`[][]byte`-like) vs internal typed signatures (`[]signature.Signature`).
- Useful file to understand how Podman/image keeps internal APIs decoupled from external interface evolution.

