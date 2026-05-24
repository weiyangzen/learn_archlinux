# Research: sources/virtualization-containers/moby/vendor/github.com/opencontainers/image-spec/identity/helpers.go

Source group: `group-033861-cbe7d0e605d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/opencontainers/image-spec/identity/chainid.go`

**Purpose**
- Implements OCI-style `ChainID` derivation from an ordered list of layer digests (typically DiffIDs).
- Encodes the identity of a *stack* of layers, not just a single layer digest.

**Important symbols / behavior**
- `func ChainID(dgsts []digest.Digest) digest.Digest`
  - Copies input, calls `ChainIDs` in-place on the copy, returns the last derived chain value.
  - Returns empty digest string (`""`) for empty input.
- `func ChainIDs(dgsts []digest.Digest) []digest.Digest`
  - Mutates the provided slice recursively.
  - For `[A, B, C]`, result becomes `[A, H(A+" "+B), H(H(A+" "+B)+" "+C)]`.
  - Uses `digest.FromBytes([]byte(left + " " + right))` with a literal space delimiter.

**Dependencies**
- `github.com/opencontainers/go-digest` for `digest.Digest` type and hashing (`FromBytes`).

**Integration role**
- Core identity primitive for container/image layer stacking in vendored OCI image-spec logic.
- Likely consumed by image/layer metadata flows where deterministic layer-chain identity is needed.

**Risks / edge cases**
- In-place mutation in `ChainIDs` can surprise callers if they reuse the original slice.
- Recursive implementation could be less ideal for very long slices (stack depth), though typical layer counts are usually moderate.
- Algorithm depends on exact ordering and exact `" "` separator; any deviation breaks compatibility.
- Empty input returns `""` (not an error), so callers must handle that sentinel explicitly.

**Study notes**
- Distinguish clearly: DiffID identifies layer content; ChainID identifies cumulative application state.
- The first element is invariant in `ChainIDs`; each next element becomes cumulative hash state.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/opencontainers/image-spec/identity/helpers.go`

**Purpose**
- Provides thin helper wrappers around canonical digest creation for bytes/string/reader inputs.
- Helps callers use image-spec identity package without directly wiring all `go-digest` calls.

**Important symbols / configuration**
- Side-effect imports:
  - `_ "crypto/sha256"` registers SHA-256 implementations.
  - `_ "crypto/sha512"` registers SHA-384/SHA-512 implementations.
- `FromReader(rd io.Reader) (digest.Digest, error)` delegates to `digest.Canonical.FromReader`.
- `FromBytes(p []byte) digest.Digest` delegates to `digest.Canonical.FromBytes`.
- `FromString(s string) digest.Digest` delegates to `digest.Canonical.FromString`.

**Dependencies**
- Standard library: `io`, side-effect `crypto/sha256`, `crypto/sha512`.
- External: `github.com/opencontainers/go-digest` (`digest.Canonical`).

**Integration role**
- Convenience façade for digest generation within vendored OCI identity code paths.
- Ensures canonical digesting behavior is centralized and consistent.

**Risks / edge cases**
- `FromReader` consumes the reader to `io.EOF`; callers must not expect reader rewind.
- Canonical algorithm choice is delegated to `go-digest`; changes there propagate here.
- Side-effect imports are subtle but critical; removing them can break digest algorithm availability at runtime.

**Study notes**
- These helpers are intentionally minimal and mostly compatibility/ergonomics glue.
- For deeper behavior (algorithm selection, validation, encoding), inspect `go-digest` implementation.

