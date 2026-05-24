# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/unparsedimage/wrapper.go

Source group: `group-037502-44986b8438bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/unparsedimage/wrapper.go`

### Purpose
This file provides an adapter from the public `types.UnparsedImage` interface to the internal `private.UnparsedImage` interface. It allows internal code to uniformly consume `private.UnparsedImage` even when callers only provide the public type.

### Important symbols and behavior
- `type wrapped struct { types.UnparsedImage }`
  - Thin wrapper that embeds a public unparsed image and adds missing private methods.
- `FromPublic(unparsed types.UnparsedImage) private.UnparsedImage`
  - Fast path: if input already implements `private.UnparsedImage`, return it unchanged.
  - Fallback: wrap it in `*wrapped`.
  - Integration convenience and avoids double-wrapping.
- `(*wrapped).UntrustedSignatures(ctx)`
  - Implements private API method by calling public `Signatures(ctx)`.
  - Converts raw signature blobs into `signature.Signature` objects via `signature.SimpleSigningFromBlob`.
  - Returns a newly built slice; no explicit caching in this wrapper despite the method comment describing cached semantics at API level.

### Dependencies
- `context` for cancellation/timeout propagation.
- Internal packages:
  - `internal/private` (target interface contract).
  - `internal/signature` (signature conversion helpers/types).
- Public package:
  - `types` (`types.UnparsedImage` source interface).

### Integration role
This is a boundary bridge between public and internal image APIs in vendored Podman image code. It lets higher-level internal flows call `private.UnparsedImage` methods (notably `UntrustedSignatures`) without requiring every public implementation to directly satisfy internal interfaces.

### Risks / caveats
- Signature conversion assumes simple-signing blob interpretation; if upstream signature formats evolve, this adapter may become incomplete.
- Method comment mentions caching, but this implementation itself only forwards and converts; caching likely depends on underlying `Signatures` implementation. Potential mismatch between expected and actual performance.
- Error propagation is direct; no contextual wrapping, so debugging may rely on upstream error quality.

### Study notes
- This is a standard Go interface-upgrade adapter pattern with runtime type assertion + wrapper fallback.
- Embedded interface usage keeps wrapper minimal and forwards all other public methods automatically.
- Worth checking upstream `types.UnparsedImage.Signatures` implementations to confirm where caching and signature format guarantees actually live.

