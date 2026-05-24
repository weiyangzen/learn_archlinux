## FILE: `sources/virtualization-containers/moby/vendor/github.com/transparency-dev/merkle/rfc6962/rfc6962.go`

### Purpose
Implements RFC6962-style Merkle hashing primitives in Go: empty root, leaf hash, and internal node hash with domain-separation prefixes.

### Important symbols / configuration
- `RFC6962LeafHashPrefix = 0`, `RFC6962NodeHashPrefix = 1`  
  Defines prefix bytes used to separate leaf vs internal-node hash domains.
- `type Hasher struct { crypto.Hash }`  
  Wraps a configurable Go hash function.
- `New(h crypto.Hash) *Hasher`  
  Constructor for selecting hash algorithm.
- `DefaultHasher = New(crypto.SHA256)`  
  Package default; SHA-256 is imported and registered.
- `(*Hasher).EmptyRoot()`  
  Returns hash of empty input (`Hash.New().Sum(nil)`).
- `(*Hasher).HashLeaf(leaf []byte)`  
  Hashes `0x00 || leaf`.
- `(*Hasher).HashChildren(l, r []byte)`  
  Hashes `0x01 || l || r`.

### Dependencies
- Standard library only:
  - `crypto`
  - blank import `_ "crypto/sha256"` to ensure SHA-256 availability in `crypto.Hash`.

### Integration role
- Vendored under Moby’s dependency tree (`vendor/github.com/transparency-dev/merkle/...`).
- Serves as a low-level hashing backend for Merkle tree logic in the transparency-dev/merkle package and any upstream components that require RFC6962-compatible roots/proofs.

### Risks / caveats
- `Hash.Write(...)` return values are ignored (standard in many hash paths, but still unchecked).
- `HashChildren` builds a temporary combined buffer; correct but allocates per call.
- Algorithm is configurable via `New`, so mismatched hash choices across components could break proof/root interoperability.
- `EmptyRoot` semantics depend on selected `crypto.Hash`; only RFC6962-compliant when SHA-256 is used as expected.

### Study notes
- This file is intentionally minimal and deterministic; it provides primitives, not proof verification.
- Domain separation (`0x00` leaf, `0x01` node) is the critical RFC6962 rule preventing structural collisions.
- For compatibility analysis, inspect callers to confirm they consistently use `DefaultHasher` or an explicitly agreed hash.
