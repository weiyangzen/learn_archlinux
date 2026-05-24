# Research: sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ripemd160/ripemd160block.go

Source group: `group-035809-27e7b533b700`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ripemd160/ripemd160.go`

- **Purpose**
  - Public-facing RIPEMD-160 hash package surface: constructor, state container, streaming `Write`, final `Sum`, reset/init, and hash registration.
  - Marks algorithm as deprecated/legacy and non-optimized.

- **Important symbols / configuration**
  - `init()` calls `crypto.RegisterHash(crypto.RIPEMD160, New)` to hook this implementation into Go’s `crypto` hash registry.
  - Constants: `Size = 20` bytes, `BlockSize = 64` bytes, initial chaining values `_s0.._s4`.
  - `type digest` fields:
    - `s [5]uint32`: chaining state.
    - `x [64]byte`, `nx`: partial block buffer + index.
    - `tc uint64`: total bytes processed.
  - `Reset()` initializes internal IV/state.
  - `Write()` handles buffered and full-block processing via `_Block`.
  - `Sum()` clones state, applies RIPEMD-160 padding and little-endian bit-length encoding, then emits digest in little-endian word order.

- **Dependencies**
  - Standard library: `crypto`, `hash`.
  - Internal dependency on `_Block` from `ripemd160block.go`.

- **Integration role**
  - Implements `hash.Hash`, so any caller using Go hash interfaces can stream data and finalize digest.
  - Registration enables use through generic `crypto.Hash` dispatch (`crypto.RIPEMD160`).

- **Risks**
  - Algorithm-level risk: RIPEMD-160 is legacy; unsuitable for new security-sensitive designs.
  - `tc` is `uint64`; length is encoded mod `2^64` bits (standard behavior, but extreme-length edge semantics matter).
  - `panic("d.nx != 0")` in `Sum()` enforces internal invariant; unexpected panic would indicate logic corruption or misuse/bug.

- **Study notes**
  - Good reference for classic Merkle–Damgard hash plumbing in Go (`Write`/buffering/padding/finalization).
  - Observe state-copy pattern in `Sum()` to preserve streaming usability after digest reads.

---

### FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ripemd160/ripemd160block.go`

- **Purpose**
  - RIPEMD-160 compression function implementation (`_Block`) over 64-byte chunks.
  - Isolated in its own file to allow replacement with faster assembly/C implementation.

- **Important symbols / configuration**
  - Permutation/rotation tables for dual lines:
    - Main line: `_n`, `_r`.
    - Parallel line: `n_`, `r_`.
  - `_Block(md *digest, p []byte) int`:
    - Loads 16 little-endian 32-bit words per block.
    - Executes 80 steps in 5 rounds on main and parallel tracks with round-specific boolean functions and constants.
    - Uses `bits.RotateLeft32` for RIPEMD rotate operations.
    - Combines dual-line accumulators into `md.s[0..4]` with RIPEMD-160-specific recombination formula.
    - Returns number of bytes consumed.

- **Dependencies**
  - Standard library: `math/bits`.
  - Consumes `digest`/`BlockSize` from sibling file.

- **Integration role**
  - Core performance-critical primitive called by `Write()` and indirectly by `Sum()` padding flow.
  - Encapsulates algorithm-specific internals; higher-level API file remains interface-oriented.

- **Risks**
  - High maintenance fragility: constants, index tables, and round functions are easy to break with subtle edits.
  - Endianness correctness is critical; message words are assembled little-endian manually.
  - Not constant-time by design requirement here (hashing public data usually fine), but still security-sensitive code path for integrity workflows.

- **Study notes**
  - Clear example of RIPEMD-160’s distinguishing “parallel line” design vs single-line SHA family compressors.
  - Useful to verify against known RIPEMD-160 test vectors if touched; tiny arithmetic/table mistakes silently corrupt outputs.

