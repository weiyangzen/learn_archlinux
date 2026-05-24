# Research: sources/virtualization-containers/containerd/vendor/github.com/opencontainers/image-spec/identity/helpers.go

Source group: `group-028932-b662cd2d1cd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/image-spec/identity/chainid.go`

- **Purpose**
  - Implements OCI-style `ChainID` derivation for ordered layer digests (typically DiffIDs).
  - Produces identity for cumulative filesystem state after sequential layer application.

- **Important symbols / behavior**
  - `ChainID(dgsts []digest.Digest) digest.Digest`
    - Copies input, computes cumulative chain IDs, returns last element.
    - Returns empty digest (`""`) for empty input.
  - `ChainIDs(dgsts []digest.Digest) []digest.Digest`
    - In-place transform of slice into cumulative chain IDs.
    - Recursive formula:
      - Base: first element unchanged.
      - Step: `parent = digest.FromBytes([]byte(prev + " " + current))`.
    - Example documented: `[A,B,C] -> [A, H(A+" "+B), H(H(A+" "+B)+" "+C)]`.

- **Dependencies**
  - `github.com/opencontainers/go-digest` (`digest.Digest`, `digest.FromBytes`).

- **Integration role**
  - Core identity primitive used by image/layer tooling to match layered rootfs state deterministically.
  - Vendored under containerd’s OCI image-spec path, so behavior is part of compatibility surface.

- **Risks / caveats**
  - `ChainIDs` mutates caller-provided slice; misuse can cause subtle side effects.
  - Recursive implementation may be less ideal for very deep layer chains (stack depth concern).
  - Concatenation uses a single space delimiter; any deviation elsewhere breaks interoperability.
  - Empty input handling returns `""`, so callers must treat that as “no chain”.

- **Study notes**
  - This file encodes the exact chain-composition rule; keep this aligned with OCI expectations.
  - Useful to test with known vectors for reproducibility across runtimes.

---

### `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/image-spec/identity/helpers.go`

- **Purpose**
  - Thin helper wrappers for canonical digest creation from reader/bytes/string.
  - Provides migration convenience around direct `go-digest` usage.

- **Important symbols / configuration**
  - Blank imports:
    - `_ "crypto/sha256"`
    - `_ "crypto/sha512"`
    - Registered for hash availability via side effects.
  - `FromReader(rd io.Reader) (digest.Digest, error)` -> `digest.Canonical.FromReader`
  - `FromBytes(p []byte) digest.Digest` -> `digest.Canonical.FromBytes`
  - `FromString(s string) digest.Digest` -> `digest.Canonical.FromString`

- **Dependencies**
  - Standard: `io`, crypto hash packages (side-effect registration).
  - External: `github.com/opencontainers/go-digest` (canonical digest API).

- **Integration role**
  - Centralizes canonical digest creation for callers in this package/ecosystem.
  - Ensures expected hash implementations are linked in at runtime.

- **Risks / caveats**
  - Behavior is tied to `digest.Canonical`; if canonical algorithm policy changes upstream, outputs change.
  - `FromReader` consumes stream to EOF; callers must manage reader reuse/positioning.

- **Study notes**
  - These helpers are convenience-only; semantics are inherited from `go-digest`.
  - The blank crypto imports are intentional and important for algorithm availability.

