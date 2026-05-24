# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ripemd160/ripemd160block.go

Source group: `group-028079-48107a23ff20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ripemd160/ripemd160.go`

- **Purpose**: Public/package-facing RIPEMD-160 implementation scaffold: hash state type, `hash.Hash` interface methods, buffering, padding/finalization, and registration with Go’s `crypto` hash registry.
- **Important symbols/config**:
  - `init()` registers `crypto.RIPEMD160 -> New`.
  - Constants: `Size = 20`, `BlockSize = 64`, IV words `_s0.._s4`.
  - `type digest`: state words `s`, block buffer `x`, buffered byte count `nx`, total bytes `tc`.
  - Methods: `Reset`, `New`, `Size`, `BlockSize`, `Write`, `Sum`.
- **Dependencies**:
  - Standard libs: `crypto`, `hash`.
  - Internal dependency on `_Block` (implemented in `ripemd160block.go`).
- **Integration role**:
  - Provides the API boundary used by callers (`hash.Hash`) and any code selecting RIPEMD-160 via `crypto` registry.
  - Handles streaming input and final digest encoding (little-endian word output).
- **Risks / caveats**:
  - Explicitly deprecated/legacy algorithm; unsuitable for new security designs.
  - `Sum` asserts invariant `d.nx == 0` and panics if internal block processing is inconsistent.
  - Non-optimized implementation (as noted in package docs), so potential perf cost.
- **Study notes**:
  - `Sum` clones receiver (`d := *d0`) to preserve incremental hashing semantics.
  - Padding logic follows MD-family pattern: `0x80`, zero-fill to 56 mod 64, then 64-bit bit-length.
  - `Write` first fills partial buffer, then processes full blocks directly for efficiency.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ripemd160/ripemd160block.go`

- **Purpose**: Core RIPEMD-160 compression function over 64-byte blocks (`_Block`), isolated so optimized asm/C replacements are possible.
- **Important symbols/config**:
  - Message schedule/rotation tables: `_n`, `_r` (main line), `n_`, `r_` (parallel line), each length 80.
  - `_Block(md *digest, p []byte) int`: processes full blocks and returns bytes consumed.
  - Round constants embedded per round (five rounds per line).
- **Dependencies**:
  - Standard lib `math/bits` for `bits.RotateLeft32`.
  - Uses `digest` state and `BlockSize` from companion file.
- **Integration role**:
  - Hot path called by `Write`/`Sum` to transform input blocks into updated chaining state.
  - Performs dual-lane RIPEMD-160 rounds then combines lanes into `md.s`.
- **Risks / caveats**:
  - High algorithmic complexity and table-driven indexing increase maintenance/review difficulty.
  - Any accidental table/constant mutation would silently break correctness.
  - Pure-Go path may lag architecture-specific optimized variants in throughput.
- **Study notes**:
  - Endianness is explicit: block words loaded little-endian from bytes.
  - Structure is RIPEMD-160 canonical: 80 steps, two parallel lines with different boolean funcs/constants/schedules, then cross-lane recombination.
  - Return value (`n`) enables caller to separate processed full blocks from leftover tail bytes.

